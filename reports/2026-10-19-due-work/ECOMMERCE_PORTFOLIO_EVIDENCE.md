# Ecommerce model and verification evidence for D3

Prepared locally for portfolio review. No commercial workbook, customer records, account details or full product package is included in this document. Publication is separate.

The order grain is an order line, not one row per order. An order is identified by Channel plus OrderID. Distinct product lines within an order are allowed; identical eight-field input lines are ambiguous and all copies require review. This avoids silently deleting a legitimate repeated purchase while preventing duplicate lines from inflating the dashboard.

Eligible sales and units use Paid, Shipped and Delivered rows only, excluding every flagged row. Quantity must be positive and unit price nonnegative. Invalid dates, missing IDs/channel/SKU and unknown statuses remain visible as REVIEW. This is an input gate, not proof of payment reconciliation. Inventory risk is OnHand at or below ReorderPoint; it is not demand forecasting. Dashboard totals cover all eligible history while the monthly chart covers a rolling twelve-month window.

Invented examples: Channel X / SYNTH-001 / SKU-A / quantity 2 / unit price 10 gives eligible sales 20 when status is Paid. A second distinct SKU line belongs to the same order. Repeating the identical full line flags both copies. A quantity of -2 is not counted as a normal paid sale.

Verification sources: `products/03-ecommerce-dashboard/verify_product.py`, `qa/test_public_patterns.mjs`, `qa/reference_orders.py` and `qa/synthetic_cases.json`. The first command verifies workbook structure and formula contracts; the synthetic-pattern suite compares behavior across representative cases. See the execution report for current results. These checks do not verify a live Google Sheets import or a real marketplace reconciliation feed.

Existing synthetic visual sources for later publication review: `preview_Orders.png`, `preview_Inventory.png`, `preview_Dashboard.png` in the product directory. Do not distribute the buyer workbook with the portfolio. Review screenshot legibility and visible data before publishing.
