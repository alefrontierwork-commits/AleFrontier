# Ecommerce Order & Inventory Dashboard — Quick Start

1. Open `ecommerce_order_inventory_dashboard.xlsx` in Excel or import it into
   Google Sheets.
2. In `Orders`, preserve the first eight input headers and paste one compatible
   export below them. Use the status values shown in the dropdown.
3. In `Inventory`, update the five input columns from one inventory list.
4. Resolve every `Order QA` `REVIEW` flag (missing ID/channel/SKU, identical input lines, invalid status/date,
   quantity, or unit price), then review the five KPI cards and low-stock
   watchlist in `Dashboard`.
5. The monthly chart shows 12 months ending in the latest order month.
   To review an earlier window, enter a date in `Monthly Summary!B4`.
   Clear B4 to return to automatic selection. This selector does not filter
   the all-time dashboard KPI cards.

Rows with any Order QA flag are excluded from sales, units, and fulfilled
order counts until corrected. Dashboard displays the number excluded. Repeated
OrderID values are valid for different lines. Rows identical across all eight
input fields are ambiguous: all copies are flagged, not silently deleted.
Resolve them against your source; identical separate lines cannot be distinguished
without additional source evidence. Do not invent IDs to bypass the warning.
An entirely empty row is not flagged. Input capacity is rows 7:506.

Keep formula columns I:L intact. An order is identified by Channel + OrderID
(case-insensitive, keep whitespace consistent) and counted once among eligible
lines. Its monthly count belongs to the earliest eligible line date; sales and
units belong to each line date. No sorting is required. All input dates must
be real spreadsheet dates, and amounts must be numeric, in one consistent currency.
Paid/Shipped/Delivered lines require positive quantity and nonnegative unit price.
Cancelled/Returned lines are excluded, not subtracted as refund adjustments.
This is not a direct importer for UCI or marketplace-specific export schemas.

If entries extend below row 506, Dashboard shows a capacity BLOCK and sales,
order and unit totals show #N/A instead of partial results. Split the export
before using it; do not delete formula columns to fit more records.

The workbook contains synthetic examples only. It does not connect to a
marketplace, create purchase orders, or perform accounting reconciliation.
