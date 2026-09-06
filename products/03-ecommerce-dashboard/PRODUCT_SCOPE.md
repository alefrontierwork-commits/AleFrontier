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
`Paid`, `Shipped`, or `Delivered` and have no Order QA flags. Units at risk is the sum of OnHand for SKUs
at or below ReorderPoint. Low-stock SKU count is the number of those SKUs.

`Orders!Order QA` is a fail-visible input gate. Before relying on the dashboard,
the buyer must resolve every `REVIEW` flag for a missing order ID/channel/SKU, identical input lines, unsupported
status, invalid order date, non-positive quantity, or negative unit price. A
blank QA cell is not proof that source exports are complete or reconciled.

Dashboard sales KPIs exclude flagged rows and show the number excluded.
Monthly Summary and its chart show a rolling 12-month window ending in the
latest order month; B4 optionally selects an earlier end month. Dashboard
KPI cards retain their all-time scope regardless of that chart selector.

Different lines within the same Channel + OrderID are valid. Identical eight-field
lines are ambiguous and all copies are flagged for manual resolution. Order Count
in column L counts each eligible order once, in its earliest eligible month.
Sales and units retain each line's date. Identifiers are case-insensitive.
Only input columns A:H are editable; formula columns I:L must be preserved.
Order input beyond the 500-line capacity blocks sales KPIs and monthly figures
with #N/A. Cancelled/Returned lines are excluded, not used to infer refunds.

## Explicit exclusions

- No marketplace, API, payment, or inventory-system connection.
- No data upload, access, storage, repair, or reconciliation service.
- No multi-source merge, forecasting, purchase orders, tax, accounting, or
  financial advice.
- No guarantee that source exports are complete or correct.
