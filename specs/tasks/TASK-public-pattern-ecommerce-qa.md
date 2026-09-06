# Public-pattern ecommerce reliability

## Scope and sequence

1. Verify UCI provenance/licence and aggregate-profile the existing raw file.
2. Build independent synthetic fixtures with explicit expected results.
3. Compare a Python/Decimal oracle with saved workbook calculations.
4. Repair order/line identity, counts, and fail-visible capacity boundaries.
5. Validate in native apps if authorized/available, then refresh buyer ZIP.

Preserve all pre-existing changes. No public source rows in fixtures, reports,
customer packages, or external uploads. No payment, publication, or Notion edits.
Inventory, Budget and Cleaning follow-up work remains outside this first order-data pass.

## Contract

Eight input columns remain unchanged. Same channel + OrderID is one order;
different product lines are valid. All eight identical input fields are an
ambiguous duplicate candidate: flag all copies for manual resolution, never
guess which one to retain. No claim that identical rows prove duplication.
Paid/Shipped/Delivered positive-quantity lines with no QA flags contribute;
Cancelled/Returned lines do not. Returns are not inferred as refund offsets.
Order count is distinct channel + OrderID among eligible lines, counted once
in its earliest eligible calendar month. Native app and capacity checks must
be explicit, never represented by model assertions.

## Acceptance

- Original raw SHA unchanged; profile contains aggregates only.
- Fixture expected results established independently before workbook edits.
- Valid multi-line orders preserved, ambiguous copies visible, totals reconcile.
- Capacity overflow cannot present a clean QA result within the declared guard range.
- Product verifier, targeted regressions, harness and repository checks recorded.
- Native app limitations and remaining product risks recorded separately.

## Current handoff — 2026-09-06

Steps 1–4 have local evidence: unchanged source hash, aggregate-only profile,
16/16 synthetic workbook scenarios, 8/8 existing priority regressions, product
verifier exit 0. Harness passed; repository verification: 179 passed, 1 skipped.
Step 5 is pending explicit synthetic-workbook upload approval for native Sheets
validation. The build exit-code anomaly also requires human review; no further
blind build retries. Buyer ZIP remains unchanged in this pass and is not this
candidate revision. Overall status HOLD, not complete. Full evidence and gaps:
`products/03-ecommerce-dashboard/qa/VALIDATION_RECORD.md`.
