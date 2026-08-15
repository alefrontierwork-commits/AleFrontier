"""Generate a content-free operational monitoring report from audit JSONL logs."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from safe_audit import record


AGENT_EVENTS = {"request_completed", "request_failed", "request_blocked"}


def read_events(log_path: Path) -> tuple[list[dict], int]:
    events, invalid = [], 0
    if not log_path.is_file():
        return events, invalid
    for line in log_path.read_text(encoding="utf-8").splitlines():
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            invalid += 1
            continue
        # Audit logs should be metadata-only. Ignore unexpected records rather
        # than copying their contents into an operational report.
        if not isinstance(item, dict) or item.get("component") != "agent_runner" or item.get("event") not in AGENT_EVENTS:
            continue
        events.append({key: item[key] for key in ("event", "duration_ms", "error", "reason", "priority", "timestamp") if key in item})
    return events, invalid


def build_report(events: list[dict], invalid_log_lines: int, latency_warning_ms: int = 5000) -> dict:
    counts = Counter(item["event"] for item in events)
    durations = [item["duration_ms"] for item in events if isinstance(item.get("duration_ms"), (int, float))]
    errors = Counter(item.get("error") or item.get("reason") for item in events if item.get("error") or item.get("reason"))
    completed = counts["request_completed"]
    total = len(events)
    average_duration = round(sum(durations) / len(durations), 2) if durations else None
    alerts = []
    if invalid_log_lines:
        alerts.append({"level": "warning", "code": "INVALID_LOG_LINES", "count": invalid_log_lines})
    if total == 0:
        alerts.append({"level": "warning", "code": "NO_AGENT_EVENTS"})
    if durations and max(durations) > latency_warning_ms:
        alerts.append({"level": "warning", "code": "LATENCY_THRESHOLD_EXCEEDED", "max_duration_ms": max(durations), "threshold_ms": latency_warning_ms})
    if counts["request_failed"]:
        alerts.append({"level": "warning", "code": "AGENT_FAILURES", "count": counts["request_failed"]})
    return {
        "report_type": "ALEFRONTIER_AGENT_MONITORING_REPORT",
        "created_at": datetime.now(UTC).isoformat(),
        "data_policy": "Metadata-only audit aggregation; request content is never read into this report.",
        "period": {"event_count": total},
        "metrics": {
            "approval_pending_count": completed,
            "blocked_count": counts["request_blocked"],
            "failed_count": counts["request_failed"],
            "success_rate_percent": round((completed / total) * 100, 2) if total else None,
            "average_duration_ms": average_duration,
            "max_duration_ms": max(durations) if durations else None,
            "error_categories": dict(errors),
        },
        "alerts": alerts,
        "recommended_action": "Human review required before any deployment or external action.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a metadata-only PC agent monitoring report.")
    parser.add_argument("--log", type=Path, default=Path("logs") / "agent_runner.jsonl", help="Agent audit JSONL")
    parser.add_argument("--output", type=Path, required=True, help="Monitoring report JSON")
    parser.add_argument("--latency-warning-ms", type=int, default=5000, help="Latency alert threshold")
    args = parser.parse_args()
    events, invalid = read_events(args.log)
    report = build_report(events, invalid, args.latency_warning_ms)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    record("monitoring_report", "report_created", event_count=len(events), alert_count=len(report["alerts"]))


if __name__ == "__main__":
    main()
