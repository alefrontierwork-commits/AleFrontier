# TASK-2026-PRODUCT-03: Ecommerce order and inventory dashboard

## Goal

Create a self-serve Excel/Google Sheets-ready workbook for a small seller to
review one compatible order export and an inventory list. The workbook must
show a fixed set of five operational KPIs without connecting to a marketplace,
handling buyer data, or claiming accounting reconciliation.

## Scope

- In scope: synthetic sample data, documented input tabs, formula-driven
  dashboard, stock-risk flag, export guide, preview images, and executable
  verification.
- Out of scope: marketplace/API login, live imports, multi-source merge,
  purchase-order management, financial/accounting reconciliation, forecasting,
  and any processing of customer files by AleFrontier.

## Input contract

- `Orders`: `OrderID`, `OrderDate`, `Channel`, `SKU`, `Product`, `Status`,
  `Quantity`, `UnitPrice`.
- `Inventory`: `SKU`, `Product`, `OnHand`, `ReorderPoint`, `UnitCost`.
- Compatible statuses are `Paid`, `Shipped`, `Delivered`, `Cancelled`, and
  `Returned`. Only `Paid`, `Shipped`, and `Delivered` contribute to sales,
  order, and unit KPIs.

## Acceptance criteria

- [x] Workbook provides exactly five labeled dashboard KPIs: net sales,
  fulfilled orders, units sold, units at risk, and low-stock SKU count.
- [x] Sample data is entirely synthetic and includes at least one cancelled or
  returned order, one duplicate-order QA flag, and one low-stock SKU.
- [x] Inputs, formulas, and exclusions are documented for a buyer.
- [x] Formula values are recalculated and scanned for Excel errors.
- [x] Workbook is visually reviewed; `scripts/harness_check.ps1` and
  `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM
- External action required: NO for creation. Marketplace publication, payment,
  KYC, and customer-data intake remain human-approval-only actions.
- Sensitive-data handling: synthetic data only.

## Completion record

- Files changed: `products/03-ecommerce-dashboard/` product artifacts and this
  task file; `docs/offer-catalog.md`, `docs/decisions.md`, and
  `PROJECT_STATUS.md` state the updated implementation status.
- Product verification: `verify_product.py` passed: 5 artifacts, 5 workbook
  tabs, 5 formula-driven KPIs, duplicate-order QA, and stock-risk formulas.
  The buyer-only ZIP was built and its two expected files were re-opened.
- Workbook QA: artifact inspection returned zero Excel formula-error matches;
  Dashboard, Orders, Inventory, Monthly Summary, and Instructions were
  rendered and reviewed after the month-label chart correction.
- Repository verification: `scripts/harness_check.ps1` passed (10 required
  artifacts and policy links); `scripts/verify.ps1` passed with exit code 0
  after discovering 38 test files (2026-08-29).
- Remaining risk: the workbook accepts one compatible export only. It does not
  reconcile source records, merge channels, or access external systems.
- Next start point: build Product 04, AI Automation Starter Pack.
- Status: Complete.
