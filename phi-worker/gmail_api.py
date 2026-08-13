"""Direct Gmail API reader. Uses gmail.readonly only; attachments are never fetched."""
import base64
import os
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def _paths():
    base = Path.home() / "AleFrontier"
    local = Path(__file__).with_name("credentials.json")
    credentials = Path(os.getenv("GMAIL_OAUTH_CREDENTIALS", local if local.exists() else base / "credentials.json"))
    return credentials, Path(os.getenv("GMAIL_OAUTH_TOKEN", base / "gmail-token.json"))


def gmail_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    credentials_path, token_path = _paths()
    creds = Credentials.from_authorized_user_file(token_path, SCOPES) if token_path.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                raise RuntimeError(f"Gmail OAuth credentials not found: {credentials_path}")
            creds = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES).run_local_server(port=0)
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return build("gmail", "v1", credentials=creds)


def _headers(payload):
    return {item["name"].lower(): item["value"] for item in payload.get("headers", [])}


def _text_part(payload):
    if payload.get("mimeType") == "text/plain" and payload.get("body", {}).get("data"):
        return base64.urlsafe_b64decode(payload["body"]["data"] + "===").decode("utf-8", errors="replace")
    for part in payload.get("parts", []):
        text = _text_part(part)
        if text:
            return text
    return ""


def _attachments(payload):
    found = []
    for part in payload.get("parts", []):
        body = part.get("body", {})
        if part.get("filename") and body.get("attachmentId"):
            found.append({"name": part["filename"], "mime_type": part.get("mimeType"), "size": body.get("size")})
        found.extend(_attachments(part))
    return found


def read_inbox(query=None, limit=20):
    service = gmail_service()
    query = query or os.getenv("GMAIL_QUERY", "in:inbox -category:promotions -in:spam -in:trash")
    listing = service.users().messages().list(userId="me", q=query, maxResults=limit).execute()
    emails = []
    for item in listing.get("messages", []):
        message = service.users().messages().get(userId="me", id=item["id"], format="full").execute()
        payload = message.get("payload", {})
        headers = _headers(payload)
        emails.append({"id": message["id"], "from_": headers.get("from", "unknown"), "subject": headers.get("subject", "(no subject)"), "body": _text_part(payload) or message.get("snippet", ""), "email_ts": message.get("internalDate"), "attachments": _attachments(payload)})
    return {"emails": emails}
