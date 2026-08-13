import pytest

from mail_readonly import BLOCKED_ACTIONS, build_analysis_input, ingest_mail, assert_allowed


def test_mail_keeps_attachment_metadata_only():
    mail = ingest_mail({
        "message_id": "m1", "sender": "a@example.com", "subject": "Hi", "body": "Need help.",
        "attachments": [{"name": "secret.pdf", "content_type": "application/pdf", "size": 42, "content": "must not pass"}],
    })
    assert mail["requires_human_attachment_review"] is True
    assert mail["attachments"][0]["name"] == "secret.pdf"
    assert "content" not in mail["attachments"][0]
    assert "secret.pdf" not in build_analysis_input(mail)


@pytest.mark.parametrize("action", sorted(BLOCKED_ACTIONS))
def test_unsafe_mail_actions_are_blocked(action):
    with pytest.raises(PermissionError):
        assert_allowed(action)


def test_required_mail_fields_are_validated():
    with pytest.raises(ValueError):
        ingest_mail({"message_id": "m1", "sender": "a@example.com", "subject": "Hi"})
