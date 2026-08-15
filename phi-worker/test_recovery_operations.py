import json

import pytest

from automation_control import EMERGENCY_STOP, set_state
from pc_sync import (heartbeat_pc_job, recover_job, recover_partial_results,
                     scan_stale_jobs, sync_pc_results)


def _write(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


def test_heartbeat_updates_processing_job(tmp_path):
    path = tmp_path / "queue" / "processing" / "pc-1.json"
    _write(path, {"task_id": "pc-1", "last_heartbeat_at": "1970-01-01T00:00:00+00:00"})
    assert heartbeat_pc_job("pc-1", tmp_path / "queue")["task_id"] == "pc-1"
    assert "1970" not in json.loads(path.read_text(encoding="utf-8"))["last_heartbeat_at"]


def test_partial_and_corrupt_results_are_quarantined(tmp_path):
    queue = tmp_path / "queue"
    partial = queue / "results" / "pc-1.json.tmp"
    partial.parent.mkdir(parents=True)
    partial.write_text("partial", encoding="utf-8")
    assert recover_partial_results(queue) == ["pc-1.json.tmp"]
    assert (queue / "quarantine" / "pc-1.json.tmp").exists()
    data = tmp_path / "records.json"; data.write_text("[]", encoding="utf-8")
    corrupt = queue / "results" / "pc-2.json"; corrupt.write_text("{", encoding="utf-8")
    assert sync_pc_results(data, queue)["results_seen"] == 1
    assert (queue / "quarantine" / "pc-2.json").exists()


def test_recovery_retry_then_dead_letters_after_limit(tmp_path):
    queue = tmp_path / "queue"
    recovery = queue / "recovery" / "pc-1.json"
    _write(recovery, {"task_id": "pc-1", "work_id": "work-1", "attempt": 1, "max_attempts": 2})
    assert recover_job("pc-1", "retry", queue)["attempt"] == 2
    _write(recovery, {"task_id": "pc-1", "work_id": "work-1", "attempt": 2, "max_attempts": 2})
    result = recover_job("pc-1", "retry", queue)
    assert result["status"] == "RECOVERY_REQUIRED"
    assert (queue / "dead_letter" / "pc-1.json").exists()


def test_stale_job_needs_human_decision(tmp_path):
    queue = tmp_path / "queue"
    _write(queue / "processing" / "pc-1.json", {"task_id": "pc-1", "last_heartbeat_at": "1970-01-01T00:00:00+00:00"})
    assert scan_stale_jobs(queue) == ["pc-1"]
    assert (queue / "recovery" / "pc-1.json").exists()


def test_control_writes_audit_metadata_only(tmp_path):
    set_state(tmp_path / "queue", EMERGENCY_STOP, "TEST", "do not log this sensitive body")
    text = (tmp_path / "queue" / "control" / "audit.jsonl").read_text(encoding="utf-8")
    assert "KILL_SWITCH_EMERGENCY_STOP" in text
    assert "sensitive body" not in text
