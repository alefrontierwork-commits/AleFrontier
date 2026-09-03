# TASK-2026-PRODUCT-01-USAGE-GUIDE-DRAFT: Toolkit usage guide draft

## Goal

Create a detailed, buyer-readable usage guide draft for Data Cleaning Toolkit
v1. Record its delivery boundary, local verification evidence, task status,
and next decision without using customer data or performing an external action.

## Scope

- In scope: a Markdown usage guide covering preparation, Input contract,
  Excel QA, optional Google Sheets automation, date handling, review steps,
  limitations, and safe support information.
- Out of scope: changes to workbook logic, Apps Script behavior, buyer ZIP
  membership, marketplace publication, sales, payment, account access, and
  customer-data handling.

## Inputs and evidence

- `products/01-data-cleaning-toolkit/QUICK_START.md`
- `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`
- `products/01-data-cleaning-toolkit/cleaning_script.gs`
- `products/01-data-cleaning-toolkit/verify_product.py`
- The existing synthetic 33-row fixture and local regression suites.

## Acceptance criteria

- [x] `USAGE_GUIDE_DRAFT.md` states the exact ten-column input contract and
  does not claim unsupported mapping or automation.
- [x] The guide describes `REVIEW`, `MM/DD`, and `DD/MM` without allowing
  ambiguous dates to be silently chosen in `REVIEW`.
- [x] The guide distinguishes Excel QA from the optional Google Sheets script
  and preserves the v1 buyer-ZIP boundary.
- [x] Product-level, Harness, and repository verification commands pass and
  are recorded below.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: synthetic fixture and existing product documents
  only; no customer data, credentials, or account access.

## Completion record

Status: **COMPLETE — 2026-09-03**

- Files changed: `products/01-data-cleaning-toolkit/USAGE_GUIDE_DRAFT.md`;
  `products/01-data-cleaning-toolkit/verify_product.py`;
  `products/01-data-cleaning-toolkit/FINAL_FOLDER_STRUCTURE.md`; this task
  record.
- Decision: retain the detailed guide as an internal draft. The existing
  three-file buyer ZIP is not modified, so package scope does not expand
  without a separate release decision and human approval.
- Verification command and result:
  - `python products/01-data-cleaning-toolkit/verify_product.py` — passed:
    13 artifacts, five workbook tabs, matching 33-row synthetic input, 27,000
    formulas, and the usage-guide contract.
  - `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` —
    passed: 10 required artifacts and policy links.
  - `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` — passed:
    170 passed, 1 skipped in 11.18 seconds. The first sandboxed run failed
    only during pytest temporary-directory cleanup (`WinError 5`); the exact
    standard command was rerun with local test-directory permission and
    completed normally.
- Evidence produced: a readable detailed usage workflow anchored to the
  shipped v1 product contract, a product-level structural verifier, and
  Obsidian `MODIFIED`, `VERIFY_FAILED`, and `VERIFIED` events.
- Remaining risks: the draft needs marketplace-specific packaging and support
  review before it is included in a buyer download; no external action is
  authorized or required now.
- Next input: human release review deciding whether to keep the short
  `QUICK_START.md` alone or add a reviewed version of this detailed guide to
  the buyer ZIP.
- Confidence: HIGH.
