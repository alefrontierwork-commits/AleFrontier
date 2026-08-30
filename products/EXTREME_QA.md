# Product Extreme QA Release Gate

## Standard

AleFrontier products do not claim to survive every future spreadsheet version
or every possible input. They must instead fail visibly: an unsupported or
suspicious input must produce `REVIEW`, preserve the source row, and direct the
buyer to correct it before relying on a result. A normal-looking dashboard is
not evidence that its source export is complete or correct.

## Synthetic adversarial matrix

| Failure class | Data Cleaning Toolkit | Budget Tracker | Ecommerce Dashboard | Required safe outcome |
| --- | --- | --- | --- | --- |
| Blank row | Formula QA remains blank | Entry QA remains blank | Order QA remains blank | No phantom record or KPI contribution |
| Ambiguous or malformed date | `REVIEW` / date note; no date guessing | `REVIEW: invalid transaction` | `REVIEW: invalid OrderDate` | Buyer corrects the source value |
| Duplicate identity | Exact `OrderID` QA flag | Not applicable to a personal transaction log | `REVIEW: duplicate OrderID` | No silent acceptance as an independent record |
| Invalid controlled value | Date convention is selected once | `REVIEW: invalid transaction` for an invalid type or category | `REVIEW: invalid status` | Buyer corrects the value; no assumed mapping |
| Invalid numeric value | Existing row QA rules remain visible | `REVIEW: invalid transaction` for a non-positive amount | `REVIEW` for non-positive quantity or negative unit price | No plausible-looking total from invalid input |
| Capacity edge | Row 1,001 is the final formula-QA row | Row 1,005 is the final prepared transaction row | Row 506 is the final prepared order/inventory row | Formula coverage is bounded and documented |

## Release procedure

1. Rebuild every changed workbook from its source.
2. Run the product verifier and the common `test_product_extreme_qa.py` test.
3. Render the changed input sheet and inspect the visible QA column.
4. Run `scripts/harness_check.ps1`, then `scripts/verify.ps1`.
5. If a test fails, add the failing synthetic case to the relevant regression
   test before declaring a correction complete.

No product may be marked release-ready when a `REVIEW` signal is hidden,
missing at its documented capacity boundary, or described as a guarantee that
source data is complete or correct.
