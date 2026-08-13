import base64

from gmail_api import _attachments, _headers, _text_part


def test_message_extractors_keep_text_and_attachment_metadata_only():
    encoded = base64.urlsafe_b64encode(b"Inquiry body").decode().rstrip("=")
    payload = {"headers": [{"name": "From", "value": "a@example.com"}], "parts": [
        {"mimeType": "text/plain", "body": {"data": encoded}},
        {"mimeType": "application/pdf", "filename": "brief.pdf", "body": {"attachmentId": "blocked", "size": 10}},
    ]}
    assert _headers(payload)["from"] == "a@example.com"
    assert _text_part(payload) == "Inquiry body"
    assert _attachments(payload) == [{"name": "brief.pdf", "mime_type": "application/pdf", "size": 10}]
