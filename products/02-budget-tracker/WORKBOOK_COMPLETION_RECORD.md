# Budget Tracker Workbook Completion Record

## Status

**COMPLETE — 2026-09-03**

The reusable Budget & Expense Tracker workbook is prepared with separated input,
configuration, summary, dashboard, and instruction sheets. All included sample
transactions are synthetic; no customer or personal data was used.

## Deliverable and decisions

| Item | Location or decision |
| --- | --- |
| Workbook | `products/02-budget-tracker/budget_expense_tracker.xlsx` |
| Input and validation | `Transactions`: 99 synthetic sample rows, 999 prepared input rows (7:1005), data-validation lists, and `Entry QA` formula coverage through row 1,005 |
| Configuration | `Categories`: editable expense budgets and the permitted category names |
| Results | `Monthly Summary`: formula-driven monthly totals; `Dashboard`: latest-month income, expense, net cash flow, savings rate, category variance, and two charts |
| Usage guide | `Instructions` and `LISTING.md` |
| Optional automation | `budget_tracker_script.gs`; setup is optional and does not change the workbook formulas |
| Publication | **HOLD** — marketplace upload, payment, and customer-data intake require explicit human approval |

## Reopening and verification record

Reopened with `@oai/artifact-tool` on 2026-09-03 and checked the five expected
worksheets: `Dashboard`, `Transactions`, `Categories`, `Monthly Summary`, and
`Instructions`.

| Check | Result |
| --- | --- |
| Synthetic input records | 99 populated transaction rows; pass |
| Dashboard latest-month outputs | Income `$5,475`; expenses `$3,223`; net cash flow `$2,252`; savings rate `41.1%`; pass |
| Critical formulas | `Dashboard!B3`, `A6`, `C6`, `E6`, and `G6` use expected bounded formulas; pass |
| Formula-error scan | No `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, or `#N/A`; pass |
| Visual review | All five sheets rendered and reviewed; titles, headers, input areas, result tables, and charts are visible; pass |
| Apps Script date/type regression | 9 passed; 0 failed |
| Extreme QA regression | `phi-worker/test_product_extreme_qa.py`: 4 passed |
| Repository verification | `scripts/harness_check.ps1` passed; `scripts/verify.ps1`: 170 passed, 1 skipped in 28.93s |

The reusable verifier is `products/02-budget-tracker/verify_workbook.mjs`. It
reopens the saved `.xlsx`, checks the sheet structure and representative results,
scans for formula errors, and renders every sheet for visual review.

## Next input

Before any sale or external sharing, obtain explicit human approval for the
marketplace listing and pricing. For a buyer-specific setup, collect only the
approved category names, one currency, and monthly budget targets; do not request
or import customer transaction history until the buyer has explicitly authorized
that handling.

## Metric label correction — 2026-09-23

The 2026-09-03 table above records the original label. The dashboard now calls
the 41.1% KPI **Income Left**. Its formula remains `(income - recorded outflows) /
income`. The `Savings & Goals` category includes a $600 synthetic savings
transfer classified as an expense, so the KPI measures income left after that
transfer and must not be presented as total savings rate. The workbook generator,
listing draft, portfolio example, and dashboard screenshot use the corrected
term. The saved workbook was compared against its predecessor: only
`Dashboard!G5` changed, with formulas, styles, charts, validation, and layout
preserved.

## Edge-case formula fixes — 2026-09-28

KAN-4 (B-3) recalculation review found four edge-case defects; details and the
before/after checks are in `B3_RECALC_BOUNDARY_RECORD.md`. Fixed in
`build_workbook.mjs` and regenerated:

- `Dashboard!B3` is blank when no transaction dates exist (was January 1900).
- `Transactions!I7:I1005` Entry QA uses `COUNTIFS` on category name and type, so
  Expense+Salary or Income+Groceries is flagged.
- `Dashboard!G6` shows `No income` when income is 0; `E12:E21` show `No budget`
  when a zero budget has spending (both were 0%).

New SHA-256 `1D8EA57112EDB1A61912CFBC7C5E3266C8543644998D30B014D2B68E5AC783C3`. `recalc_boundary_check.py` (LibreOffice recalculation, 53
checks), `verify_workbook.mjs`, `verify_portfolio_source.py`, and the Apps Script
tests pass. Sample-data results are unchanged. The 2026-09-23 native Google Sheets
validation was run on the previous file and has not been repeated.
