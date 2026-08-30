# TASK-2026-PRODUCT-EXTREME-QA: Product Extreme QA Suite

## Goal

Turn the implemented spreadsheet products into fail-visible tools: malformed or
unsafe inputs must produce a clear `REVIEW` state rather than a plausible but
silent result. Add a durable, executable release gate for product input
contracts and capacity boundaries.

## Scope

- In scope: Data Cleaning Toolkit, Budget & Expense Tracker, and Ecommerce
  Dashboard workbook input boundaries; synthetic adversarial scenarios;
  regression tests; buyer instructions; an explicit release gate.
- Out of scope: a guarantee of future spreadsheet-platform compatibility,
  customer-data intake, live integrations, financial reconciliation, or
  marketplace publication.

## Acceptance criteria

- [x] Every implemented product has a visible review path for malformed or
  suspicious row inputs that can bypass spreadsheet dropdown validation.
- [x] The capacity boundary and formula-fill boundary for each workbook are
  asserted by an executable test.
- [x] The common synthetic scenario matrix covers blank, duplicate, malformed,
  out-of-range, and boundary-capacity inputs where applicable.
- [x] Buyer-facing instructions require review of the visible QA state before
  relying on a result.
- [x] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM. Spreadsheet formulas must fail visibly rather than make
  financial, inventory, or data-quality claims from invalid input.
- Sensitive-data handling: synthetic fixtures only.
- External action: none. Listing, sale, payment, or customer-file processing
  is not authorized by this task.

## Completion record

Status: **Complete** (2026-08-30)

- Budget Tracker now exposes `Entry QA` for invalid pasted dates, types,
  categories, and non-positive amounts through row 1,005.
- Ecommerce Dashboard now exposes `Order QA` for duplicate IDs, unsupported
  statuses, invalid dates, non-positive quantities, and negative unit prices
  through row 506.
- `products/EXTREME_QA.md` defines the synthetic failure matrix and release
  procedure. `phi-worker/test_product_extreme_qa.py` keeps each product's
  visible-QA and capacity contract under regression test.
- Verification: Budget Apps Script tests 9 passed; Data Cleaning date parity
  132 cases passed; Product 01 and Product 03 artifact verifiers passed;
  `scripts/harness_check.ps1` passed; standard `scripts/verify.ps1` passed
  **170 passed, 1 skipped** in 13.99 seconds.
