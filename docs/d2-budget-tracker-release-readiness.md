# D-2 budget tracker release readiness — 2026-09-23

## Decision

The limited synthetic portfolio candidate is technically ready for a publication decision. External posting has not occurred. The paid Google Sheets product is not yet ready to claim live Apps Script operation or to publish a sales listing.

## Functional evidence

- Saved workbook: `products/02-budget-tracker/budget_expense_tracker.xlsx`, SHA-256 `C7205271E47BCC5C48DA99C6A9412D4AD806C56E58136CEF3758894934940ACE`. A structural comparison of the edited workbook found only `Dashboard!G5` changed to `INCOME LEFT`; formulas, styles, charts, validations, and sheet layout matched the prior saved version.
- Independent source and example checks passed: 99 synthetic source rows, 13 August rows, income $5,475, expenses $3,223, net cash flow $2,252, expense budget $4,345, budget variance $1,122, income left 41.1%. The Apps Script unit checks passed 9/9.
- Private [native Google Sheets validation copy](https://docs.google.com/spreadsheets/d/1tnaW8NpK2NkZuLgwpwiN9mfdSndk8Go9VQoqa5r7EHE/edit) was imported on 2026-09-23. All five sheets and both charts were present. The type, category, and payment method dropdown rules on `Transactions!C7:E7` were present. Dashboard and Monthly Summary values matched the independent calculation. The dashboard rendered in the Sheets UI.
- Live mutation: changing `Transactions!F93` from 4,850 to 4,851 changed the dashboard income to 5,476, net to 2,253, and the August summary to the same values. Restoring 4,850 restored dashboard income 5,475, expenses 3,223, net 2,252, ratio 41.1%, and August summary budget variance 1,122.
- The Google Sheets copy uses locale `ko_KR` and time zone `America/Los_Angeles`; the tested dates and monthly aggregates rendered correctly. Cross-time-zone date entry was not exercised.

## Public candidate review

- The candidate is `portfolio/budget-expense-evidence/` and contains ten files: README, MIT license, changelog, two synthetic CSVs, calculation definitions, attribution, dashboard screenshot, recalculation script, and a standalone prepublication check.
- `verify/prepublish.ps1` passed both in place and in a clean copy at `.test-tmp/d2-public-check-20260923/`. The clean copy's `python verify/recalculate.py --check` passed. All relative Markdown links resolved.
- Manual review of the candidate found no workbook, Apps Script, delivery package, customer data, contact details, credentials, or private paths. The screenshot uses synthetic values. The public example does not reproduce the paid workbook.

## Remaining gate

1. With user approval, the optional Apps Script was saved in the private [D-2 Budget Tracker Validation script project](https://script.google.com/u/0/home/projects/1VxYD0R_6Pt_AdLXT-i_48jlb08nl-2ccubP02SN9LC1zLHsFRqaQKPrn/edit). Reloading the sheet displayed all three Budget Tracker menu items. `Refresh Dashboard` then requested Google authorization. The permission review window did not become available in the in-app browser, so execution was cancelled; no successful script run or quick-entry transaction is claimed. Local script tests passed, but the optional runtime and authorization flow remain unverified. Do not publish the Standard or Premium sales claim until this is exercised.
2. A human must approve the exact public GitHub destination and final candidate before creating a repository or posting. The sales listing and pricing require a separate approval after the live optional script check.
3. The current portfolio candidate is private. Re-run the clean-copy and prepublication checks immediately before any external posting.

## Addendum — 2026-09-28

The workbook was regenerated with four edge-case formula fixes (KAN-4, see
`products/02-budget-tracker/B3_RECALC_BOUNDARY_RECORD.md`). The saved workbook
SHA-256 is now `1D8EA57112EDB1A61912CFBC7C5E3266C8543644998D30B014D2B68E5AC783C3`; the hash and native Google Sheets evidence above refer to
the previous file. Re-import and re-check in Google Sheets before relying on the
live-validation claim. Local recalculation, portfolio recalculation, and
`verify/prepublish.ps1` pass on the new file.
