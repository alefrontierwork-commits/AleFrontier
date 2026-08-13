"""Show content-free operational counters from local AleFrontier audit logs."""

import argparse
import collections
import json
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log-dir", default=os.getenv("ALEFRONTIER_LOG_DIR", Path(__file__).with_name("logs")))
    args = parser.parse_args()
    counts, errors, latest = collections.Counter(), collections.Counter(), None
    for path in Path(args.log_dir).glob("*.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            counts[event.get("event", "unknown")] += 1
            if event.get("error"):
                errors[event["error"]] += 1
            latest = max(latest, event.get("timestamp", "")) if latest else event.get("timestamp")
    print(json.dumps({"latest_event": latest, "event_counts": counts, "error_counts": errors}, indent=2))


if __name__ == "__main__":
    main()
