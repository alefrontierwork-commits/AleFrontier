"""Fetch Gmail read-only data and score any Upwork job-alert emails found."""
import json

from audit_log import write_event
from automation_control import ensure_automation_allowed
from gmail_api import read_inbox
from job_mail_poll import process_payload

JOB_ALERT_QUERY = "from:(upwork.com) newer_than:2d"


def main():
    try:
        ensure_automation_allowed("job_mail_api_poll")
        result = process_payload(read_inbox(query=JOB_ALERT_QUERY, limit=50))
        write_event("job_mail_api_poll", "completed", processed=result["processed"], registered=result["registered"])
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        write_event("job_mail_api_poll", "failed", error_code=type(exc).__name__)
        raise


if __name__ == "__main__":
    main()
