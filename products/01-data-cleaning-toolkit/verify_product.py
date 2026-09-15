"""Verify the locally deliverable Data Cleaning Toolkit v1 artifact contract."""
import csv
from zipfile import ZipFile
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
    "synthetic_sample_orders.csv",
    "SYNTHETIC_SAMPLE_RECORD.md",
    "USAGE_GUIDE_DRAFT.md",
)
BUYER_FILES = (
    "data_cleaning_toolkit.xlsx",
    "cleaning_script.gs",
    "QUICK_START.md",
)
DELIVERY_ZIP = ROOT / "dist" / "data-cleaning-toolkit-v1.zip"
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
    require(not any("[PHONE]" in path.name for path in ROOT.iterdir()),
            "product folder contains an unresolved [PHONE] filename placeholder")
    for name in REQUIRED_FILES:
        require((ROOT / name).is_file(), f"missing product artifact: {name}")
    require(DELIVERY_ZIP.is_file(), "missing buyer delivery ZIP")
    with ZipFile(DELIVERY_ZIP) as archive:
        require(tuple(archive.namelist()) == BUYER_FILES,
                "delivery ZIP contents do not match the buyer-file contract")
        for name in BUYER_FILES:
            require(archive.read(name) == (ROOT / name).read_bytes(),
                    f"delivery ZIP contains a stale copy of {name}")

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
    with (ROOT / "synthetic_sample_orders.csv").open(encoding="utf-8", newline="") as handle:
        csv_rows = list(csv.reader(handle))
    require(tuple(csv_rows[0]) == EXPECTED_HEADERS[:-1], "synthetic CSV headers do not match Input")
    require(len(csv_rows) == 34, "synthetic CSV must contain 33 data rows")
    require(
        tuple(map(tuple, csv_rows[1:])) == tuple(
            tuple(str(input_sheet.cell(row=row, column=column).value or "") for column in range(1, 11))
            for row in range(2, 35)
        ),
        "synthetic CSV must match workbook sample rows",
    )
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

    synthetic_record = (ROOT / "SYNTHETIC_SAMPLE_RECORD.md").read_text(encoding="utf-8")
    require("Status: **COMPLETE" in synthetic_record, "synthetic sample record must state completion")
    require("not\nincluded in `dist/data-cleaning-toolkit-v1.zip`" in synthetic_record,
            "synthetic sample record must preserve the buyer-ZIP boundary")

    usage_guide = (ROOT / "USAGE_GUIDE_DRAFT.md").read_text(encoding="utf-8")
    for heading in ("## Excel QA workflow", "## Optional Google Sheets cleaning workflow",
                    "## How dates are handled", "## Limits and escalation"):
        require(heading in usage_guide, f"usage guide is missing {heading}")
    require(all(convention in usage_guide for convention in ("`REVIEW`", "`MM/DD`", "`DD/MM`")),
            "usage guide must describe each date convention")
    require("intentionally not part of the v1 buyer ZIP" in usage_guide,
            "usage guide must preserve the existing buyer-ZIP boundary")

    listing = (ROOT / "LISTING.md").read_text(encoding="utf-8")
    require("WHAT YOU GET" in listing, "listing is missing delivered-file copy")
    require("33행의 합성 샘플 데이터" in listing, "listing must state the 33-row synthetic sample count")
    print("Product verification passed: 13 source artifacts and a current three-file buyer ZIP, 5 workbook tabs, matching 33-row synthetic CSV and workbook samples, 27,000 formulas for 1,000-row QA coverage, Settings date convention, Date Note output, and usage-guide contract.")


if __name__ == "__main__":
    main()
