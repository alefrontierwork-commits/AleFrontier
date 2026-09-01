# Synthetic CSV sample record

Status: **COMPLETE — 2026-09-01**

## Artifact and boundary

`synthetic_sample_orders.csv` is a 33-row synthetic order-input fixture whose
ten columns exactly match the visible input columns in
`data_cleaning_toolkit.xlsx`. It is an internal verification asset and is not
included in `dist/data-cleaning-toolkit-v1.zip`.

The rows use invented order IDs, names, contact values, products, and amounts.
They were designed from public retail-data patterns only; no UCI Online Retail
or other public-dataset row is copied or redistributed.

## Test coverage encoded in the fixture

| Condition | Rows | Expected use |
| --- | --- | --- |
| Exact duplicate order ID | `ORD-1004` twice | Duplicate-ID QA review |
| Missing contact fields | `ORD-1003`, `ORD-1006`, `ORD-1012`, `ORD-1019`, `ORD-1025` | Missing-field QA review |
| Negative quantity consistent with return | `ORD-1003`, `ORD-1016` | Valid returned-order handling |
| Negative quantity inconsistent with status | `ORD-1007`, `ORD-1022`, `ORD-1028` | Quantity/status QA review |
| ISO, text, dot, and slash dates | Multiple rows | Date parsing and normalization coverage |
| Ambiguous slash dates | `ORD-1002`, `ORD-1007`, `ORD-1011` | `REVIEW` / `MM/DD` / `DD/MM` convention behavior |
| Whitespace and casing variation | Multiple names and products | Normalization coverage |

## Verification record

- `python products/01-data-cleaning-toolkit/verify_product.py` passed: 12
  artifacts, five workbook tabs, a matching 33-row CSV and workbook sample,
  27,000 QA formulas, Settings date convention, and Date Note output.
- `python products/01-data-cleaning-toolkit/test_formula_parity.py` passed:
  132 workbook/App Script date cases.
- `node --test --test-isolation=none
  products/01-data-cleaning-toolkit/test_cleaning_script.mjs` passed: 30
  tests, 0 failures.

## Next action

Use this fixture in the scheduled full Toolkit workflow test, then record any
buyer-facing issue in the Toolkit error-and-improvement log. External posting,
sales, payment, and customer-data intake remain out of scope pending human
approval.
