# TASK-2026-PROJECT-B-2: Data Cleaning Toolkit release review

## Goal

Re-verify every existing internal release asset for the Excel/CSV Data Cleaning
Toolkit. Record current evidence, retain the buyer-only delivery boundary, and
identify the next permitted action without publishing or handling customer data.

## Scope

- In scope: workbook, Apps Script, synthetic fixture, edge-case tests, buyer
  guidance, preview images, delivery ZIP, and DC-01 through DC-04 catalog review.
- Out of scope: marketplace publication, account access, KYC, payment,
  customer-data intake, and custom data services.

## Acceptance criteria

- [x] Workbook and buyer-only ZIP rebuild successfully.
- [x] Product verifier confirms the five-tab workbook, 33-row synthetic fixture,
  1,000-row QA coverage, and buyer guide contract.
- [x] Apps Script tests cover 30 cases and formula parity covers 132 cases.
- [x] The two listing-preview images are readable and consistent with the product
  scope.
- [x] DC-01 through DC-04 remain distinct fixed-scope offers; no offer is
  authorized for external publication.
- [x] Harness and full repository verification complete successfully.

## Completion record

Status: **COMPLETE — 2026-09-14**

- Rebuilt: `data_cleaning_toolkit.xlsx` and
  `dist/data-cleaning-toolkit-v1.zip`.
- Product verification: passed — 13 artifacts, five workbook tabs, matching
  33-row synthetic CSV/workbook samples, 27,000 QA formulas, Settings date
  convention, Date Note output, and usage-guide contract.
- Apps Script: `node --test --test-isolation=none
  products/01-data-cleaning-toolkit/test_cleaning_script.mjs` — 30 passed.
- Formula parity: `phi-worker/.venv/Scripts/python.exe
  products/01-data-cleaning-toolkit/test_formula_parity.py` — 132 cases passed.
- Standard checks: `scripts/harness_check.ps1` passed (10 required artifacts
  and policy links); `scripts/verify.ps1` completed successfully against 41 test
  files.
- Listing assets reviewed: `preview_input.png` demonstrates row-level QA flags;
  `preview_read_me.png` shows the documented workbook workflow and boundaries.
- Offer review: `docs/offer-catalog.md` preserves separate download, diagnostic,
  setup, and fixed-scope sprint offers (DC-01–DC-04). Prices remain non-binding
  hypotheses and all channel activity remains on hold pending human approval.
- No marketplace, upload, KYC, payment, or customer-data action was taken.

## Next start point

Obtain explicit human approval and current seller-account evidence before
creating or publishing any channel-specific listing. Until then, the verified
buyer ZIP remains the release candidate.
