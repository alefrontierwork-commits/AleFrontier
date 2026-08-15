import json

import pytest

from automation_control import EMERGENCY_STOP, get_state, resume, set_state
from gmail_sync import process_new_gmail_payload
from pc_sync import (dispatch_to_pc, pc_claim_next, pc_submit_result,
                     scan_stale_jobs, sync_pc_results)
from router import analyze_job


def _approved_record(path):
    path.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")


def test_paused_control_blocks_new_dispatch_and_claim(tmp_path):
    data, queue = tmp_path / "records.json", tmp_path / "queue"
    _approved_record(data)
    set_state(queue, EMERGENCY_STOP, "TEST")
    with pytest.raises(RuntimeError, match="EMERGENCY_STOP"):
        dispatch_to_pc("work-1", data, queue)
    assert get_state(queue)["state"] == EMERGENCY_STOP


def test_paused_control_blocks_gmail_and_router(monkeypatch, tmp_path):
    monkeypatch.setenv("ALEFRONTIER_PC_QUEUE", str(tmp_path / "queue"))
    set_state(tmp_path / "queue", EMERGENCY_STOP, "TEST")
    with pytest.raises(RuntimeError, match="EMERGENCY_STOP"):
        process_new_gmail_payload({"emails": []})
    assert analyze_job("Build an AI agent")["reason"] == "AUTOMATION_PAUSED"


def test_claim_moves_to_processing_and_failed_result_syncs(tmp_path):
    data, queue = tmp_path / "records.json", tmp_path / "queue"
    _approved_record(data)
    dispatch_to_pc("work-1", data, queue)
    task = pc_claim_next("pc-main", queue)
    assert not (queue / "requests" / "pc-work-1.json").exists()
    assert (queue / "processing" / "pc-work-1.json").exists()
    pc_submit_result(task["task_id"], "FAILED", "Ollama offline", root=queue)
    assert (queue / "failed" / "pc-work-1.json").exists()
    assert sync_pc_results(data, queue)["updated"] == 1


def test_stale_processing_job_moves_to_recovery(tmp_path):
    queue = tmp_path / "queue"
    processing = queue / "processing"
    processing.mkdir(parents=True)
    (processing / "pc-work-1.json").write_text(json.dumps({"task_id": "pc-work-1", "last_heartbeat_at": "1970-01-01T00:00:00+00:00"}), encoding="utf-8")
    assert scan_stale_jobs(queue) == ["pc-work-1"]
    assert (queue / "recovery" / "pc-work-1.json").exists()
    with pytest.raises(RuntimeError, match="RECOVERY_NOT_COMPLETED"):
        resume(queue)
