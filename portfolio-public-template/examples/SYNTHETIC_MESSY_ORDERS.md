# Synthetic messy orders CSV

`synthetic_messy_orders.csv` is a public, 16-row fixture for demonstrating
first-pass CSV quality checks. Every value is invented: `SYN-` IDs are not
production identifiers, all email addresses use the reserved `example.test`
domain, and no row was copied from a customer export or a public dataset.

## Schema and deliberate cases

The file has ten columns: `OrderID`, `OrderDate`, `CustomerName`, `Email`,
`Phone`, `Product`, `Quantity`, `UnitPrice`, `Currency`, and `Status`.

It intentionally contains one duplicate-ID row, two blank-email rows, one
negative quantity paired with `Completed`, and two slash-date values that are
ambiguous without a table-wide date convention. It also includes clean rows,
valid return/cancellation examples, whitespace/casing variance, and date
formats that the toolkit documents as supported. These are review examples,
not errors to be silently repaired.

## Reproduce and verify

From this directory, run:

```powershell
python .\generate_synthetic_messy_orders.py
python .\validate_synthetic_messy_orders.py
```

Expected validation result: 16 rows, 10 columns, 1 duplicate row, 2
missing-email rows, 1 suspicious negative quantity, and 2 ambiguous
slash-date values.

## Boundary

This CSV is a limited public example, not the paid workbook, Apps Script, or
customer-data service. The quality rules shown here do not establish that a
source file is complete, legally usable, or ready for a downstream system.
