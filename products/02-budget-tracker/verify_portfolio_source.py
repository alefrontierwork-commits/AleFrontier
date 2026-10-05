"""Check that the limited portfolio example matches the saved product workbook."""

import csv
from datetime import datetime
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parent
EXAMPLE = ROOT.parents[1] / "portfolio" / "budget-expense-evidence" / "examples"
WORKBOOK = ROOT / "budget_expense_tracker.xlsx"


def csv_rows(name):
    with (EXAMPLE / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def main():
    values = load_workbook(WORKBOOK, read_only=True, data_only=True)
    formulas = load_workbook(WORKBOOK, read_only=True, data_only=False)
    assert values.sheetnames == ["Dashboard", "Transactions", "Categories", "Monthly Summary", "Instructions"]

    transactions = [
        row for row in values["Transactions"].iter_rows(min_row=7, max_row=1005, min_col=1, max_col=9, values_only=True)
        if row[0] is not None
    ]
    assert len(transactions) == 99
    assert all(row[7] == "Synthetic sample" for row in transactions)
    august = [row for row in transactions if isinstance(row[0], datetime) and row[0].strftime("%Y-%m") == "2026-08"]
    published = csv_rows("august_2026_transactions.csv")
    assert len(august) == len(published) == 13
    for source, example in zip(august, published):
        assert (source[0].date().isoformat(), source[1], source[2], source[3], source[5]) == (
            example["date"], example["description"], example["type"], example["category"], int(example["amount"])
        )

    categories = list(values["Categories"].iter_rows(min_row=7, max_row=18, min_col=1, max_col=3, values_only=True))
    published_categories = csv_rows("categories.csv")
    assert len(categories) == len(published_categories) == 12
    for source, example in zip(categories, published_categories):
        assert source == (example["category"], int(example["monthly_budget"]), example["type"])

    dashboard = values["Dashboard"]
    assert dashboard["G5"].value == "INCOME LEFT"
    assert [dashboard[cell].value for cell in ("A6", "C6", "E6")] == [5475, 3223, 2252]
    assert abs(dashboard["G6"].value - 2252 / 5475) < 1e-12
    assert dashboard["B3"].value.strftime("%Y-%m-%d") == "2026-08-31"
    assert [formulas["Dashboard"][cell].value for cell in ("E6", "G6", "D12", "E12")] == [
        "=A6-C6", '=IF(A6=0,"No income",E6/A6)', "=B12-C12", '=IF(B12=0,IF(C12=0,0,"No budget"),C12/B12)'
    ]
    assert [values["Monthly Summary"][cell].value for cell in ("B18", "C18", "D18", "E18", "F18")] == [
        5475, 3223, 2252, 4345, 1122
    ]
    errors = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
    for sheet in values:
        for row in sheet.iter_rows():
            for cell in row:
                assert cell.value not in errors, f"formula error at {sheet.title}!{cell.coordinate}"
    print("PASS: workbook structure, 99 synthetic rows, 13 published August rows, 12 categories, KPI formulas and cached values, monthly reconciliation, formula error scan")


if __name__ == "__main__":
    main()
