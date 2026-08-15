import json

from monitor_status import build_status


def test_monitor_returns_counters_without_mail_content(tmp_path):
    audit = tmp_path / "audit.jsonl"
    audit.write_text(json.dumps({"at": "2026-08-13T00:00:00Z", "event": "gmail_api_poll", "status": "completed", "processed": 2, "registered": 1}) + "\n", encoding="utf-8")
    records = tmp_path / "agent_records.json"
    records.write_text(json.dumps([{"status": "DRAFT", "result": {"analysis_status": "PHI_ANALYZED"}, "input": "private mail body"}]), encoding="utf-8")

    status = build_status(audit, records)

    assert status["work_status_counts"] == {"DRAFT": 1}
    assert status["last_event"]["processed"] == 2
    assert status["pc_queue"]["automation_state"] in {"NORMAL", "PAUSED", "EMERGENCY_STOP", "RECOVERY_REQUIRED"}
    assert "private mail body" not in json.dumps(status)
