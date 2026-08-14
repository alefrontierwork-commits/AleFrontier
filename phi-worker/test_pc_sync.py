import json

import pytest

from pc_sync import dispatch_to_pc, pc_claim_next, pc_submit_result, sync_pc_results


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
    assert stored["status"] == "APPROVED"
    assert stored["pc_review_required"] is True


def test_dispatch_is_idempotent_for_an_existing_request(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    queue = tmp_path / "queue"
    first = dispatch_to_pc("work-1", data, queue)
    second = dispatch_to_pc("work-1", data, queue)
    assert second == first
    assert len(list((queue / "requests").glob("*.json"))) == 1


def test_corrupt_queue_files_do_not_block_claim_or_sync(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    (queue / "requests" / "broken.json").write_text("not json", encoding="utf-8")
    assert pc_claim_next("pc-one", queue)["task_id"] == "pc-work-1"
    pc_submit_result("pc-work-1", "COMPLETED", "done", root=queue)
    (queue / "results" / "broken.json").write_text("not json", encoding="utf-8")
    synced = sync_pc_results(data, queue)
    assert synced["updated"] == 1
    assert synced["ignored"] == 1


def test_sync_requires_human_review_when_result_was_previously_synced(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{
        "id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {},
        "pc_sync": {"task_id": "pc-work-1", "status": "COMPLETED", "summary": "done"},
    }]), encoding="utf-8")
    queue = tmp_path / "queue"
    (queue / "results").mkdir(parents=True)
    (queue / "results" / "pc-work-1.json").write_text(json.dumps({
        "task_id": "pc-work-1", "work_id": "work-1", "status": "COMPLETED", "summary": "done",
    }), encoding="utf-8")
    assert sync_pc_results(data, queue)["updated"] == 1
    stored = json.loads(data.read_text(encoding="utf-8"))[0]
    assert stored["status"] == "APPROVED"
    assert stored["pc_review_required"] is True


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
