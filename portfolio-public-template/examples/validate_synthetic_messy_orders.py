"""Validate the public synthetic CSV fixture's documented quality profile."""
from __future__ import annotations

import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

from generate_synthetic_messy_orders import HEADERS, ROWS


CSV_PATH = Path(__file__).with_name("synthetic_messy_orders.csv")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    with CSV_PATH.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
        require(tuple(rows[0]) == HEADERS, "CSV headers differ from the documented schema")

    require(len(rows) == len(ROWS) == 16, "expected exactly 16 synthetic rows")
    require(all(row["OrderID"].startswith("SYN-") for row in rows), "all IDs must be synthetic")
    require(all(row["Email"].endswith("@example.test") or not row["Email"] for row in rows), "emails must use the reserved example.test domain")
    require(all(row["Status"] in {"Completed", "Returned", "Cancelled"} for row in rows), "unexpected order status")
    try:
        prices = [Decimal(row["UnitPrice"]) for row in rows]
        quantities = [int(row["Quantity"]) for row in rows]
    except (InvalidOperation, ValueError) as error:
        raise AssertionError("price or quantity is not numeric") from error
    require(all(price > 0 for price in prices), "UnitPrice must be positive")

    id_counts = Counter(row["OrderID"] for row in rows)
    duplicate_rows = sum(count - 1 for count in id_counts.values() if count > 1)
    missing_email_rows = sum(not row["Email"] for row in rows)
    suspicious_negative_rows = sum(
        quantity < 0 and row["Status"] not in {"Returned", "Cancelled"}
        for quantity, row in zip(quantities, rows)
    )
    ambiguous_slash_dates = sum(row["OrderDate"] in {"09/01/2026", "11/01/2026"} for row in rows)

    require(duplicate_rows == 1, "expected one duplicate OrderID row")
    require(missing_email_rows == 2, "expected two missing-email rows")
    require(suspicious_negative_rows == 1, "expected one negative-quantity review row")
    require(ambiguous_slash_dates == 2, "expected two ambiguous slash-date examples")
    print(
        "Synthetic CSV validation passed: 16 rows, 10 columns, 1 duplicate row, "
        "2 missing-email rows, 1 suspicious negative quantity, 2 ambiguous slash dates."
    )


if __name__ == "__main__":
    main()
