# Manual release check — Budget & Expense Tracker v1

Status: required human-operated release check. Use only the synthetic sample
included with the product. Do not enter real bank, card, or personal data.
Adapted from `products/01-data-cleaning-toolkit/MANUAL_GOOGLE_SHEETS_RELEASE_CHECK.md`.

## Goal

Confirm on a real screen that the buyer ZIP opens in Excel and Google Sheets,
that Entry QA flags every invalid row a buyer can paste past data validation,
and that the `products/EXTREME_QA.md` Budget Tracker row holds.

## Before you start

1. Run `python products/02-budget-tracker/build_delivery_package.py` and use
   only the three files inside `dist/budget-expense-tracker-v1.zip`.
2. Work on a copy. Record the app (Excel desktop / Excel web / Google Sheets),
   browser, spreadsheet locale and timezone, and the date.

## Steps and evidence

| # | Action | Expected |
|---|---|---|
| 1 | Open `budget_expense_tracker.xlsx` in Excel, then upload it to a test Google Drive folder and open as Google Sheets | Five tabs: Dashboard, Transactions, Categories, Monthly Summary, Instructions. No `#REF!`, `#VALUE!`, `#NAME?` |
| 2 | Compare Dashboard KPIs with the shipped sample | Income 5,475 · Expenses 3,223 · Net 2,252 · rate about 41.1% (values from `verify_workbook.mjs`) |
| 3 | Paste (not type) a row with date text `13/45/2026` | Entry QA (I) shows `REVIEW: invalid transaction` |
| 4 | Paste a row with Type `Refund` | `REVIEW: invalid transaction` |
| 5 | Paste a row with a category that is not in Categories, then one whose type is the opposite of column C | Both `REVIEW: invalid transaction` |
| 6 | Paste rows with Amount `0` and `-10` | Both `REVIEW: invalid transaction`; KPI totals unchanged |
| 7 | Leave a fully blank row between valid rows | Entry QA stays blank; no KPI change |
| 8 | Fill row 1,005 with a valid synthetic transaction | Month (G) and Entry QA (I) still calculate; row 1,006 is outside the prepared range (documented limit) |
| 9 | Google Sheets only: paste `budget_tracker_script.gs` into Extensions → Apps Script, save, reload | Budget Tracker menu appears |
| 10 | Run Add Transaction once with a synthetic entry | Written to the first fully empty row in 7:1005; partial rows untouched |
| 11 | Change Dashboard B3 to the last date of an earlier month; set and clear Monthly Summary B4 | KPIs follow B3; chart window follows B4 and returns to automatic when cleared |

Take screenshots of steps 1, 3–6, 8 and 10. Do not record any credentials.

## Pass condition

Every step matches the expected column. Any mismatch blocks external
publication until it is reproduced, fixed in `build_workbook.mjs`, rebuilt,
and rechecked with `verify_workbook.mjs`, `recalc_boundary_check.py`, and
`build_delivery_package.py`.
