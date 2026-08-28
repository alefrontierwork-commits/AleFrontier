# TASK-2026-PRODUCT-01-SCOPE: Confirm the Data Cleaning Toolkit v1 boundary

## Goal

Make the downloadable product's target customer, customer problem, included
files, and excluded work explicit and verifiable before any sales-channel
publication.

## Scope

- In scope: Product v1 boundary, included local artifacts, synthetic-data
  confirmation, executable local artifact verification, and a completion
  record.
- Out of scope: Marketplace or GitHub publication, payment setup, customer
  messaging, access to customer data, and bespoke implementation work.

## Inputs and evidence

- Relevant files: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`,
  `LISTING.md`, `data_cleaning_toolkit.xlsx`, `cleaning_script.gs`, and
  `verify_product.py`.
- Required evidence: artifact verification, Apps Script unit tests, Harness
  check, full isolated test suite, and inspection of the workbook structure.

## Acceptance criteria

- [x] Target customer and customer problem are defined without claiming a
  managed customer-data service.
- [x] Exact provided files and supported input columns are documented.
- [x] Explicit exclusions cover data handling, integrations, custom work,
  ambiguous dates, and Excel automation limits.
- [x] A local executable check validates the files, workbook tabs, sample-row
  count, and QA formulas.
- [x] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM
- External action required: YES for any publication, payment, or customer
  interaction; explicit human approval is required. No external action was
  performed for this task.
- Sensitive-data handling: Synthetic sample data only; no customer records,
  credentials, or external accounts were accessed.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Status: COMPLETE — local product-definition and verification task.
- Files changed: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`,
  `products/01-data-cleaning-toolkit/verify_product.py`, and this task record.
- Verification command and result:
  - `phi-worker\\.venv\\Scripts\\python.exe products\\01-data-cleaning-toolkit\\verify_product.py`
    — passed: 6 artifacts, 4 workbook tabs, 33 synthetic sample rows, and 33
    QA formulas.
  - `node --test products\\01-data-cleaning-toolkit\\test_cleaning_script.mjs`
    — passed: 25 tests.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1`
    — passed: 10 required artifacts and policy links verified.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1`
    — passed: 160 passed, 1 skipped in 4.52s.
- Evidence produced: v1 scope contract, executable artifact check, existing
  workbook and Apps Script validation.
- Remaining risks: Future marketplace presentation must use only synthetic
  previews and must not revive excluded Premium custom features without a new
  scope decision and human approval.
- Confidence: HIGH after successful verification.

## Next task input

Use `PRODUCT_SCOPE.md` and `LISTING.md` as the sole v1 source material for
human review of marketplace-ready screenshots and listing copy. Confirm an
approved sales-channel, price/package policy, and any requested custom-service
boundary before drafting or publishing an external listing.
