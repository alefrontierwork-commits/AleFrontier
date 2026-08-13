"""End-to-end local usage scenario with no external mail or model writes."""

import json

import gmail_sync
import laptop_agent
from gmail_poll import process_payload
from manual_review import apply_review, start_case
from review_pipeline import Status, save_phi_learning_case


def test_readonly_mail_to_phi_learning_flow(monkeypatch, tmp_path):
    data_file = tmp_path / "agent_records.json"
    monkeypatch.setattr(laptop_agent, "DATA_FILE", data_file)
    monkeypatch.setattr(gmail_sync, "analyze_mail_with_phi", lambda _record, _token=None: {
        "status": "PHI_ANALYZED", "summary": "proposal request", "stage": gmail_sync.STAGES[3], "urgency": "normal"
    })
    result = process_payload({"emails": [{
        "id": "message-1", "from_": "client@example.com", "subject": "Proposal", "body": "Please send a proposal.",
    }]}, state=tmp_path / "seen.json")

    assert result["registered"] == 1
    stored = json.loads(data_file.read_text(encoding="utf-8"))[0]
    assert "client@example.com" not in json.dumps(stored)
    assert "Please send a proposal." not in json.dumps(stored)

    cases = tmp_path / "cases.json"
    case = start_case(stored["id"], data_file, str(cases))
    apply_review(case, "CODEX", {"status": "REVIEWED", "findings": [], "improvements": ["Keep proposal scope explicit"]})
    apply_review(case, "CLAUDE", {"status": "REVIEWED", "findings": []})
    case.approve(True, "approved")
    apply_review(case, "CLAUDE_FINAL", {"passed": True})
    case.sanitize_for_phi()
    case.mark_phi_learning_ready()
    learning_file = tmp_path / "phi_learning.jsonl"
    save_phi_learning_case(case, str(learning_file))

    assert case.status is Status.PHI_LEARNING_READY
    assert "client@example.com" not in learning_file.read_text(encoding="utf-8")
