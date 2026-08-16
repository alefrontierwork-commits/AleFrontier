import json
import time

import pytest

import pc_auto_worker
from automation_control import set_state
from pc_sync import dispatch_to_pc


def _approved_record():
    return [{
        "id": "work-1",
        "task": "Agent 설계·구축",
        "status": "APPROVED",
        "result": {"objective": "non-sensitive test", "risk_level": "LOW"},
    }]


def test_worker_completes_an_approved_task_and_preserves_timestamp(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)

    responses = iter([
        {"summary": "analysis complete", "output": {}},
        {"passed": True, "issues": []},
    ])
    monkeypatch.setattr(pc_auto_worker, "_model_json", lambda _prompt: next(responses))
    events = []
    monkeypatch.setattr(pc_auto_worker, "record", lambda _component, event, **fields: events.append((event, fields)))

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "COMPLETED"
    assert result["summary"] == "analysis complete"
    assert "T" in result["updated_at"]
    assert "[PHONE]" not in result["updated_at"]
    assert events == [("worker_task_finished", {"worker_id": "pc-main", "status": "COMPLETED"})]


def test_worker_records_a_failed_result_when_model_call_fails(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setattr(pc_auto_worker, "_model_json", lambda _prompt: (_ for _ in ()).throw(OSError("offline")))
    events = []
    monkeypatch.setattr(pc_auto_worker, "record", lambda _component, event, **fields: events.append((event, fields)))

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "FAILED"
    assert result["summary"] == "PC worker failed: OSError"
    assert events == [("worker_task_failed", {"worker_id": "pc-main", "error": "OSError"})]


def test_worker_safely_idles_when_kill_switch_is_paused(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    set_state("PAUSED", "scheduled maintenance", root=queue)

    assert pc_auto_worker.run_once(root=queue) is None
    assert (queue / "requests" / "pc-work-1.json").exists()
    assert not (queue / "processing" / "pc-work-1.json").exists()
    assert not (queue / "health" / "pc-main.lock").exists()


def test_worker_safely_idles_when_the_queue_is_empty(tmp_path):
    assert pc_auto_worker.run_once(root=tmp_path) is None
    assert not list((tmp_path / "results").glob("*.json"))
    assert not list((tmp_path / "processing").glob("*.json"))
    assert not (tmp_path / "health" / "pc-main.lock").exists()


def test_worker_records_runtime_failure_without_crashing(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setattr(pc_auto_worker, "pc_heartbeat", lambda *_args: (_ for _ in ()).throw(RuntimeError("heartbeat failed")))
    events = []
    monkeypatch.setattr(pc_auto_worker, "record", lambda _component, event, **fields: events.append((event, fields)))

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "FAILED"
    assert result["summary"] == "PC worker failed: RuntimeError"
    assert events == [("worker_task_failed", {"worker_id": "pc-main", "error": "RuntimeError"})]


def test_worker_records_claim_failure_without_referencing_a_missing_task(tmp_path, monkeypatch):
    queue = tmp_path / "queue"
    monkeypatch.setattr(pc_auto_worker, "pc_claim_next", lambda *_args: (_ for _ in ()).throw(OSError("queue offline")))
    events = []
    monkeypatch.setattr(pc_auto_worker, "record", lambda _component, event, **fields: events.append((event, fields)))

    assert pc_auto_worker.run_once(root=queue) is None
    assert events == [("worker_cycle_failed", {"worker_id": "pc-main", "error": "OSError"})]


def test_worker_refreshes_heartbeat_during_a_long_running_model_call(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    calls = []
    original_heartbeat = pc_auto_worker.pc_heartbeat
    monkeypatch.setattr(pc_auto_worker, "pc_heartbeat", lambda *args: (calls.append(time.monotonic()), original_heartbeat(*args)))
    monkeypatch.setattr(pc_auto_worker, "execute_task", lambda _task: (time.sleep(0.06), {"summary": "done"})[1])
    monkeypatch.setattr(pc_auto_worker, "qa_result", lambda *_args: {"passed": True, "issues": []})
    monkeypatch.setattr(pc_auto_worker, "record", lambda *_args, **_kwargs: None)
    assert pc_auto_worker.run_once(root=queue, heartbeat_seconds=0.01)["status"] == "COMPLETED"
    assert len(calls) >= 3


def test_worker_saves_failed_result_when_qa_rejects_output(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setattr(pc_auto_worker, "execute_task", lambda _task: {"summary": "needs revision"})
    monkeypatch.setattr(pc_auto_worker, "qa_result", lambda *_args: {"passed": False, "issues": ["INCOMPLETE"]})
    monkeypatch.setattr(pc_auto_worker, "record", lambda *_args, **_kwargs: None)

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "FAILED"
    assert result["summary"] == "QA failed: INCOMPLETE"
    assert (queue / "failed" / "pc-work-1.json").exists()


@pytest.mark.parametrize("error", [OSError("bad URL or model"), json.JSONDecodeError("bad JSON", "{", 0)])
def test_worker_saves_failed_result_for_model_transport_or_json_errors(tmp_path, monkeypatch, error):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setattr(pc_auto_worker, "_model_json", lambda _prompt: (_ for _ in ()).throw(error))
    monkeypatch.setattr(pc_auto_worker, "record", lambda *_args, **_kwargs: None)

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "FAILED"
    assert (queue / "results" / "pc-work-1.json").exists()


def test_worker_processes_three_approved_tasks_sequentially(tmp_path, monkeypatch):
    records = [{"id": f"work-{index}", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}
               for index in range(1, 4)]
    data = tmp_path / "records.json"
    data.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    for record in records:
        dispatch_to_pc(record["id"], data, queue)
    responses = iter([{"summary": f"done {index}", "output": {}} if call % 2 == 0 else {"passed": True, "issues": []}
                      for index in range(1, 4) for call in range(2)])
    monkeypatch.setattr(pc_auto_worker, "_model_json", lambda _prompt: next(responses))
    monkeypatch.setattr(pc_auto_worker, "record", lambda *_args, **_kwargs: None)

    results = [pc_auto_worker.run_once(root=queue) for _ in records]

    assert [result["status"] for result in results] == ["COMPLETED", "COMPLETED", "COMPLETED"]
    assert len(list((queue / "results").glob("*.json"))) == 3
    assert pc_auto_worker.run_once(root=queue) is None


def test_worker_continues_with_next_task_after_a_failure(tmp_path, monkeypatch):
    records = [{"id": f"work-{index}", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}
               for index in range(1, 3)]
    data = tmp_path / "records.json"
    data.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    for record in records:
        dispatch_to_pc(record["id"], data, queue)
    responses = iter([OSError("offline"), {"summary": "second task done", "output": {}}, {"passed": True, "issues": []}])

    def model_response(_prompt):
        response = next(responses)
        if isinstance(response, Exception):
            raise response
        return response

    monkeypatch.setattr(pc_auto_worker, "_model_json", model_response)
    monkeypatch.setattr(pc_auto_worker, "record", lambda *_args, **_kwargs: None)

    first = pc_auto_worker.run_once(root=queue)
    second = pc_auto_worker.run_once(root=queue)

    assert first["status"] == "FAILED"
    assert second["status"] == "COMPLETED"
    assert len(list((queue / "results").glob("*.json"))) == 2


def test_worker_logs_metadata_without_sensitive_model_output(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setenv("ALEFRONTIER_LOG_DIR", str(tmp_path / "logs"))
    monkeypatch.setattr(pc_auto_worker, "execute_task", lambda _task: {"summary": "secret=do-not-log"})
    monkeypatch.setattr(pc_auto_worker, "qa_result", lambda *_args: {"passed": False, "issues": ["SENSITIVE_DATA_DETECTED"]})

    result = pc_auto_worker.run_once(root=queue)
    log = (tmp_path / "logs" / "pc_auto_worker.jsonl").read_text(encoding="utf-8")

    assert result["status"] == "FAILED"
    assert "do-not-log" not in log
    assert "worker_task_finished" in log


def test_serve_uses_the_configured_polling_interval(monkeypatch):
    calls = []

    monkeypatch.setattr(pc_auto_worker, "run_once", lambda worker_id, root, heartbeat_seconds: calls.append((worker_id, root, heartbeat_seconds)))
    monkeypatch.setattr(pc_auto_worker, "_record", lambda *_args, **_kwargs: None)

    def stop_after_first_interval(seconds):
        assert seconds == 7
        raise RuntimeError("stop test loop")

    monkeypatch.setattr(pc_auto_worker.time, "sleep", stop_after_first_interval)
    with pytest.raises(RuntimeError, match="stop test loop"):
        pc_auto_worker.serve(worker_id="pc-test", root="queue", interval=7, heartbeat_seconds=3)
    assert calls == [("pc-test", "queue", 3)]
