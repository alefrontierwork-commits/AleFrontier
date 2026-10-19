# Delivery package boundary — Budget & Expense Tracker v1

## Buyer ZIP

Run `build_delivery_package.py` after rebuilding and verifying the workbook.
It creates `dist/budget-expense-tracker-v1.zip` with exactly these buyer files:

1. `budget_expense_tracker.xlsx`
2. `budget_tracker_script.gs`
3. `QUICK_START.md`

The same command then re-opens the ZIP in an empty folder and fails if the CRC
check fails, a file is missing or extra, any file differs from the source copy,
the workbook does not have its five tabs, or the Apps Script has no `onOpen`
menu. The ZIP is a local build artifact (`dist/` is ignored by Git). Inspect it
before any human-approved external publication.

## Internal-only files — never include in the buyer ZIP

- `build_workbook.mjs`: workbook source generator.
- `verify_workbook.mjs`, `verify_portfolio_source.py`, `recalc_boundary_check.py`,
  `test_budget_tracker_script.mjs`: internal verification.
- `build_delivery_package.py`: internal ZIP builder and checker.
- `LISTING.md`, `BUYER_SUPPORT_DRAFT.md`, `DELIVERY_PACKAGE.md`,
  `WORKBOOK_COMPLETION_RECORD.md`, `B3_RECALC_BOUNDARY_RECORD.md`, and
  `preview_*.png`: listing, support, packaging, and review materials.
- `backups/`: internal version snapshots.

`BUYER_SUPPORT_DRAFT.md` is a seller-side draft for human review. Its approved
text goes into marketplace messages, not into the ZIP.

No internal file is required for a buyer to use the workbook and optional Apps
Script. The builder rejects any unexpected package member.
