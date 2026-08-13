"""Process a read-only Gmail connector export once and write recommendations."""
import argparse
import json
import os
from pathlib import Path

from audit_log import write_event
from gmail_sync import process_new_gmail_payload
from laptop_agent import import_gmail_recommendations


def main():
    parser = argparse.ArgumentParser(description="Read-only Gmail polling bridge")
    parser.add_argument("input", type=Path, help="JSON exported from the Gmail connector")
    parser.add_argument("--output", type=Path, default=Path.home() / "AleFrontier" / "gmail_recommendations.json")
    parser.add_argument("--state", type=Path, default=Path.home() / "AleFrontier" / "gmail_seen_ids.json")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = process_new_gmail_payload(payload, state_file=str(args.state))
        registered = import_gmail_recommendations(result)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        write_event("gmail_poll", "completed", path=os.getenv("ALEFRONTIER_AUDIT_FILE"))
        print(json.dumps({"processed": len(result), "registered": len(registered), "output": str(args.output)}, ensure_ascii=False))
    except Exception as exc:
        write_event("gmail_poll", "failed", error_code=type(exc).__name__, path=os.getenv("ALEFRONTIER_AUDIT_FILE"))
        raise


if __name__ == "__main__":
    main()
