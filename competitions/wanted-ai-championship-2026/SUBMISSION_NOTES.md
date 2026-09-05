# SchemaLens submission notes — static MVP

## Service link

https://wanted-ai-championship-2026.vercel.app/

Verified in an independent browser on 2026-09-05: the landing page loaded with
the local CSV input and intended-use selector visible.

## Problem

Small sales and operations teams can import an order CSV into a dashboard or
inventory workflow without a documented decision for duplicate IDs,
cancellations, mixed date formats, or non-positive quantities and prices.
Those choices can distort revenue, fulfilment, and inventory KPIs.

## What the service does

SchemaLens profiles a selected order CSV entirely in the browser. It produces
an aggregate diagnostic, makes the operator record the policy decisions that
deterministic checks cannot infer, and downloads a reviewable order-import
contract. It does not upload, transmit, retain, or change source CSV data.

## AI use disclosure

This static MVP does not make a runtime model call and must not be described
as doing so. AI-assisted development tools were used to draft, implement, and
test the service under human review. The deterministic browser rules produce
the displayed diagnostic; the tool exposes their limits by requesting an
operator policy decision rather than inventing a correction.

## Tools used

- Codex: implementation, synthetic-fixture creation, and automated testing.
- Browser-native JavaScript: local CSV parsing and diagnostic rendering.

## Verification before final submission

1. Deploy this folder with Vercel's framework preset set to **Other**, no build
   command, and `public` as output directory. `vercel.json` records the same
   output directory.
2. Open the deployed URL in a signed-out or clean browser and profile a
   synthetic CSV only.
3. Verify that the diagnostic and contract downloads work and that browser
   developer tools show no network request after CSV selection.
4. Replace the placeholder service link above, then copy these sections into
   the Wanted submission form without claiming runtime AI use.
