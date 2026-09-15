# TASK-2026-OFFER-CATALOG-B: 20 unique offer catalog

## Goal

Define 20 distinct sale-ready offers for the four active Master Products and
map their planned eligibility across the approved Gig channels without
publishing, accepting payment, completing KYC, or receiving customer data.

## 2026-09-05 design completion and evidence

- Internal catalog design is complete; marketplace sale readiness remains on
  hold. Existing 16 individual IDs and 4 bundle IDs are preserved.
- Changed `docs/offer-catalog.md`: specified all 16 Basic/Standard/Premium
  scopes, input limits, delivery estimates and correction rounds. Separated
  existing-template setup from new summary formulas/code; fixed bundle tiers
  to Basic and documented overlapping component delivery without double billing.
- Changed `docs/channel-account-status.md`: linked the current 13-channel
  allocation overlay. Account/KYC/payout states were not inferred or changed.
- Added `scripts/verify_offer_catalog.py`: checks unique IDs, required fields,
  increasing tier prices, valid bundle references, Basic bundle arithmetic,
  complete tier definitions and exact channel-name coverage against the status
  table. Executed with `phi-worker/.venv/Scripts/python.exe`: PASS, 20 offers,
  16 tier definitions, 4 bundles, 13 channels. Discounts: 12.5%, 6.7%, 11.6%, 7.7%.
- `powershell -ExecutionPolicy Bypass -File scripts/harness_check.ps1`: PASS,
  10 required artifacts and policy links (also rerun after adding the verifier).
- `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`, with
  `ALEFRONTIER_RUN_PC_QWEN_SMOKE=1`: first sandbox run failed with pytest
  temporary-directory WinError 5. Approved execution outside the sandbox
  passed: **171 passed, 0 skipped, 44.22 seconds**, 39 test files, exit 0.
