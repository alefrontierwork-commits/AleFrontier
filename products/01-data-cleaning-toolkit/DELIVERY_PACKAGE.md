# Delivery package boundary — Data Cleaning Toolkit v1

## Buyer ZIP

Run `build_delivery_package.py` after rebuilding and verifying the workbook.
It creates `dist/data-cleaning-toolkit-v1.zip` with exactly these buyer files:

1. `data_cleaning_toolkit.xlsx`
2. `cleaning_script.gs`
3. `QUICK_START.md`

The ZIP is a local build artifact. Inspect its file list and open the workbook
from an extracted copy before any human-approved external publication.

## Internal-only files — never include in the buyer ZIP

- `build_workbook.py`: workbook source generator.
- `qa_date_formula.py`: hidden QA-formula generator.
- `test_cleaning_script.mjs`: Apps Script regression tests.
- `test_formula_parity.py`: workbook-formula and Apps Script parity tests.
- `date_parity_runner.mjs`: loads the shipped Apps Script for the parity test.
- `verify_product.py`: internal artifact verifier.
- `build_delivery_package.py`: internal ZIP builder.
- `LISTING.md`, `PRODUCT_SCOPE.md`, `DELIVERY_PACKAGE.md`, and preview images:
  internal listing, scope, packaging, and marketing-review materials.

No internal file is required for a buyer to use the workbook and optional Apps
Script. The ZIP builder rejects any unexpected package member.
