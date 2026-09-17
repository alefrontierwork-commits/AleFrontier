"""Small, fail-closed CSV intake exercise using synthetic data only."""

from __future__ import annotations

import csv
import json
import re
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ("record_id", "amount", "event_date")
RECORD_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")
EVENT_DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate_csv(path: Path) -> dict[str, Any]:
    """Return ACCEPTED only when every row satisfies the declared contract."""
    with path.open("r", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            return {"status": "REVIEW", "accepted_rows": 0, "issues": ["missing_header"]}

        duplicate_columns = _duplicates(reader.fieldnames)
        if duplicate_columns:
            return {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": [f"duplicate_columns:{','.join(duplicate_columns)}"],
            }

        missing_columns = [column for column in REQUIRED_COLUMNS if column not in reader.fieldnames]
        if missing_columns:
            return {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": [f"missing_columns:{','.join(missing_columns)}"],
            }

        unexpected_columns = [column for column in reader.fieldnames if column not in REQUIRED_COLUMNS]
        if unexpected_columns:
            return {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": [f"unexpected_columns:{','.join(unexpected_columns)}"],
            }

        issues: list[str] = []
        accepted_rows = 0
        seen_record_ids: set[str] = set()
        for line_number, row in enumerate(reader, start=2):
            row_issues = _validate_row(row, seen_record_ids)
            if row_issues:
                issues.extend(f"line_{line_number}:{issue}" for issue in row_issues)
            else:
                accepted_rows += 1

    return {
        "status": "ACCEPTED" if not issues else "REVIEW",
        "accepted_rows": accepted_rows if not issues else 0,
        "issues": issues,
    }


def _duplicates(columns: list[str]) -> list[str]:
    """Return duplicate column names once, preserving first duplicate order."""
    seen: set[str] = set()
    duplicates: list[str] = []
    for column in columns:
        if column in seen and column not in duplicates:
            duplicates.append(column)
        seen.add(column)
    return duplicates


def _validate_row(row: dict[str, str | None], seen_record_ids: set[str]) -> list[str]:
    issues: list[str] = []
    record_id = row["record_id"]
    if not record_id or not record_id.strip():
        issues.append("blank_record_id")
    elif not RECORD_ID_PATTERN.fullmatch(record_id):
        issues.append("invalid_record_id")
    elif record_id in seen_record_ids:
        issues.append("duplicate_record_id")
    else:
        seen_record_ids.add(record_id)

    try:
        amount = Decimal(row["amount"] or "")
        if amount <= 0:
            issues.append("non_positive_amount")
    except InvalidOperation:
        issues.append("invalid_amount")

    event_date = row["event_date"] or ""
    try:
        is_valid_event_date = bool(EVENT_DATE_PATTERN.fullmatch(event_date))
        if is_valid_event_date:
            date.fromisoformat(event_date)
    except ValueError:
        is_valid_event_date = False
    if not is_valid_event_date:
        issues.append("invalid_event_date")
    return issues


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Validate a CSV against the learning contract.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    print(json.dumps(validate_csv(args.input), ensure_ascii=False))
