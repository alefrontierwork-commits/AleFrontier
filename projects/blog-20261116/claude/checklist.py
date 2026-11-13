"""Validate a proposed requirement-to-test checklist; no Claude call is made."""

import json
import sys


def validate(requirements, checklist):
    expected = {item["id"] for item in requirements}
    if len(expected) != len(requirements):
        raise ValueError("duplicate requirement id")
    seen = set()
    for item in checklist:
        rid = item.get("requirement_id")
        if rid not in expected or rid in seen:
            raise ValueError("unknown or duplicate requirement id")
        if not isinstance(item.get("test"), str) or not item["test"].strip():
            raise ValueError("empty test")
        if not isinstance(item.get("expected"), str) or not item["expected"].strip():
            raise ValueError("empty expected result")
        seen.add(rid)
    missing = expected - seen
    if missing:
        raise ValueError(f"missing requirements: {', '.join(sorted(missing))}")
    return len(seen)


if __name__ == "__main__":
    source = json.load(open(sys.argv[1], encoding="utf-8"))
    print(f"validated {validate(source['requirements'], source['checklist'])} requirements")
