"""Regression gate for the spreadsheet products' fail-visible input boundaries."""

from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]


def _formula(workbook, sheet, cell):
    value = workbook[sheet][cell].value
    assert isinstance(value, str) and value.startswith("="), f"missing formula at {sheet}!{cell}"
    return value


def test_data_cleaning_capacity_and_safe_date_review_boundary() -> None:
    workbook = load_workbook(ROOT / "products" / "01-data-cleaning-toolkit" / "data_cleaning_toolkit.xlsx", data_only=False)
    input_sheet = workbook["Input"]
    assert _formula(workbook, "Input", "K1001").startswith("=IF(")
    assert "COUNTA(" in _formula(workbook, "Input", "K1001")
    assert input_sheet["K1002"].value is None
    assert workbook["Settings"]["B3"].value == "REVIEW"


def test_budget_tracker_rejects_pasted_invalid_transactions_at_capacity() -> None:
    workbook = load_workbook(ROOT / "products" / "02-budget-tracker" / "budget_expense_tracker.xlsx", data_only=False)
    transactions = workbook["Transactions"]
    assert transactions["I6"].value == "Entry QA"
    formula = _formula(workbook, "Transactions", "I1005")
    assert "REVIEW: invalid transaction" in formula
    assert "NOT(ISNUMBER(A1005))" in formula
    assert "F1005<=0" in formula
    assert transactions["I1006"].value is None
    assert len(transactions.data_validations.dataValidation) >= 3


def test_ecommerce_dashboard_rejects_suspicious_orders_at_capacity() -> None:
    workbook = load_workbook(ROOT / "products" / "03-ecommerce-dashboard" / "ecommerce_order_inventory_dashboard.xlsx", data_only=False)
    orders = workbook["Orders"]
    formula = _formula(workbook, "Orders", "K506")
    for message in ("REVIEW: identical order lines", "REVIEW: missing SKU", "REVIEW: missing Channel", "REVIEW: invalid status", "REVIEW: invalid OrderDate", "REVIEW: invalid quantity", "REVIEW: invalid UnitPrice"):
        assert message in formula
    assert orders["K507"].value is None
    assert len(orders.data_validations.dataValidation) >= 1


def test_extreme_qa_matrix_covers_all_implemented_products() -> None:
    matrix = (ROOT / "products" / "EXTREME_QA.md").read_text(encoding="utf-8")
    for product in ("Data Cleaning Toolkit", "Budget Tracker", "Ecommerce Dashboard"):
        assert product in matrix
    for failure_class in ("Blank row", "malformed date", "Duplicate identity", "Capacity edge"):
        assert failure_class in matrix
