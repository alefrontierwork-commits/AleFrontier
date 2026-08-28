"""Verify the locally deliverable Data Cleaning Toolkit v1 artifact contract."""
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

from qa_date_formula import ROLES


ROOT = Path(__file__).parent
REQUIRED_FILES = (
    "data_cleaning_toolkit.xlsx",
    "cleaning_script.gs",
    "LISTING.md",
    "PRODUCT_SCOPE.md",
    "QUICK_START.md",
    "DELIVERY_PACKAGE.md",
    "build_delivery_package.py",
    "preview_input.png",
    "preview_read_me.png",
)
EXPECTED_SHEETS = ("Read Me", "Input", "Cleaned", "Change Log")
EXPECTED_HEADERS = (
    "OrderID", "OrderDate", "CustomerName", "Email", "Phone", "Product",
    "Quantity", "UnitPrice", "Currency", "Status", "QA Flag",
)
EXPECTED_CLEANED_HEADERS = EXPECTED_HEADERS[:-1] + ("Date Note",)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    for name in REQUIRED_FILES:
        require((ROOT / name).is_file(), f"missing product artifact: {name}")

    workbook = load_workbook(ROOT / "data_cleaning_toolkit.xlsx", data_only=False)
    require(tuple(workbook.sheetnames) == EXPECTED_SHEETS, "unexpected workbook tabs")
    input_sheet = workbook["Input"]
    headers = tuple(input_sheet.cell(row=1, column=col).value for col in range(1, 12))
    require(headers == EXPECTED_HEADERS, "Input headers do not match the v1 contract")
    require(input_sheet.max_row == 34, "expected 33 synthetic sample rows plus a header")
    review_col = get_column_letter(12 + ROLES.index("date_review_required"))
    require(input_sheet[f"{review_col}1"].value == "_date_review_required", "missing strict date-review helper")
    for row in range(2, 35):
        formula = input_sheet.cell(row=row, column=11).value
        require(isinstance(formula, str) and formula.startswith("="), f"missing QA formula in row {row}")
        require(f"{review_col}{row}=TRUE" in formula, f"QA formula does not flag ambiguous dates in row {row}")
    cleaned_headers = tuple(workbook["Cleaned"].cell(row=1, column=col).value for col in range(1, 12))
    require(cleaned_headers == EXPECTED_CLEANED_HEADERS, "Cleaned headers do not include the Date Note contract")

    scope = (ROOT / "PRODUCT_SCOPE.md").read_text(encoding="utf-8")
    for heading in ("## Target customer", "## Customer problem and product outcome",
                    "## Delivered files", "## Explicit exclusions"):
        require(heading in scope, f"scope document is missing {heading}")
    require("synthetic test values" in scope, "scope must state synthetic-data boundary")
    require("authoritative package list" in scope, "scope must distinguish buyer and internal files")

    listing = (ROOT / "LISTING.md").read_text(encoding="utf-8")
    require("WHAT YOU GET" in listing, "listing is missing delivered-file copy")
    require("33행의 합성 샘플 데이터" in listing, "listing must state the 33-row synthetic sample count")
    print("Product verification passed: 9 artifacts, 4 workbook tabs, 33 synthetic sample rows, 33 QA formulas, and Date Note output.")


if __name__ == "__main__":
    main()
