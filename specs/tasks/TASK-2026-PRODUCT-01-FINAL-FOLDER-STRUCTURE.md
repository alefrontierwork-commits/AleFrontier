# TASK-2026-PRODUCT-01-FINAL-FOLDER-STRUCTURE: Define Toolkit final release layout

## Goal

Record the Data Cleaning Toolkit v1 working-folder layout, the exact buyer
delivery files, and the internal-only release materials so the product can be
rebuilt and checked without exposing development files.

## Scope

- In scope: final folder inventory, buyer ZIP boundary, file handling rules,
  release sequence, and verification record.
- Out of scope: marketplace publication, pricing, payment, customer-data
  collection, custom data work, and physical restructuring of product files.

## Inputs and evidence

- Relevant files: `products/01-data-cleaning-toolkit/`,
  `products/01-data-cleaning-toolkit/DELIVERY_PACKAGE.md`, and
  `specs/tasks/TASK-2026-PRODUCT-01-SPREADSHEET-HARDENING.md`.
- Required evidence: ZIP-builder membership assertion, product verification,
  harness check, and full isolated repository verification.

## Acceptance criteria

- [x] The final working-folder layout and every release-relevant file are
  recorded in `FINAL_FOLDER_STRUCTURE.md`.
- [x] Buyer-delivery files are distinguished from internal source, test,
  documentation, and listing-review assets.
- [x] The generated ZIP contains exactly the documented buyer files and its
  extracted workbook can be reopened.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO. Marketplace upload, payment, or publication
  needs separate explicit human approval.
- Sensitive-data handling: Only the existing synthetic sample workbook is in
  scope; no customer records, credentials, or public-dataset source rows are
  included.

## Forbidden

- Do not add internal files to the buyer ZIP.
- Do not publish or upload any artifact.
- Do not access credentials or customer data.

## Completion record

- Status: COMPLETE
- Files changed: `products/01-data-cleaning-toolkit/FINAL_FOLDER_STRUCTURE.md`
  and this task record.
- Verification command and result:
  - `phi-worker/.venv/Scripts/python.exe products/01-data-cleaning-toolkit/build_delivery_package.py`
    — built `dist/data-cleaning-toolkit-v1.zip`.
  - `phi-worker/.venv/Scripts/python.exe products/01-data-cleaning-toolkit/verify_product.py`
    — passed: 11 artifacts, 5 tabs, 33 synthetic rows, 27,000 formulas, the
    Settings date convention, and Date Note output.
  - ZIP extracted to a temporary directory and its workbook reopened — passed:
    exactly `cleaning_script.gs`, `data_cleaning_toolkit.xlsx`, and
    `QUICK_START.md`; tabs are `Read Me`, `Input`, `Cleaned`, `Change Log`, and
    `Settings`; `Settings!B3` is `REVIEW`; `Input!K1001` contains QA formula.
  - `node --test --test-isolation=none products/01-data-cleaning-toolkit/test_cleaning_script.mjs`
    — 30 passed, 0 failed.
  - `phi-worker/.venv/Scripts/python.exe products/01-data-cleaning-toolkit/test_formula_parity.py`
    — 132 workbook/App Script cases passed.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1`
    — passed: 10 required artifacts and policy links verified.
  - `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1`
    — passed: 166 passed, 1 skipped in 28.81s.
- Evidence produced: final structure document, generated buyer ZIP, extracted
  workbook reopen result, and command outputs above.
- Remaining risks: The buyer must follow the documented input-header contract
  and correct date-review rows; custom column mapping is not part of v1.
- Next action: Human review of the ZIP and preview assets, then a separate
  approved marketplace-listing and pricing task.
- Confidence: HIGH, contingent on the recorded verification results.
