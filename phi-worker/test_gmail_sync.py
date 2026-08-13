import json

import gmail_sync
from gmail_sync import STAGES, analyze_mail_with_phi, classify_stage, import_gmail_results, learning_context, process_gmail_payload, process_new_gmail_payload, recommend_next_action


def test_gmail_sync_keeps_body_only_and_attachment_metadata(tmp_path):
    result = import_gmail_results({"emails": [{
        "id": "m1", "from_": "customer@example.com", "subject": "Inquiry", "snippet": "Need an agent.",
        "attachments": [{"name": "brief.pdf", "mime_type": "application/pdf", "size": 100, "content": "blocked"}],
    }]}, str(tmp_path / "mail.json"))
    assert result[0]["mail"]["subject"] == "Inquiry"
    assert result[0]["mail"]["attachments"][0]["name"] == "brief.pdf"
    assert "brief.pdf" not in result[0]["phi_input"]
    assert "content" not in result[0]["mail"]["attachments"][0]


def test_local_phi_analysis_parses_json_and_masks_email(monkeypatch):
    result = import_gmail_results({"emails": [{"id": "m1", "from_": "a@example.com", "subject": "Hi", "snippet": "Need help."}]})
    captured = {}
    class Response:
        def read(self): return json.dumps({"response": json.dumps({"stage": "접촉·상담", "summary": "ok"})}, ensure_ascii=False).encode()
        def __enter__(self): return self
        def __exit__(self, *_args): return False
    def fake_open(request, timeout):
        captured["body"] = request.data.decode()
        return Response()
    monkeypatch.setattr(gmail_sync, "urlopen", fake_open)
    analysis = analyze_mail_with_phi(result[0])
    assert analysis["status"] == "PHI_ANALYZED"
    assert analysis["stage"] == "접촉·상담"
    assert "a@example.com" not in captured["body"]


def test_stage_classification_uses_phi_or_safe_fallback():
    assert classify_stage({"stage": "제안·계약"})["stage_source"] == "PHI"
    assert classify_stage({}, "견적과 계약 범위를 확인하고 싶습니다.")["stage"] == "제안·계약"


def test_invalid_phi_stage_falls_back_instead_of_claiming_success(monkeypatch):
    record = import_gmail_results({"emails": [{"id": "m4", "from_": "a@example.com", "subject": "Hi", "snippet": "Need help."}]})[0]
    class Response:
        def read(self): return json.dumps({"response": json.dumps({"stage": "unknown", "summary": "ok"})}).encode()
        def __enter__(self): return self
        def __exit__(self, *_args): return False
    monkeypatch.setattr(gmail_sync, "urlopen", lambda *_args, **_kwargs: Response())
    assert analyze_mail_with_phi(record) == {"status": "PHI_FALLBACK", "reason": "INVALID_STAGE"}


def test_specific_contract_signal_overrides_wrong_phi_stage():
    result = classify_stage({"stage": STAGES[0]}, "Please send an estimate and contract proposal.")
    assert result == {"stage": STAGES[3], "stage_valid": True, "stage_source": "RULE_OVERRIDE"}


def test_learning_context_uses_only_sanitized_improvements(monkeypatch):
    monkeypatch.setattr(gmail_sync, "load_phi_learning_cases", lambda: [{"data": {"improvements": ["Use contract stage", 3]}}, {"data": {"email": "hidden@example.com"}}])
    assert learning_context() == "- Use contract stage"


def test_next_action_requires_human_approval():
    result = recommend_next_action({"classification": {"stage": "리드 확보"}})
    assert result["requires_human_approval"] is True


def test_process_gmail_payload_adds_classification_and_recommendation():
    result = process_gmail_payload({"emails": [{"id": "m2", "from_": "customer@example.com", "subject": "Inquiry", "body": "Need help."}]})
    assert "classification" in result[0]["analysis"]
    assert result[0]["recommendation"]["requires_human_approval"] is True


def test_process_new_gmail_payload_deduplicates_without_mailbox_writes(tmp_path):
    payload = {"emails": [{"id": "m3", "from_": "customer@example.com", "subject": "Inquiry", "body": "Need help."}]}
    state = str(tmp_path / "seen.json")
    assert len(process_new_gmail_payload(payload, state_file=state)) == 1
    assert process_new_gmail_payload(payload, state_file=state) == []
