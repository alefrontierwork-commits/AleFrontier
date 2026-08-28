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
    "test_formula_parity.py",
    "date_parity_runner.mjs",
    "preview_input.png",
    "preview_read_me.png",
)
EXPECTED_SHEETS = ("Read Me", "Input", "Cleaned", "Change Log", "Settings")
QA_MAX_DATA_ROWS = 1000
QA_LAST_ROW = QA_MAX_DATA_ROWS + 1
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
    sample_rows = sum(
        1 for row in range(2, QA_LAST_ROW + 1)
        if input_sheet.cell(row=row, column=1).value not in (None, "")
    )
    require(sample_rows == 33, "expected 33 synthetic sample rows")
    formula_count = sum(
        1 for row in input_sheet.iter_rows() for cell in row if cell.data_type == "f"
    )
    expected_formula_count = QA_MAX_DATA_ROWS * (1 + len(ROLES))
    require(formula_count == expected_formula_count, "expected exactly 27,000 Input formulas")
    require(
        not any(
            cell.data_type == "f"
            for row in input_sheet.iter_rows(min_row=QA_LAST_ROW + 1)
            for cell in row
        ),
        "formula cells must not extend beyond row 1001",
    )
    review_col = get_column_letter(12 + ROLES.index("date_review_required"))
    require(input_sheet[f"{review_col}1"].value == "_date_review_required", "missing strict date-review helper")
    for row in (2, 34, QA_LAST_ROW):
        formula = input_sheet.cell(row=row, column=11).value
        require(isinstance(formula, str) and formula.startswith("="), f"missing QA formula in row {row}")
        require(f"{review_col}{row}=TRUE" in formula, f"QA formula does not flag ambiguous dates in row {row}")
        require("COUNTA(" in formula, f"QA formula does not suppress blank row {row}")
        require(f"$A$2:$A${QA_LAST_ROW}" in formula, f"duplicate range is not bounded to row {QA_LAST_ROW}")
    for role in ROLES:
        helper_col = get_column_letter(12 + ROLES.index(role))
        require(input_sheet[f"{helper_col}{QA_LAST_ROW}"].data_type == "f", f"missing {role} helper at capacity row")
        require(input_sheet.column_dimensions[helper_col].hidden, f"helper column {helper_col} must remain hidden")
    settings = workbook["Settings"]
    require(settings["B3"].value == "REVIEW", "safe date-convention default must be REVIEW")
    require(len(settings.data_validations.dataValidation) == 1, "Settings B3 must have a list validation")
    read_me_text = "\n".join(str(cell.value or "") for cell in workbook["Read Me"]["A"])
    require("hidden helper columns L:AK" in read_me_text, "Read Me must warn about hidden helper columns")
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
    print("Product verification passed: 11 artifacts, 5 workbook tabs, 33 synthetic sample rows, 27,000 formulas for 1,000-row QA coverage, Settings date convention, and Date Note output.")


if __name__ == "__main__":
    main()
