"""Validate the shape and coverage of a proposed robot safety checklist."""

import json
import pathlib
import sys


def validate(document):
    requirements = document.get("requirements", [])
    checklist = document.get("checklist", [])
    if not isinstance(requirements, list) or not isinstance(checklist, list):
        raise ValueError("requirements and checklist must be lists")
    ids = [item.get("id") for item in requirements if isinstance(item, dict)]
    if len(ids) != len(requirements) or any(not isinstance(rid, str) or not rid for rid in ids) or len(set(ids)) != len(ids):
        raise ValueError("invalid or duplicate requirement id")
    seen = set()
    for item in checklist:
        if not isinstance(item, dict) or item.get("requirement_id") not in ids:
            raise ValueError("unknown requirement id")
        rid = item["requirement_id"]
        if rid in seen or any(not isinstance(item.get(key), str) or not item[key].strip() for key in ("input", "expected")):
            raise ValueError("duplicate id or empty test field")
        seen.add(rid)
    if seen != set(ids):
        raise ValueError(f"missing requirements: {sorted(set(ids) - seen)}")
    return len(seen)


if __name__ == "__main__":
    document = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(f"validated {validate(document)} robot safety requirements; semantic review still required")
