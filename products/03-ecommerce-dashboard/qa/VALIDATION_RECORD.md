# Public-pattern validation record

## Source and observed profile

UCI Online Retail, Daqing Chen (2015), DOI 10.24432/C5BW33:
https://archive.ics.uci.edu/dataset/352/online+retail
The official page checked on 2026-09-06 states CC BY 4.0. Attribution source:
https://creativecommons.org/licenses/by/4.0/
Project policy is stricter: no source rows are redistributed in buyer files.

Existing local XLSX SHA-256:
`43465a06f2ccf7c8b5bd2892bc7defb52f97487934fe93b16ae4c3936424676d`
This identifies the inspected local version, not a publisher-provided checksum.

| Aggregate | Observed |
| --- | ---: |
| Rows / columns | 541,909 / 8 |
| Missing CustomerID | 135,080 |
| Missing Description | 1,454 |
| Invoices | 25,900 |
| Invoices with multiple rows | 20,059 |
| Invoices with multiple products | 20,006 |
| Full-row duplicate excess | 5,268 |
| Cancellation-prefix rows | 9,288 |
| Negative quantity rows | 10,624 |
| Zero-price rows | 2,515 |

The source page says no missing values; the local data actually contains nulls.
Use measured aggregates, not that metadata field, for fixture design. No customer
ID values, descriptions, invoice IDs or source rows are included in this report.
The dataset has no Paid/Shipped/Delivered state: those are synthetic product
contract scenarios, not inferred facts about the UCI records. This historical
single-retailer dataset is not a representative sample of every modern seller.

## Reproduction and independent expected results

`profile_public_retail.py <path-to-Online Retail.xlsx>` reads only and prints
row/type/null/duplicate/date aggregates. The source is never transformed.
`synthetic_cases.json` contains fabricated SYN-* orders and frozen expected
sales/order/unit/flag totals. `reference_orders.py` uses Python Decimal and
grouping, independently of workbook formulas, and asserts every frozen total.
`test_public_patterns.mjs` reopens the saved XLSX for each scenario, injects only
synthetic values in memory, compares outputs/QA rows/monthly totals, then clears
input and checks that totals return to zero. It never exports test mutations.

Run with bundled Node/artifact-tool and set ALE_QA_PYTHON to bundled Python:
`node --test products/03-ecommerce-dashboard/qa/test_public_patterns.mjs`

Baseline: 16 scenarios, 8 passed and 8 failed. One failure was empty-string
fixture representation (changed to blank/null cells); the others exposed
product identity, required input and capacity defects. Results after repair
and native-app limitations are recorded below.

## Observed result — 2026-09-06

- Saved-workbook synthetic scenarios: 16 passed, 0 failed, 0 skipped;
  Node test command exited 0 (124.20 seconds). Python Decimal expected results
  were checked independently before spreadsheet comparisons.
- Existing priority regressions: `products/run_priority_qa.ps1` with bundled
  Node and node_modules: 8 passed, 0 failed, exit 0.
- `python products/03-ecommerce-dashboard/verify_product.py`: exit 0.
- `scripts/harness_check.ps1`: exit 0, 10 required artifacts/policy links.
- `scripts/verify.ps1`: exit 0, 179 passed, 1 skipped (29.21 seconds).
  A skipped check is not verification of that capability.
- Original raw SHA-256 rechecked and unchanged.
- Orders, Dashboard and Monthly Summary rendered previews inspected: sample
  totals 467 sales / 7 orders / 18 units, two identical-line review flags;
  May/June/July sales 139/244/84, orders 3/3/1. Preview is not native-app QA.

Changes repair distinct order identity, required Channel/SKU checks, identical
line review, monthly distinct counts and fail-visible 500-line capacity. Source
rows remain local; fixtures are fabricated and no external upload occurred.

## HOLD — not a sales-readiness certificate

The build exported the workbook/previews and its final formula scan matched
zero error cells, but the build process still returned exit 1. Earlier build
attempts also exposed monthly absolute-reference drift (intermediate tests:
9 passed / 7 failed; a following partial run was interrupted). The reference
drift is repaired and the final saved file passes the tests above; the process
exit anomaly is unresolved. Do not retry the failing build blindly or call it
a successful reproducible release build; human review is required.

No actual Excel or Google Sheets recalculation/import test has been performed.
Local Excel availability was not established. Uploading a synthetic-only
validation workbook to Google Drive requires explicit approval first.
The buyer ZIP was NOT refreshed in this pass; it does not contain this candidate
revision and must not be distributed as the updated version. Native validation,
build-process review and package consistency verification remain release gates.

The inventory watchlist limitation and other products' known QA gaps remain
outside this order-data pass. Public data patterns and these 16 tests do not
establish general market representativeness or guarantee defect-free operation.

ROOT_CAUSE_ALIGNMENT: PASS for the tested order identity/count/capacity defects.
Overall release status: HOLD.
