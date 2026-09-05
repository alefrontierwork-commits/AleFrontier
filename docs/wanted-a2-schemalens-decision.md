# Wanted AI Championship 2026 — A-2 service decision

## Decision

Build **SchemaLens AI for Order Exports**, a browser-first AI agent that turns
an order CSV into a reviewable sales-operations data contract. It finds risky
data patterns locally, explains their likely KPI consequences, asks the user
for the few policy decisions that only the business can make, and drafts the
resulting import rules for review.

## Why this is the right submission scope

It extends the repository's proven data-cleaning and ecommerce-dashboard
directions without pretending that a spreadsheet template is a deployed
service. A generic CSV profiler would compete directly with established data
preparation products. The differentiator is the business-policy gap: a tool
can find a negative quantity, but it cannot know whether it means a return, a
cancellation adjustment, or an input error without asking the operator.

## User journey

```text
Choose CSV locally
  -> Local order profile and KPI-risk scan
  -> Review aggregate diagnostic
  -> AI explains operational risk and asks policy questions
  -> User confirms return, cancellation, date, and inclusion rules
  -> Validate an order-import data contract
  -> Download diagnostic + contract
```

The CSV never leaves the browser in this MVP. The AI request contains only
column-level metadata, aggregate diagnostics, KPI-risk flags, and the user's
declared operating purpose after the user starts the request.

## First implementation slice

1. Create the local order-CSV profiler with synthetic fixtures for duplicate
   OrderIDs, cancelled orders, negative quantities, mixed date formats,
   invalid prices, and empty files.
2. Define versioned schemas for the aggregate diagnostic, AI policy questions,
   user policy answers, and order-import data contract.
3. Add a browser UI that shows KPI risks before an AI request can be made,
   collects policy decisions, validates the final contract, and exports both
   artifacts locally.
4. Add the serverless AI adapter only after its provider, key storage, request
   budget, and rate-limiting controls have received human approval.

## Submission evidence checklist

- Working public URL and a clean-browser access test.
- A demo CSV containing only synthetic data.
- Problem, core flow, AI role, and tool-use disclosure matching the live app.
- A visible demonstration that the AI asks policy questions rather than
  inventing a correction.
- Evidence that raw CSV data is not sent to the AI endpoint by default.
- Final link check during the judging period.

## Boundary

The first release is deployed as a no-cost static Vercel app at
https://wanted-ai-championship-2026.vercel.app/. It contains no serverless
adapter, provider key, or runtime model call. A future same-origin AI adapter
remains a separate, human-approved change requiring its own key, cost, and
abuse-control evidence.

See `specs/tasks/TASK-2026-WANTED-A2-SCHEMALENS-DECISION.md` for the complete
scope, acceptance criteria, and risks.

## Initial experiment evidence

The local experiment harness generated eight controlled order-data risk
patterns across 25 seeded variants each. Its first full run profiled 2,000,000
synthetic rows in 200 cases; every expected `READY`, `REVIEW`, or `BLOCK`
decision matched. This is regression evidence for the deterministic local
profiler, not evidence of real-world accuracy or a deployed AI service.
