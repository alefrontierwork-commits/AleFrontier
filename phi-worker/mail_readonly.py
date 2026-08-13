"""Read-only mail intake for AleFrontier.

This module intentionally has no send, delete, download, or attachment-open
operation. It accepts already-fetched mail metadata so a future connector can
be granted read-only access without exposing unsafe actions to the agent.
"""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


BLOCKED_ACTIONS = frozenset({"send", "reply", "forward", "delete", "download_attachment", "open_attachment", "analyze_attachment"})


@dataclass(frozen=True)
class AttachmentMetadata:
    name: str
    content_type: str | None = None
    size: int | None = None
    opened: bool = False
    downloaded: bool = False
    analyzed: bool = False


@dataclass(frozen=True)
class ReadOnlyMail:
    message_id: str
    sender: str
    subject: str
    body: str
    received_at: str | None
    attachments: tuple[AttachmentMetadata, ...]
    requires_human_attachment_review: bool


def assert_allowed(action: str) -> None:
    if action in BLOCKED_ACTIONS:
        raise PermissionError(f"Mail action blocked: {action}")


def ingest_mail(payload: dict[str, Any]) -> dict[str, Any]:
    """Sanitize a connector payload while keeping attachments metadata-only."""
    required = ("message_id", "sender", "subject", "body")
    if any(not isinstance(payload.get(field), str) or not payload[field].strip() for field in required):
        raise ValueError("message_id, sender, subject, and body are required")

    attachments = []
    for item in payload.get("attachments", []) or []:
        if not isinstance(item, dict) or not item.get("name"):
            continue
        attachments.append(AttachmentMetadata(
            name=str(item["name"]),
            content_type=item.get("content_type"),
            size=item.get("size"),
        ))

    mail = ReadOnlyMail(
        message_id=payload["message_id"],
        sender=payload["sender"],
        subject=payload["subject"],
        body=payload["body"],
        received_at=payload.get("received_at"),
        attachments=tuple(attachments),
        requires_human_attachment_review=bool(attachments),
    )
    return asdict(mail)


def build_analysis_input(mail: dict[str, Any]) -> str:
    """Return only sender, subject, and body for Phi; never attachment data."""
    return f"From: {mail['sender']}\nSubject: {mail['subject']}\n\n{mail['body']}"


def demo() -> None:
    result = ingest_mail({
        "message_id": "mail-001",
        "sender": "customer@example.com",
        "subject": "AI automation inquiry",
        "body": "We need help automating invoice processing.",
        "attachments": [{"name": "requirements.pdf", "content_type": "application/pdf", "size": 1200}],
    })
    assert result["attachments"][0]["opened"] is False
    assert "requirements.pdf" not in build_analysis_input(result)
    try:
        assert_allowed("send")
    except PermissionError:
        pass
    else:
        raise AssertionError("send must remain blocked")


if __name__ == "__main__":
    demo()
