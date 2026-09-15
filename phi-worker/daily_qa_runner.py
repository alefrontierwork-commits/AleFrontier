"""Offline daily schedule and QA runner.

The runner reads the checked-in Notion schedule snapshot.  It never calls the
Notion API, publishes a listing, or processes customer data.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {"id", "date", "team", "title", "minutes", "deqa_url"}
REQUIRED_MINUTES = {"deqa", "main", "support", "qa", "report", "total"}
PROFILES = ("schedule", "product01")


def load_schedule(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("schedule must be a JSON list")
    return payload


def select_day(rows: list[dict[str, Any]], requested_date: str) -> dict[str, Any]:
    matches = [row for row in rows if row.get("date") == requested_date]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one schedule row for {requested_date}; found {len(matches)}")
    return matches[0]


def validate_day(row: dict[str, Any]) -> list[str]:
    errors = [f"missing field: {field}" for field in sorted(REQUIRED_FIELDS - row.keys())]
    minutes = row.get("minutes")
    if not isinstance(minutes, dict):
        return [*errors, "minutes must be an object"]
    errors.extend(f"missing minutes field: {field}" for field in sorted(REQUIRED_MINUTES - minutes.keys()))
    if not errors:
        expected_total = sum(int(minutes[name]) for name in REQUIRED_MINUTES - {"total"})
        if int(minutes["total"]) != expected_total:
            errors.append(f"minutes.total is {minutes['total']}; expected {expected_total}")
    if not str(row.get("deqa_url", "")).startswith("https://app.notion.com/"):
        errors.append("deqa_url is not a Notion page URL")
    return errors


def qa_commands(repo: Path, profile: str) -> list[list[str]]:
    if profile == "schedule":
        return []
    if profile != "product01":
        raise ValueError(f"unknown QA profile: {profile}")
    node = shutil.which("node")
    if not node:
        raise RuntimeError("product01 QA requires Node.js")
    return [
        [sys.executable, str(repo / "products/01-data-cleaning-toolkit/verify_product.py")],
        [node, str(repo / "products/01-data-cleaning-toolkit/test_cleaning_script.mjs")],
    ]


def run_checks(repo: Path, profile: str, dry_run: bool) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for command in qa_commands(repo, profile):
        if dry_run:
            records.append({"command": command, "status": "NOT_RUN"})
            continue
        completed = subprocess.run(
            command,
            cwd=repo,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            check=False,
        )
        records.append(
            {
                "command": command,
                "status": "PASS" if completed.returncode == 0 else "FAIL",
                "exit_code": completed.returncode,
                "stdout_tail": completed.stdout[-2000:],
                "stderr_tail": completed.stderr[-2000:],
            }
        )
    return records


def build_report(repo: Path, schedule_path: Path, requested_date: str, profile: str, dry_run: bool) -> dict[str, Any]:
    row = select_day(load_schedule(schedule_path), requested_date)
    schedule_errors = validate_day(row)
    checks = run_checks(repo, profile, dry_run) if not schedule_errors else []
    checks_passed = all(record.get("status") != "FAIL" for record in checks)
    return {
        "report_type": "ALEFRONTIER_DAILY_SCHEDULE_QA",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mode": "OFFLINE_NOTION_SNAPSHOT",
        "external_actions": 0,
        "notion_write_actions": 0,
        "schedule_source": str(schedule_path),
        "date": requested_date,
        "schedule": {key: row[key] for key in ("id", "date", "team", "title", "minutes", "deqa_url")},
        "schedule_errors": schedule_errors,
        "qa_profile": profile,
        "dry_run": dry_run,
        "checks": checks,
        "verdict": "PASS" if not schedule_errors and checks_passed else "FAIL",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run an offline daily schedule and QA check.")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--schedule", type=Path, default=None)
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--profile", choices=PROFILES, default="schedule")
    parser.add_argument("--output-dir", type=Path, default=Path("reports/daily-qa"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    repo = args.repo.resolve()
    schedule_path = (args.schedule or repo / "planning/2026-autumn/schedule.json").resolve()
    output_dir = args.output_dir.resolve()
    try:
        report = build_report(repo, schedule_path, args.date, args.profile, args.dry_run)
    except (OSError, ValueError, RuntimeError) as error:
        report = {"report_type": "ALEFRONTIER_DAILY_SCHEDULE_QA", "date": args.date, "verdict": "FAIL", "error": str(error)}
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{args.date}-{args.profile}.json"
    output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"daily QA report: {output_path}")
    print(f"verdict: {report['verdict']}")
    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
