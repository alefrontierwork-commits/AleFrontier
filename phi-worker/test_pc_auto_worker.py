import pc_auto_worker


def test_qa_rejects_invalid_or_sensitive_results():
    assert pc_auto_worker.qa_result({}, {}) == {"passed": False, "issues": ["INVALID_RESULT"]}
    assert pc_auto_worker.qa_result({}, {"summary": "email a@example.com"}) == {"passed": False, "issues": ["SENSITIVE_DATA_DETECTED"]}


def test_run_once_completes_after_execution_and_qa(monkeypatch, tmp_path):
    task = {"task_id": "pc-work-1", "request": {"title": "test"}}
    saved = {}
    monkeypatch.setattr(pc_auto_worker, "pc_claim_next", lambda *_args: task)
    monkeypatch.setattr(pc_auto_worker, "execute_task", lambda _task: {"summary": "done", "output": {}})
    monkeypatch.setattr(pc_auto_worker, "qa_result", lambda *_args: {"passed": True, "issues": []})
    monkeypatch.setattr(pc_auto_worker, "update_pc_job", lambda *_args: None)
    monkeypatch.setattr(pc_auto_worker, "record_worker_health", lambda *_args: None)
    monkeypatch.setattr(pc_auto_worker, "pc_submit_result", lambda *args: saved.setdefault("args", args) or {"status": "COMPLETED"})
    pc_auto_worker.run_once(root=tmp_path / "queue")
    assert saved["args"][1:4] == ("COMPLETED", "done", "Sync the PC result on the laptop.")
