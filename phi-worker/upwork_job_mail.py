"""Read-only parser for Upwork job-alert email digests.

Upwork sends job-alert emails only for saved searches the user already
subscribed to inside Upwork itself. This module reads the body Gmail has
already delivered; it never contacts Upwork and never fetches a job URL,
matching job_recommendation.py's "never fetch" rule.
"""
import re
from email.utils import parseaddr
from typing import Any

JOB_URL_RE = re.compile(r"https?://(?:www\.)?upwork\.com/jobs/~([A-Za-z0-9_]+)", re.IGNORECASE)
BUDGET_RE = re.compile(r"\$\s?([\d,]+(?:\.\d{1,2})?)")
SKILLS_RE = re.compile(r"skills?\s*[:\-]\s*(.+)", re.IGNORECASE)
POSTED_RE = re.compile(r"^posted\b", re.IGNORECASE)
NOISE_LINE_RE = re.compile(r"^(posted|budget|hourly|fixed[- ]price|view job|skills?)\b", re.IGNORECASE)


def is_job_alert_sender(sender: str) -> bool:
    """True only for mail actually sent by upwork.com, per the From header."""
    _, address = parseaddr(sender or "")
    address = address.lower()
    return address.endswith("@upwork.com") or address.endswith(".upwork.com")


def _extract_title(block_lines: list[str]) -> str | None:
    posted_idx = next((i for i, line in enumerate(block_lines) if POSTED_RE.match(line.strip())), None)
    if posted_idx is not None:
        for j in range(posted_idx - 1, -1, -1):
            text = block_lines[j].strip()
            if text:
                return text
    for line in block_lines:
        text = line.strip("-* \t")
        if text and not NOISE_LINE_RE.match(text) and not JOB_URL_RE.search(text):
            return text
    return None


def _extract_budget(block: str) -> float | None:
    amounts = [float(match.replace(",", "")) for match in BUDGET_RE.findall(block)]
    return max(amounts) if amounts else None


def _extract_skills(block: str) -> tuple[str, ...]:
    match = SKILLS_RE.search(block)
    if not match:
        return ()
    return tuple(skill.strip() for skill in match.group(1).split(",") if skill.strip())


def _extract_description(block_lines: list[str], title: str | None) -> str:
    kept = [
        text for line in block_lines
        if (text := line.strip()) and text != title
        and not NOISE_LINE_RE.match(text) and not JOB_URL_RE.search(text) and not SKILLS_RE.match(text)
    ]
    return " ".join(kept)[:2000]


def extract_jobs_from_email(mail: dict[str, Any]) -> list[dict[str, Any]]:
    """Split one alert email into per-job payloads for job_recommendation.ingest_job.

    A single alert can contain several jobs; each is anchored by its own
    Upwork job URL, which is only ever read here, never requested.
    """
    body = mail.get("body") or ""
    matches = list(JOB_URL_RE.finditer(body))
    if not matches:
        return []
    subject = (mail.get("subject") or "").strip()
    jobs = []
    start = 0
    for match in matches:
        block = body[start:match.start()]
        lines = block.splitlines()
        title = _extract_title(lines) or subject or None
        if title:
            jobs.append({
                "job_id": match.group(1),
                "platform": "Upwork",
                "title": title,
                "description": _extract_description(lines, title) or "(본문에서 설명을 추출하지 못함 — 원문 이메일 확인 필요)",
                "budget": _extract_budget(block),
                "skills": _extract_skills(block),
                "source_url": match.group(0),
                "source_message_id": mail.get("message_id") or mail.get("id"),
            })
        start = match.end()
    return jobs
