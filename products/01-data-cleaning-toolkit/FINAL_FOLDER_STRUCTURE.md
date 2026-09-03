# Data Cleaning Toolkit v1 — Final folder structure

## Decision

Keep the working product directory flat and generate the buyer archive in the
ignored `dist/` directory. This is the smallest stable structure for v1:
the workbook builder and its verification files stay beside the workbook, while
the buyer receives only the three files in the generated ZIP. No customer data,
credentials, or public-dataset records belong in this directory or archive.

`DELIVERY_PACKAGE.md` remains the authoritative buyer-ZIP membership policy.
This document is the authoritative internal inventory and release-readiness
layout.

## Designed layout

```text
products/01-data-cleaning-toolkit/
├── data_cleaning_toolkit.xlsx              buyer workbook
├── synthetic_sample_orders.csv             internal 33-row synthetic input fixture
├── SYNTHETIC_SAMPLE_RECORD.md              internal data provenance and verification record
├── cleaning_script.gs                      optional buyer Google Apps Script
├── QUICK_START.md                          buyer setup and limits
├── USAGE_GUIDE_DRAFT.md                     internal detailed buyer-guide draft
├── dist/                                   generated locally; ignored by Git
│   └── data-cleaning-toolkit-v1.zip        buyer delivery archive
├── build_workbook.py                       internal workbook generator
├── qa_date_formula.py                      internal QA-formula generator
├── build_delivery_package.py               internal ZIP builder
├── verify_product.py                       internal workbook/package verifier
├── test_cleaning_script.mjs                internal Apps Script regression tests
├── test_formula_parity.py                  internal formula/App Script parity test
├── date_parity_runner.mjs                  internal parity-test runner
├── PRODUCT_SCOPE.md                        internal scope and release boundary
├── DELIVERY_PACKAGE.md                     buyer-ZIP membership policy
├── FINAL_FOLDER_STRUCTURE.md               this internal inventory
├── LISTING.md                              internal marketplace copy draft
├── preview_input.png                       internal listing-preview asset
└── preview_read_me.png                     internal listing-preview asset
```

Python and test-runner caches such as `__pycache__/` are local ignored files;
they are not release assets and are intentionally omitted from the layout.

## File inventory and handling rules

| Group | Files | Handling |
| --- | --- | --- |
| Buyer delivery | `data_cleaning_toolkit.xlsx`, `cleaning_script.gs`, `QUICK_START.md` | Must be the only members of `dist/data-cleaning-toolkit-v1.zip`. The Apps Script is optional for the buyer. |
| Build and verification | `build_workbook.py`, `qa_date_formula.py`, `build_delivery_package.py`, `verify_product.py`, `test_cleaning_script.mjs`, `test_formula_parity.py`, `date_parity_runner.mjs`, `synthetic_sample_orders.csv` | Internal only. Retain in the repository so the released workbook and ZIP can be reproduced and checked. The CSV has the same 33 synthetic Input rows as the workbook and is never part of the buyer ZIP. |
| Product and release control | `PRODUCT_SCOPE.md`, `DELIVERY_PACKAGE.md`, `FINAL_FOLDER_STRUCTURE.md`, `SYNTHETIC_SAMPLE_RECORD.md`, `USAGE_GUIDE_DRAFT.md` | Internal only. Define product limits, ZIP membership, this inventory, the synthetic-data boundary and verification record, and the detailed guide draft. `USAGE_GUIDE_DRAFT.md` requires a separate release decision before it can enter the buyer ZIP. |
| Listing review | `LISTING.md`, `preview_input.png`, `preview_read_me.png` | Internal only. Use only after explicit human approval for external posting. |

## Release sequence

1. Rebuild the workbook with `build_workbook.py` when workbook source changes.
2. Run product tests and `verify_product.py`.
3. Run `build_delivery_package.py`; it permits only the three buyer files.
4. Extract the ZIP to a temporary location and reopen the workbook from the
   extraction.
5. Obtain explicit human approval before uploading the ZIP or listing assets
   to any marketplace.

## Status and next input

Status: **COMPLETE — internal final structure is defined; buyer delivery
boundary is fixed.**

Next input: human review of the generated ZIP and preview assets before any
marketplace-specific listing or price decision. The only deferred structural
decision is future custom column mapping; it is outside v1.
