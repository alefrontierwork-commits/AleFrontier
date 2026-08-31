"""Small, fail-closed CSV intake exercise using synthetic data only."""

from __future__ import annotations

import csv
import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ("record_id", "amount", "event_date")


def validate_csv(path: Path) -> dict[str, Any]:
    """Return ACCEPTED only when every row satisfies the declared contract."""
    with path.open("r", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            return {"status": "REVIEW", "accepted_rows": 0, "issues": ["missing_header"]}

        missing_columns = [column for column in REQUIRED_COLUMNS if column not in reader.fieldnames]
        if missing_columns:
            return {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": [f"missing_columns:{','.join(missing_columns)}"],
            }

        issues: list[str] = []
        accepted_rows = 0
        for line_number, row in enumerate(reader, start=2):
            row_issues = _validate_row(row)
            if row_issues:
                issues.extend(f"line_{line_number}:{issue}" for issue in row_issues)
            else:
                accepted_rows += 1

    return {
        "status": "ACCEPTED" if not issues else "REVIEW",
        "accepted_rows": accepted_rows if not issues else 0,
        "issues": issues,
    }


def _validate_row(row: dict[str, str | None]) -> list[str]:
    issues: list[str] = []
    if not row["record_id"] or not row["record_id"].strip():
        issues.append("blank_record_id")

    try:
        amount = Decimal(row["amount"] or "")
        if amount <= 0:
            issues.append("non_positive_amount")
    except InvalidOperation:
        issues.append("invalid_amount")

    try:
        date.fromisoformat(row["event_date"] or "")
    except ValueError:
        issues.append("invalid_event_date")
    return issues


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Validate a CSV against the learning contract.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    print(json.dumps(validate_csv(args.input), ensure_ascii=False))
