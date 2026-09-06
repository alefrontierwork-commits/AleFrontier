# Product priority fixes

## Goal and scope

Repair four confirmed defects: cleaning row loss and prototype-like IDs;
budget menu insertion; hardcoded report months in products 02/03; missing
ecommerce OrderID bypassing QA and contaminating KPIs. Update generated
workbooks, buyer instructions, and existing buyer ZIPs. No external upload.
Inventory watchlist expansion and AI starter pack review are out of scope.

## Acceptance criteria

- Partial cleaning rows retained and row counts reconcile.
- Budget entry preserves partial rows, uses prepared empty rows, blocks overflow.
- Twelve-month reports follow new years and accept an explicit end month.
- Missing/invalid/duplicate orders are flagged and excluded from sales KPIs.
- Saved workbook regression tests, harness_check.ps1, verify.ps1 pass.

## Risk and authority

MEDIUM: customer-facing calculations; synthetic inputs only. No credentials,
customer data, external changes, or unrelated product behavior changes.

## Verification

`products/run_priority_qa.ps1 -NodePath <bundled-node> -NodeModulesPath <bundled-node_modules>`
executes saved-file recalculation and mocked Apps Script regressions without
changing delivered inputs. Also run existing product and repository gates.
Results and render-runtime limitations will be recorded below.

## Results — 2026-09-06

- Four fixes implemented in source and delivered files; ROOT_CAUSE_ALIGNMENT: PASS.
- Priority regression command above: 8 passed, including missing/whitespace IDs,
  invalid fields, duplicate IDs, final input rows, cancellation, full capacity,
  2027/2028 rollover, month-end timestamps, period override, and sample totals.
- `node --test products/01-data-cleaning-toolkit/test_cleaning_script.mjs products/02-budget-tracker/test_budget_tracker_script.mjs`: 39 passed.
- `phi-worker/.venv/Scripts/python.exe products/01-data-cleaning-toolkit/test_formula_parity.py`: 132 cases passed.
- Product 01 and 03 `verify_product.py`: passed.
- `scripts/harness_check.ps1`: passed, 10 required artifacts.
- `scripts/verify.ps1`: 177 passed, 1 skipped (opt-in installed Qwen smoke test,
  unrelated to these products). This is not an all-tests-passed claim.
- Both existing delivery ZIP builders passed. Independent bundled-Python
  integrity check confirmed ZIP bytes match current source, unchanged inputs,
  validations and number formats, preserved sheet/chart counts, 12 monthly
  formula rows, and all 10 PNGs decode successfully.
- Updated monthly reports, dashboards, and instruction previews visually reviewed.
- Builder/render processes produced their XLSX and all PNG files but the command
  runner reported exit 1. An isolated render printed `render passed` and Node
  exit/beforeExit reported 0 while the runner still reported 1. Cause remains
  unconfirmed; this render-command failure is NOT recorded as a successful build.
- Native Excel and live Google Sheets/Apps Script end-to-end execution not run.
  Script tests use mocks; workbook tests use the bundled calculation engine.
- Overall verification/release status: HOLD pending render-exit review and any
  required native-app acceptance; no upload, commit, or push performed.
