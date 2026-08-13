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


def test_import_gmail_recommendations_saves_no_mail_body_or_sender(tmp_path, monkeypatch):
    path = tmp_path / "records.json"
    monkeypatch.setattr(laptop_agent, "DATA_FILE", path)
    items = [{"mail": {"message_id": "mail-1", "sender": "person@example.com", "body": "private"}, "analysis": {"status": "PHI_PENDING"}, "recommendation": {"stage": "접촉·상담", "next_action": "review"}}]
    added = laptop_agent.import_gmail_recommendations(items)
    record = json.loads(path.read_text(encoding="utf-8"))[0]
    assert len(added) == 1
    assert "person@example.com" not in json.dumps(record)
    assert "private" not in json.dumps(record)
    assert laptop_agent.import_gmail_recommendations(items) == []