- Every saved change and verification outcome was recorded through
  `scripts/log_obsidian_event.ps1` in `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Official Fiverr and PeoplePerHour policy pages were read on 2026-09-05;
  exact sources and limits are in the catalog. Other channel candidates are
  internal scope-fit proposals, not confirmed platform eligibility.
- Next start point: separate product repair task for DC TK-001/002, then
  tier-package QA and AU prototype release verification. From 2026-10-12,
  B-1 records actual account capacity and assigns eligible offers. Prices stay
  non-binding pending November pre-sale review. No external publication,
  account operation, customer-data intake or Notion status edit occurred.
- Confidence: HIGH in structural consistency; commercial demand, channel
  eligibility and product release readiness remain unverified by these tests.

## Scope

- In scope: Offer names, buyer, fixed scope, exclusions, price tiers, delivery
  formats, bundle composition, duplication review, and channel-plan evidence.
- Out of scope: Marketplace publication, account setup, KYC, payment setup,
  customer data intake, and implementation of products 03 or 04.

## Inputs and evidence

- Relevant files: `PROJECT_STATUS.md`, `docs/security.md`, `docs/runbook.md`,
  `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`, and
  `products/02-budget-tracker/LISTING.md`.
- Required evidence: `docs/offer-catalog.md`, official channel-policy links,
  `scripts/harness_check.ps1`, and `scripts/verify.ps1`.

## Acceptance criteria

- [x] The catalog defines 16 individual offers and 4 purpose-based bundles.
- [x] Every offer states buyer, scope, price tiers, and delivery format.
- [x] A duplication review and a channel eligibility map exist.
- [x] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM
- External action required: YES (publication, KYC, and payment require human approval)
- Sensitive-data handling: No credentials or customer data; service offers
  describe only the future approved intake boundary.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: `docs/offer-catalog.md`, `docs/decisions.md`,
  `PROJECT_STATUS.md`, `products/02-budget-tracker/LISTING.md`, this task
  file, and the Obsidian `Gig 판매.md` strategy note.
- Verification command and result: catalog structure check passed (16
  individual offers + 4 bundles); `scripts/harness_check.ps1` passed; after
  sandbox-only temporary-folder access was isolated, unrestricted local
  `scripts/verify.ps1` passed: 161 passed, 1 skipped (2026-08-29).
- Evidence produced: 20-row catalog, duplication review, channel publication
  mapping, and current official policy links for supported listing mechanics.
- Remaining risks: EC and AU product deliverables are not built; every catalog
  price remains a non-binding hypothesis pending pre-sale review; seller
  eligibility, country availability, KYC, payment setup, and marketplace
  publication require explicit human approval. Blog-linked service channel
  inventory remains unknown and is intentionally unmapped.
- Confidence: MEDIUM

## 2026-08-31 completion re-verification

- Files changed today: `docs/offer-catalog.md`, the Obsidian Gig strategy
  note, and this task record. The catalog, duplication review, and channel
  mapping remain internal; no marketplace, KYC, payment, or customer-data
  action was taken.
- Verification: catalog structure check passed (16 individual offers + 4
  bundles = 20 unique IDs). `powershell -ExecutionPolicy Bypass -File
  .\\scripts\\harness_check.ps1` passed (10 required artifacts and policy
  links). `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1`
  passed with exit code 0 after discovering and running 39 test files.
- Next start point: obtain explicit human approval before any account, KYC,
  payment, or publication action; then validate the planned EC and AU product
  deliverables before creating channel-specific listing drafts.

## 2026-09-01 closure re-verification

- Files changed today: this task record only. The catalog, duplication review,
  and channel publication mapping remain in `docs/offer-catalog.md`; no
  marketplace, KYC, payment, or customer-data action was taken.
- Verification: `powershell -ExecutionPolicy Bypass -File
  .\\scripts\\harness_check.ps1` passed (10 required artifacts and policy
  links). The first sandboxed pytest attempt failed when pytest re-read its
  own temporary directory during session cleanup (`WinError 5`), so the
  standard repository command was rerun with local filesystem authority:
  `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` passed
  with **170 passed, 1 skipped** in 22.92 seconds.
- Next start point: the account, KYC, payout, tax, and actual-listing-limit
  evidence is scheduled as Project B-1 for 2026-10-12 through 2026-10-19,
  excluding Sundays. The human must approve before any identity, payment, or
  tax submission; once dashboard evidence exists, update
  `docs/channel-account-status.md` and allocate catalog offers to actual
  channel capacity.

## 2026-09-03 completion check

- Files changed today: this task record and
  `docs/obsidian-updates/WORK_EVENT_LOG.md`. The catalog, duplication review,
  and conservative channel mapping remain in `docs/offer-catalog.md`; no
  listing, account, KYC, payment, or customer-data action was taken.
- Verification: catalog arithmetic remains 16 individual offers + 4 bundles =
  20. `powershell -ExecutionPolicy Bypass -File
  .\\scripts\\harness_check.ps1` passed (10 required artifacts and policy
  links). The sandboxed `scripts/verify.ps1` run stopped at pytest temporary
  directory cleanup with `WinError 5`; the required local-authority rerun
  passed with **170 passed, 1 skipped** in 11.92 seconds.
- Next start point: from 2026-10-12, use human-provided seller-dashboard
  evidence to update `docs/channel-account-status.md`; then allocate the 20
  catalog offers only to the measured channel capacity. Identity, payment,
  tax, and publication actions each require explicit human approval.

## 2026-09-03 final verification record

- Deliverables confirmed: `docs/offer-catalog.md` retains all required
  deliverables: 16 individually scoped offers, 4 purpose-based bundles, the
  duplication review, and the conservative channel-publication map. Catalog
  structure check confirmed 20 unique IDs with no duplicate ID.
- Files changed today: this task record and
  `docs/obsidian-updates/WORK_EVENT_LOG.md`. No marketplace account, KYC,
  payment, listing, or customer-data action was taken.
- Verification: `powershell -ExecutionPolicy Bypass -File
  .\\scripts\\harness_check.ps1` passed (10 required artifacts and policy
  links). The first sandboxed `scripts/verify.ps1` run ended during pytest
  temporary-folder cleanup with `WinError 5`; the same standard command was
  rerun with local filesystem authority and passed with **170 passed, 1
  skipped** in 11.19 seconds. Both outcomes are recorded in the Obsidian event
  log.
- Next start point: beginning 2026-10-12, use only human-provided seller
  dashboard or official support evidence to replace channel-account `UNKNOWN`
  values. Allocate offers to measured channel capacity after that evidence;
  seek explicit human approval before any identity, tax, payout, payment, or
  publication step.
