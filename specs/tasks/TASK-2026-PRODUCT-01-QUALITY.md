# TASK-2026-PRODUCT-01-QUALITY: Harden the Data Cleaning Toolkit v1

## Goal

Make the locally deliverable Data Cleaning Toolkit safe for buyer-sized input
tables, strict about ambiguous numeric dates, and reproducibly packageable
without exposing internal source or test files.

## Scope

- In scope: Output-sheet expansion, strict ambiguous-date handling, row-level
  date notes, buyer instructions, delivery ZIP builder, documentation updates,
  and executable verification.
- Out of scope: Customer-data handling, marketplace publication, payment,
  custom data services, SKU matching, and external integrations.

## Inputs and evidence

- Relevant files: `products/01-data-cleaning-toolkit/`.
- Required evidence: Apps Script unit tests, workbook artifact verification,
  buyer-ZIP inspection, Harness check, and the full isolated test suite.

## Acceptance criteria

- [x] The Apps Script expands output sheets before it clears or writes rows.
- [x] Numeric slash/dash dates with two valid readings are preserved and
  marked for row-level correction to `YYYY-MM-DD`; no default interpretation
  is delivered as cleaned output.
- [x] The workbook QA flags ambiguous numeric dates and Read Me explains the
  strict date rule.
- [x] Listing copy states the actual 33 synthetic sample rows.
- [x] Buyer ZIP contains only the workbook, optional Apps Script, and buyer
  Quick Start; internal source and verification files are excluded.
- [x] Changes are committed and pushed only after successful verification.

## Risk and authority

- Risk level: MEDIUM
- External action required: Git remote push requested by the repository owner.
  Marketplace, payment, customer-data, and communication actions remain out of
  scope.
- Sensitive-data handling: Synthetic sample data only. The delivery ZIP
  contains no credentials, customer records, or external-account data.

## Completion record

- Status: COMPLETE — all verification passed; commit `826a8dd` was pushed to
  `origin/codex/alefrontier-baseline-20260816`.
- Files changed: `cleaning_script.gs`, `test_cleaning_script.mjs`,
  `build_workbook.py`, `qa_date_formula.py`, `data_cleaning_toolkit.xlsx`,
  `LISTING.md`, `PRODUCT_SCOPE.md`, `QUICK_START.md`,
  `DELIVERY_PACKAGE.md`, `build_delivery_package.py`, `verify_product.py`,
  and `.gitignore`.
- Verification command and result:
  - `python products/01-data-cleaning-toolkit/build_workbook.py` — rebuilt
    the workbook with strict date-review formulas and a `Date Note` output
    column.
  - `python products/01-data-cleaning-toolkit/build_delivery_package.py` —
    built the buyer-only ZIP.
  - `python products/01-data-cleaning-toolkit/verify_product.py` — passed:
    9 artifacts, 4 workbook tabs, 33 synthetic rows, 33 QA formulas, and
    `Date Note` output.
  - Extracted the ZIP to a temporary directory and reopened its workbook —
    passed: exactly `data_cleaning_toolkit.xlsx`, `cleaning_script.gs`, and
    `QUICK_START.md`; `Cleaned!K1` is `Date Note`.
  - `node --test products/01-data-cleaning-toolkit/test_cleaning_script.mjs`
    — passed: 26 tests, including strict ambiguous-date and output-expansion
    regressions.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1`
    — passed.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` —
    passed: 160 passed, 1 skipped.
- Remaining risks: Buyer input must retain the documented header contract and
  correct any row marked for date review before using cleaned output.
- Next action: open the updated workbook and buyer ZIP from another checkout
  before any external listing, then create the separate free data-checklist
  asset for the blog-to-product path.
