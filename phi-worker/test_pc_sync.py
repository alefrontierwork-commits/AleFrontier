import json

import os

import pytest

from pc_sync import dispatch_to_pc, pc_claim_next, pc_submit_result, queue_root, sync_pc_results


def test_approved_work_round_trips_to_pc_without_sensitive_input(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED",
                                 "input": "email client@example.com secret=abc", "result": {"agent_goal": "build"}}]), encoding="utf-8")
    queue = tmp_path / "queue"
    task = dispatch_to_pc("work-1", data, queue)
    assert task["sensitive_data_included"] is False
    assert "client@example.com" not in json.dumps(task)
    claimed = pc_claim_next("pc-dev", queue)
    assert claimed["task_id"] == "pc-work-1"
    pc_submit_result("pc-work-1", "COMPLETED", "implementation ready", "run tests", queue)
    assert sync_pc_results(data, queue)["updated"] == 1
    stored = json.loads(data.read_text(encoding="utf-8"))[0]
    assert stored["pc_sync"]["status"] == "COMPLETED"
    assert stored["pc_sync"]["summary"] == "implementation ready"


def test_pc_dispatch_requires_approved_allowed_stage(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "접촉·상담", "status": "DRAFT"}]), encoding="utf-8")
    with pytest.raises(RuntimeError):
        dispatch_to_pc("work-1", data, tmp_path / "queue")


def test_claim_does_not_return_already_claimed_task(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "테스트·데모", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    dispatch_to_pc("work-1", data, tmp_path / "queue")
    assert pc_claim_next("pc-one", tmp_path / "queue")
    assert pc_claim_next("pc-two", tmp_path / "queue") is None


def test_queue_root_uses_process_environment(monkeypatch, tmp_path):
    monkeypatch.setenv("ALEFRONTIER_PC_QUEUE", str(tmp_path / "shared"))
    assert queue_root() == tmp_path / "shared"


def test_invalid_task_id_is_rejected(tmp_path):
    with pytest.raises(KeyError):
        pc_submit_result("pc-missing", "COMPLETED", "done", root=tmp_path / "queue")
