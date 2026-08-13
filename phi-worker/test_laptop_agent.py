import json

import laptop_agent


def test_update_record_status_persists_approval_and_completion(tmp_path, monkeypatch):
    path = tmp_path / "records.json"
    path.write_text(json.dumps([{"id": "work-1", "status": "DRAFT"}], ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(laptop_agent, "DATA_FILE", path)
    approved = laptop_agent.update_record_status("work-1", "APPROVED", "user approved")
    assert approved["status"] == "APPROVED"
    completed = laptop_agent.update_record_status("work-1", "COMPLETED")
    assert completed["status"] == "COMPLETED"


def test_update_record_status_rejects_unknown_status(tmp_path, monkeypatch):
    path = tmp_path / "records.json"
    path.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(laptop_agent, "DATA_FILE", path)
    try:
        laptop_agent.update_record_status("missing", "UNKNOWN")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown status must be rejected")
