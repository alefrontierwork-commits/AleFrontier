"""Fetch Gmail read-only data and pass it into the existing task recommender."""
import json
from pathlib import Path

from audit_log import write_event
from automation_control import ensure_automation_allowed
from gmail_api import read_inbox
from gmail_poll import process_payload


def main():
    try:
        ensure_automation_allowed("gmail_api_poll")
        result = process_payload(read_inbox())
        write_event("gmail_api_poll", "completed", processed=result["processed"], registered=result["registered"])
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        write_event("gmail_api_poll", "failed", error_code=type(exc).__name__)
        raise


if __name__ == "__main__":
    main()
