"""Content-free operational status for the local laptop agent."""

import argparse
import collections
import json
from pathlib import Path


def _rows(path: Path):
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def build_status(audit_file=None, data_file=None):
    """Return counters only: mail and model content are never exposed."""
    root = Path.home() / "AleFrontier"
    audit_rows = _rows(Path(audit_file or root / "audit.jsonl"))
    records_path = Path(data_file or root / "agent_records.json")
    records = json.loads(records_path.read_text(encoding="utf-8")) if records_path.exists() else []
    latest = audit_rows[-1] if audit_rows else {}
    return {
        "work_count": len(records),
        "work_status_counts": dict(collections.Counter(row.get("status", "UNKNOWN") for row in records)),
        "analysis_status_counts": dict(collections.Counter(row.get("result", {}).get("analysis_status", "UNKNOWN") for row in records)),
        "event_counts": dict(collections.Counter(row.get("event", "unknown") for row in audit_rows)),
        "failure_counts": dict(collections.Counter(row.get("error_code") for row in audit_rows if row.get("status") == "failed")),
        "last_event": {key: latest.get(key) for key in ("at", "event", "status", "processed", "registered", "error_code") if latest.get(key) is not None},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit-file")
    parser.add_argument("--data-file")
    args = parser.parse_args()
    print(json.dumps(build_status(args.audit_file, args.data_file), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
