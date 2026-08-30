# Product scope — Ecommerce Order & Inventory Dashboard v1

## Target customer

This self-serve template is for a small seller who can export one compatible
order file and maintain one inventory list. It provides a repeatable operating
view before a seller invests in a connected inventory system.

## Delivered files

| File | Buyer use |
| --- | --- |
| `ecommerce_order_inventory_dashboard.xlsx` | Excel-compatible, Google Sheets-ready workbook with Dashboard, Orders, Inventory, Monthly Summary, and Instructions tabs. |
| `QUICK_START.md` | Input contract, KPI definitions, and setup steps. |

All included order, SKU, product, channel, and amount values are synthetic.

## Fixed KPI definitions

Net sales, fulfilled orders, and units sold count only rows whose status is
`Paid`, `Shipped`, or `Delivered`. Units at risk is the sum of OnHand for SKUs
at or below ReorderPoint. Low-stock SKU count is the number of those SKUs.

`Orders!Order QA` is a fail-visible input gate. Before relying on the dashboard,
the buyer must resolve every `REVIEW` flag for a duplicate order ID, unsupported
status, invalid order date, non-positive quantity, or negative unit price. A
blank QA cell is not proof that source exports are complete or reconciled.

## Explicit exclusions

- No marketplace, API, payment, or inventory-system connection.
- No data upload, access, storage, repair, or reconciliation service.
- No multi-source merge, forecasting, purchase orders, tax, accounting, or
  financial advice.
- No guarantee that source exports are complete or correct.
