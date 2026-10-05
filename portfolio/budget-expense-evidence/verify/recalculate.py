"""Recalculate a limited synthetic monthly example with the Python standard library."""

import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def whole_nonnegative(value, field):
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"{field} must be a number") from exc
    if not amount.is_finite() or amount < 0 or amount != amount.to_integral_value():
        raise ValueError(f"{field} must be a nonnegative whole number")
    return int(amount)


def read_rows(path, expected_fields):
    with path.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != expected_fields:
            raise ValueError(f"{path.name} columns must be {expected_fields}")
        return list(reader)


def recalculate(transactions_path, categories_path, month):
    categories = {}
    for row in read_rows(categories_path, ["category", "type", "monthly_budget"]):
        name = row["category"].strip()
        kind = row["type"].strip()
        if not name or name in categories or kind not in ("Income", "Expense"):
            raise ValueError("category names must be unique and types valid")
        categories[name] = (kind, whole_nonnegative(row["monthly_budget"], "monthly_budget"))

    income = expense = count = 0
    spending = defaultdict(int)
    for row in read_rows(transactions_path, ["date", "description", "type", "category", "amount"]):
        try:
            transaction_date = date.fromisoformat(row["date"])
        except ValueError as exc:
            raise ValueError(f"invalid transaction date: {row['date']}") from exc
        if transaction_date.strftime("%Y-%m") != month:
            continue
        kind = row["type"].strip()
        category = row["category"].strip()
        if category not in categories or categories[category][0] != kind:
            raise ValueError(f"invalid type/category pair: {kind}/{category}")
        amount = whole_nonnegative(row["amount"], "amount")
        if amount == 0:
            raise ValueError("transaction amount must be positive")
        if kind == "Income":
            income += amount
        else:
            expense += amount
            spending[category] += amount
        count += 1

    budget = sum(target for kind, target in categories.values() if kind == "Expense")
    net = income - expense
    return {
        "month": month,
        "transactions": count,
        "income": income,
        "expenses": expense,
        "net_cash_flow": net,
        "income_left_pct": round(100 * net / income, 1) if income else None,
        "expense_budget": budget,
        "budget_variance": budget - expense,
        "category_spending": dict(sorted(spending.items())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", type=Path, default=ROOT / "examples" / "august_2026_transactions.csv")
    parser.add_argument("--categories", type=Path, default=ROOT / "examples" / "categories.csv")
    parser.add_argument("--month", default="2026-08")
    parser.add_argument("--check", action="store_true", help="check the published synthetic example")
    args = parser.parse_args()
    if len(args.month) != 7 or args.month[4] != "-":
        parser.error("month must be YYYY-MM")
    result = recalculate(args.transactions, args.categories, args.month)
    if args.check:
        expected = {
            "month": "2026-08",
            "transactions": 13,
            "income": 5475,
            "expenses": 3223,
            "net_cash_flow": 2252,
            "income_left_pct": 41.1,
            "expense_budget": 4345,
            "budget_variance": 1122,
        }
        if any(result[key] != value for key, value in expected.items()):
            raise SystemExit(f"FAIL: expected {expected}; observed {result}")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
