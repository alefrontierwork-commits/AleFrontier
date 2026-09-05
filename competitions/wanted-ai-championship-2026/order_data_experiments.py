"""Synthetic-only order-data experiments for SchemaLens AI.

This module deliberately models only aggregate diagnostics. It never calls an
AI provider and never writes or transmits source order rows.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import time
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

from contracts import validate_agent_input


VALID_STATUSES = {"Completed", "Cancelled", "Returned"}
SCENARIOS = (
    "clean",
    "duplicate_order_id",
    "cancelled_orders",
    "mixed_dates",
    "negative_quantity",
    "nonpositive_price",
    "missing_order_id",
    "combined_risks",
)
EXPECTED_DECISIONS = {
    "clean": "READY",
    "duplicate_order_id": "BLOCK",
    "cancelled_orders": "REVIEW",
    "mixed_dates": "REVIEW",
    "negative_quantity": "REVIEW",
    "nonpositive_price": "REVIEW",
    "missing_order_id": "BLOCK",
    "combined_risks": "BLOCK",
}


@dataclass(frozen=True)
class Diagnostic:
    schema_version: int
    row_count: int
    missing_required: int
    duplicate_order_ids: int
    cancelled_orders: int
    mixed_date_formats: int
    nonpositive_quantities: int
    nonpositive_prices: int
    decision: str
    risk_flags: tuple[str, ...]


def _base_order(index: int, rng: random.Random) -> dict[str, object]:
    return {
        "OrderID": f"ord_{index:08d}",
        "OrderDate": f"2026-{(index % 12) + 1:02d}-{(index % 28) + 1:02d}",
        "Status": "Completed",
        "Quantity": rng.randint(1, 5),
        "UnitPrice": rng.randint(1000, 50000),
    }


def generate_orders(scenario: str, rows: int, seed: int) -> list[dict[str, object]]:
    """Return owned synthetic order records with a controlled defect pattern."""
    if scenario not in SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    if not 10 <= rows <= 1_000_000:
        raise ValueError("rows must be between 10 and 1,000,000")
    rng = random.Random(seed)
    records = [_base_order(index, rng) for index in range(rows)]
    affected = range(0, rows, 10)
    if scenario == "duplicate_order_id":
        for index in affected:
            records[index]["OrderID"] = records[max(0, index - 1)]["OrderID"]
    elif scenario == "cancelled_orders":
        for index in affected:
            records[index]["Status"] = "Cancelled"
    elif scenario == "mixed_dates":
        for index in affected:
            records[index]["OrderDate"] = f"{(index % 12) + 1:02d}/{(index % 28) + 1:02d}/2026"
    elif scenario == "negative_quantity":
        for index in affected:
            records[index]["Quantity"] = -rng.randint(1, 3)
    elif scenario == "nonpositive_price":
        for index in affected:
            records[index]["UnitPrice"] = 0
    elif scenario == "missing_order_id":
        for index in affected:
            records[index]["OrderID"] = ""
    elif scenario == "combined_risks":
        for index in affected:
            records[index]["OrderID"] = records[max(0, index - 1)]["OrderID"]
            records[index]["Status"] = "Cancelled"
            records[index]["OrderDate"] = f"{(index % 12) + 1:02d}/{(index % 28) + 1:02d}/2026"
            records[index]["Quantity"] = -1
            records[index]["UnitPrice"] = 0
    return records


def _date_kind(value: object) -> str:
    if not isinstance(value, str):
        return "INVALID"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return "ISO"
    if re.fullmatch(r"\d{2}/\d{2}/\d{4}", value):
        return "SLASH"
    return "INVALID"


def profile_orders(records: Iterable[dict[str, object]]) -> Diagnostic:
    """Calculate deterministic, aggregate-only import risks."""
    rows = list(records)
    if not rows:
        raise ValueError("at least one order record is required")
    missing = 0
    order_ids: list[str] = []
    dates: set[str] = set()
    cancelled = quantities = prices = 0
    for record in rows:
        if any(record.get(field) in (None, "") for field in ("OrderID", "OrderDate", "Status", "Quantity", "UnitPrice")):
            missing += 1
        order_id = record.get("OrderID")
        if isinstance(order_id, str) and order_id:
            order_ids.append(order_id)
        dates.add(_date_kind(record.get("OrderDate")))
        cancelled += record.get("Status") == "Cancelled"
        quantities += not isinstance(record.get("Quantity"), (int, float)) or record["Quantity"] <= 0
        prices += not isinstance(record.get("UnitPrice"), (int, float)) or record["UnitPrice"] <= 0
    duplicates = sum(count - 1 for count in Counter(order_ids).values() if count > 1)
    mixed_dates = int(len(dates) > 1 or "INVALID" in dates)
    flags = []
    if missing:
        flags.append("MISSING_REQUIRED_FIELD")
    if duplicates:
        flags.append("DUPLICATE_ORDER_ID")
    if cancelled:
        flags.append("CANCELLATION_POLICY_REQUIRED")
    if mixed_dates:
        flags.append("DATE_POLICY_REQUIRED")
    if quantities:
        flags.append("QUANTITY_POLICY_REQUIRED")
    if prices:
        flags.append("PRICE_POLICY_REQUIRED")
    decision = "BLOCK" if missing or duplicates else "REVIEW" if flags else "READY"
    return Diagnostic(1, len(rows), missing, duplicates, cancelled, mixed_dates, quantities, prices, decision, tuple(flags))


def build_agent_input(diagnostic: Diagnostic, purpose: str) -> dict[str, object]:
    """Expose only schema and aggregates to the future AI adapter."""
    if purpose not in {"sales_dashboard", "inventory", "settlement_review"}:
        raise ValueError("purpose must be sales_dashboard, inventory, or settlement_review")
    diagnostic_payload = asdict(diagnostic)
    diagnostic_payload["risk_flags"] = list(diagnostic.risk_flags)
    payload = {
        "schema_version": diagnostic.schema_version,
        "purpose": purpose,
        "columns": ["OrderID", "OrderDate", "Status", "Quantity", "UnitPrice"],
        "diagnostic": diagnostic_payload,
        "instruction": "Ask only policy questions required by risk_flags; do not invent corrections.",
    }
    return validate_agent_input(payload)


def evaluate_matrix(rows_per_case: int = 10_000, variants: int = 25) -> dict[str, object]:
    """Run a reproducible synthetic matrix without retaining source rows."""
    if not 1 <= variants <= 250:
        raise ValueError("variants must be between 1 and 250")
    started = time.perf_counter()
    results = []
    for scenario in SCENARIOS:
        for variant in range(variants):
            diagnostic = profile_orders(generate_orders(scenario, rows_per_case, seed=10_000 * SCENARIOS.index(scenario) + variant))
            results.append({"scenario": scenario, "variant": variant, "decision": diagnostic.decision, "risk_flags": diagnostic.risk_flags})
    expected = all(result["decision"] == EXPECTED_DECISIONS[result["scenario"]] for result in results)
    return {
        "schema_version": 1,
        "cases": len(results),
        "rows_profiled": len(results) * rows_per_case,
        "expected_decisions_matched": expected,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "results": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=10_000)
    parser.add_argument("--variants", type=int, default=25)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = evaluate_matrix(args.rows, args.variants)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "results"}, sort_keys=True))


if __name__ == "__main__":
    main()
