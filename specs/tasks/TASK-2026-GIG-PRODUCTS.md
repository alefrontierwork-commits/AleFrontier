# TASK-2026-GIG-PRODUCTS: Five Master Gig products

> **SUPERSEDED (2026-08-29):** This five-product plan included the retired Game Studio Competitor Research Kit. Use `docs/offer-catalog.md` and `specs/tasks/TASK-2026-OFFER-CATALOG-B.md`, which define four active Master Products and 20 offers/bundles. Do not use this task as an active delivery contract.

## Goal

Prepare five sale-ready Master Gig products in the approved production order. Each product must use synthetic examples, state its scope clearly, and have executable verification appropriate to its workbook or code.

## Scope

- In scope: Verify the existing Data Cleaning Toolkit and Budget Tracker; create the Ecommerce Order, Inventory & Reconciliation Dashboard, AI Automation Starter Pack, and Game Studio Competitor Research Kit; prepare listing copy and safe GitHub-demo boundaries.
- Out of scope: Publishing to a marketplace or GitHub, handling customer data, sending customer messages, or changing payment accounts.

## Inputs and evidence

- Relevant files: `products/01-data-cleaning-toolkit/`, `products/02-budget-tracker/`, `PROJECT_OVERVIEW.md`, Obsidian Gig and GitHub plans.
- Required evidence: formula/code verification, synthetic-data confirmation, visual workbook review where applicable, `scripts/harness_check.ps1`, and `scripts/verify.ps1`.

## Acceptance criteria

- [ ] Five Master Gig product folders contain a sale-ready deliverable and listing copy.
- [ ] Spreadsheet products contain formula-driven outputs, synthetic sample data, and no formula errors in inspected ranges.
- [ ] Automation and research products include reproducible examples and explicit scope limits.
- [ ] GitHub demo boundaries are documented without publishing externally.
- [ ] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM
- External action required: YES (marketplace and GitHub publication require human approval; creation itself does not)
- Sensitive-data handling: Synthetic and public-source examples only. Do not place credentials, private customer data, or raw client files in any deliverable.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed:
- Verification command and result:
- Evidence produced:
- Remaining risks:
- Confidence: HIGH / MEDIUM / LOW
