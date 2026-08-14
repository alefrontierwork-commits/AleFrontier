import json
import time

import pc_auto_worker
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

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "COMPLETED"
    assert result["summary"] == "analysis complete"
    assert "T" in result["updated_at"]
    assert "[PHONE]" not in result["updated_at"]


def test_worker_records_a_failed_result_when_model_call_fails(tmp_path, monkeypatch):
    data = tmp_path / "records.json"
    data.write_text(json.dumps(_approved_record(), ensure_ascii=False), encoding="utf-8")
    queue = tmp_path / "queue"
    dispatch_to_pc("work-1", data, queue)
    monkeypatch.setattr(pc_auto_worker, "_model_json", lambda _prompt: (_ for _ in ()).throw(OSError("offline")))

    result = pc_auto_worker.run_once(root=queue)

    assert result["status"] == "FAILED"
    assert result["summary"] == "PC worker failed: OSError"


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
    assert pc_auto_worker.run_once(root=queue, heartbeat_seconds=0.01)["status"] == "COMPLETED"
    assert len(calls) >= 3
