"""Process a read-only Gmail connector export once and write recommendations."""
import argparse
import json
import os
from pathlib import Path

from audit_log import write_event
from automation_control import ensure_automation_allowed
from gmail_sync import process_new_gmail_payload
from laptop_agent import import_gmail_recommendations


def process_payload(payload, output=None, state=None):
    ensure_automation_allowed("gmail_poll")
    result = process_new_gmail_payload(payload, state_file=str(state) if state else None)
    registered = import_gmail_recommendations(result)
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"processed": len(result), "registered": len(registered), "output": str(output) if output else None}


def main():
    parser = argparse.ArgumentParser(description="Read-only Gmail polling bridge")
    parser.add_argument("input", type=Path, help="JSON exported from the Gmail connector")
    parser.add_argument("--output", type=Path, default=Path.home() / "AleFrontier" / "gmail_recommendations.json")
    parser.add_argument("--state", type=Path, default=Path.home() / "AleFrontier" / "gmail_seen_ids.json")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = process_payload(payload, args.output, args.state)
        write_event("gmail_poll", "completed", path=os.getenv("ALEFRONTIER_AUDIT_FILE"),
                    processed=result["processed"], registered=result["registered"])
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        write_event("gmail_poll", "failed", error_code=type(exc).__name__, path=os.getenv("ALEFRONTIER_AUDIT_FILE"))
        raise


if __name__ == "__main__":
    main()
