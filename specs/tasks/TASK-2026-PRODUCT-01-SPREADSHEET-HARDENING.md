# Product 01 spreadsheet hardening

## Goal

Make the Data Cleaning Toolkit v1 reliable for a small-to-medium table without
silently guessing ambiguous numeric dates.

## Acceptance criteria

- Excel QA formulas cover 1,000 data rows and blank rows display no QA result.
- A buyer selects `REVIEW`, `MM/DD`, or `DD/MM` once in a Settings tab.
- Excel QA and the Google Apps Script apply the same date convention.
- An automated parity check exercises the workbook formulas against the shipped
  Apps Script for sample data and date edge cases.
- Buyer instructions warn that hidden helper columns L:AK must not be edited or
  deleted.
- The workbook, product verification, Node tests, harness check, and repository
  verification all pass.
- No external listing, payment, or customer-data action is performed.

## Verification record

Status: **Complete** (2026-08-29)

### Decisions

- Excel QA capacity is 1,000 data rows (Input rows 2:1001). Blank rows display
  no QA result. This supersedes the initial 5,000-row decision after structural
  review identified 135,000 formulas and quadratic duplicate-counting work.
  Google Apps Script output continues to expand beyond that limit.
- `Settings!B3` is the single date-convention input. `REVIEW` is the safe
  default; `MM/DD` and `DD/MM` resolve the whole table consistently.
- `DD.MM.YYYY` always means day.month.year. There is no per-row date inference.
- Helper columns L:AK remain hidden. Read Me and Quick Start explicitly warn
  buyers not to edit or delete them.
- Pricing remains deferred until the final review before the planned November
  10 sale. No external listing, sale, payment, or customer-data action occurred.

### Files

- `products/01-data-cleaning-toolkit/data_cleaning_toolkit.xlsx`
- `products/01-data-cleaning-toolkit/cleaning_script.gs`
- `products/01-data-cleaning-toolkit/QUICK_START.md`
- `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`
- `products/01-data-cleaning-toolkit/test_formula_parity.py`
- `products/01-data-cleaning-toolkit/dist/data-cleaning-toolkit-v1.zip`

### Executed verification

- `node --test --test-isolation=none products/01-data-cleaning-toolkit/test_cleaning_script.mjs`
  — 30 passed, 0 failed.
- `python products/01-data-cleaning-toolkit/test_formula_parity.py`
  — 132 workbook/App Script cases passed.
- `python products/01-data-cleaning-toolkit/verify_product.py`
  — 11 artifacts, 5 tabs, 33 synthetic rows, exactly 27,000 formulas for
  1,000-row QA coverage, and no formulas beyond row 1001 passed.
- `scripts/harness_check.ps1` — 10 required Harness artifacts passed.
- `ALEFRONTIER_RUN_PC_QWEN_SMOKE=1; scripts/verify.ps1`
  — 162 passed, 0 skipped.
- Buyer ZIP contained exactly `data_cleaning_toolkit.xlsx`,
  `cleaning_script.gs`, and `QUICK_START.md`; the extracted workbook reopened
  with all five tabs, `Input!K1001`, and `Settings!B3=REVIEW` verified.
- All five workbook tabs were rendered and visually inspected without clipping
  or layout defects.

### 1,000-row performance revision

The initial 5,000-row build contained 135,000 formulas and was about 2.06 MB.
The revised workbook contains 27,000 formulas, limits duplicate `COUNTIF` scans
to `$A$2:$A$1001`, and is about 686 KB. This is a structural reduction rather
than a claim about unmeasured Google Sheets response time.

### Next input

Decide the column-mapping scope for Product 01. After the product itself is
final, use the November 10 pre-sale review to set channel-specific prices.
