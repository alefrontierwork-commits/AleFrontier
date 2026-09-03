# TASK-2026-PRODUCT-01-WORKBOOK-WALKTHROUGH: Workbook input, cleanup, and result sheets

## Goal

Record a reproducible walkthrough of the Data Cleaning Toolkit v1 using only
the existing 33-row synthetic input fixture. Confirm that the buyer workbook
contains the input, cleanup-result, and change-log sheet contract without
opening any customer data or publishing anything externally.

## Scope

- In scope: workbook structure, synthetic input consistency, formula coverage,
  result-sheet headers, product-level tests, and an evidence record.
- Out of scope: customer data, Google Sheets account access, Apps Script
  installation, marketplace publication, payment, and delivery changes.

## Inputs

- `products/01-data-cleaning-toolkit/data_cleaning_toolkit.xlsx`
- `products/01-data-cleaning-toolkit/synthetic_sample_orders.csv`
- `products/01-data-cleaning-toolkit/cleaning_script.gs`

## Decision boundary

- Use the shipped 33-row synthetic fixture as the walkthrough input. It has
  the documented duplicate, missing-contact, negative-quantity, and ambiguous
  date cases; no customer record is introduced.
- Keep `Settings!B3` at `REVIEW`. Ambiguous slash/dash dates must be routed to
  review rather than silently normalized.
- The optional Google Sheets cleaning action is not run because it requires a
  user-owned Google account. Existing unit tests are the executable evidence
  for output-sheet expansion and change-log generation.

## Completion record

Status: **COMPLETE — 2026-09-03**

### Expected result

- Input: 33 synthetic rows in `Input`, matching the CSV fixture.
- Cleanup output: `Cleaned` has the ten input columns plus `Date Note`.
- Result log: `Change Log` is present for the optional Apps Script output.
- Settings: safe `REVIEW` date convention remains selected.

### Verification to run

- `python products/01-data-cleaning-toolkit/verify_product.py`
- `node --test --test-isolation=none products/01-data-cleaning-toolkit/test_cleaning_script.mjs`
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`

### Executed verification

- `python products/01-data-cleaning-toolkit/verify_product.py` — passed:
  12 required artifacts, five workbook tabs, an exact matching 33-row
  synthetic CSV/workbook input, 27,000 formula cells covering 1,000 input
  rows, `Settings!B3=REVIEW`, and the `Cleaned` `Date Note` column.
- `node --test --test-isolation=none
  products/01-data-cleaning-toolkit/test_cleaning_script.mjs` — 30 passed,
  0 failed. This includes end-to-end cleanup/change-log tallies, output-sheet
  expansion, and whole-table date-convention handling.
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` —
  passed: 10 required Harness artifacts and policy links verified.
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` — passed:
  170 passed, 1 skipped in 16.10 seconds. The initial sandboxed run emitted
  pytest errors before a final summary; the same standard command was rerun
  with the required local test-directory permission and completed normally.

### Result and status

- **Complete:** the workbook's `Input`, `Cleaned`, and `Change Log` sheet
  contract is present and executable against the approved synthetic fixture.
- **Held:** running the optional Apps Script in a user-owned Google Sheet is
  intentionally deferred; it would require account access and is unnecessary
  for the local deliverable evidence above.
- **Blocked:** none. No external listing, sale, payment, upload, or
  customer-data action occurred.

### Revalidation (2026-09-03)

- Reopened `dist/data-cleaning-toolkit-v1.zip` and confirmed it contains only
  the workbook, optional Apps Script, and Quick Start. The extracted workbook
  opened with all five required tabs, `Settings!B3=REVIEW`, a formula in
  `Input!K1001`, and `Cleaned!K1=Date Note`.
- Re-ran the product verifier (passed), Apps Script test suite (30 passed),
  Harness check (passed), and full repository suite (170 passed, 1 skipped in
  11.28 seconds). The first sandboxed repository-suite run was recorded as
  `VERIFY_FAILED` because pytest could not clean its isolated temporary
  directory (`WinError 5`); the required local-permission re-run completed
  successfully.

### Next input

The next user-owned input is the November 10 pre-sale review: choose
channel-specific prices. No external listing or sales action is authorized by
this record.
