"""Validate and store synthetic robot telemetry offline."""

import json
import math
import pathlib


def validate(event):
    if not isinstance(event, dict):
        raise ValueError("telemetry must be an object")
    if not isinstance(event.get("event_id"), str) or not event["event_id"].strip():
        raise ValueError("event_id is required")
    if not isinstance(event.get("robot_id"), str) or not event["robot_id"].strip():
        raise ValueError("robot_id is required")
    if not isinstance(event.get("timestamp_ms"), int) or isinstance(event["timestamp_ms"], bool) or event["timestamp_ms"] < 0:
        raise ValueError("invalid timestamp_ms")
    for key in ("x_m", "y_m", "obstacle_m"):
        value = event.get(key)
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
            raise ValueError(f"invalid {key}")
    if event["obstacle_m"] < 0:
        raise ValueError("distance must be nonnegative")
    if not isinstance(event.get("estop"), bool):
        raise ValueError("estop must be boolean")
    return event


def append_event(path, event):
    validate(event)
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("event_json")
    parser.add_argument("output_jsonl")
    args = parser.parse_args()
    append_event(args.output_jsonl, json.loads(pathlib.Path(args.event_json).read_text(encoding="utf-8")))
    print("one synthetic telemetry event stored locally; AWS was not contacted")
