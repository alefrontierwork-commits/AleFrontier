"""Read-only bridge: Upwork job-alert emails -> scored job recommendations.

Never fetches Upwork; only reads emails the user already receives from a
saved-search alert (a subscription Upwork itself sends), matching
job_recommendation.py's "never fetch" rule. Scoring and recommendation
follow job_recommendation.score_job(); a human still decides whether to
apply.
"""
import argparse
import json
import os
from pathlib import Path
from typing import Any

from audit_log import write_event
from automation_control import ensure_automation_allowed
from job_recommendation import ingest_job, score_job
from upwork_job_mail import extract_jobs_from_email, is_job_alert_sender

DEFAULT_STATE = Path.home() / "AleFrontier" / "job_mail_seen_ids.json"
DEFAULT_OUTPUT = Path.home() / "AleFrontier" / "job_recommendations.json"


def process_job_alert_payload(payload: dict[str, Any], state_file: str | None = None) -> list[dict[str, Any]]:
    """Score only new Upwork job-alert emails; dedupe by job_id, not mailbox state."""
    path = Path(state_file or DEFAULT_STATE)
    seen = set(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else set()
    results = []
    for mail in payload.get("emails", []):
        sender = mail.get("from_") or mail.get("sender") or ""
        if not is_job_alert_sender(sender):
            continue
        for raw in extract_jobs_from_email({
            "message_id": mail.get("id") or mail.get("message_id"),
            "subject": mail.get("subject"),
            "body": mail.get("body") or mail.get("snippet") or "",
        }):
            dedup_key = f"{raw['source_message_id']}:{raw['job_id']}"
            if dedup_key in seen:
                continue
            job = ingest_job({k: v for k, v in raw.items() if k not in ("source_url", "source_message_id")})
            results.append({"job": job, "score": score_job(job), "source_url": raw["source_url"], "source_message_id": raw["source_message_id"]})
            seen.add(dedup_key)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(sorted(seen), ensure_ascii=False, indent=2), encoding="utf-8")
    return results


def process_payload(payload, output=None, state=None):
    ensure_automation_allowed("job_mail_poll")
    from laptop_agent import import_job_recommendations
    result = process_job_alert_payload(payload, state_file=str(state) if state else None)
    registered = import_job_recommendations(result)
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"processed": len(result), "registered": len(registered), "output": str(output) if output else None}


def main():
    parser = argparse.ArgumentParser(description="Read-only Upwork job-alert-mail scoring bridge")
    parser.add_argument("input", type=Path, help="JSON exported from the Gmail connector")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = process_payload(payload, args.output, args.state)
        write_event("job_mail_poll", "completed", path=os.getenv("ALEFRONTIER_AUDIT_FILE"),
                    processed=result["processed"], registered=result["registered"])
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        write_event("job_mail_poll", "failed", error_code=type(exc).__name__, path=os.getenv("ALEFRONTIER_AUDIT_FILE"))
        raise


if __name__ == "__main__":
    main()
