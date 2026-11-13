"""Plan deduplicated replay from a local JSONL queue; no network is used."""

import json
import pathlib
import sys

from telemetry import validate


def unique_events(lines):
    seen = {}
    events = []
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            event = validate(json.loads(line))
        except (ValueError, json.JSONDecodeError) as error:
            raise ValueError(f"line {number}: {error}") from error
        if event["event_id"] in seen and seen[event["event_id"]] != event:
            raise ValueError(f"line {number}: conflicting payload for event_id")
        if event["event_id"] not in seen:
            events.append(event)
            seen[event["event_id"]] = event
    return events


if __name__ == "__main__":
    lines = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
    events = unique_events(lines)
    print(f"{len(events)} unique events ready for a future transport; no AWS delivery occurred")
