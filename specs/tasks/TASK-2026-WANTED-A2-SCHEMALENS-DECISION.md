# TASK-2026-WANTED-A2: SchemaLens AI service decision

## Goal

Fix a submission-ready product direction for Wanted AI Championship 2026: a
working, privacy-preserving CSV data-quality service with a clear AI role and
a deployable architecture. This record does not create a public deployment or
send any user data to an AI provider.

## Scope

- In scope: problem definition, minimum feature set, AI boundary, deployment
  design, evidence requirements, and implementation order.
- Out of scope: Wanted registration or submission; public deployment; creating
  hosting, billing, AI-provider, or rate-limit accounts; adding credentials;
  processing real customer data.

## Product decision

### Service: SchemaLens AI for Order Exports

SchemaLens AI turns an order CSV into a reviewable data contract for sales
operations. It helps a solo seller or small operations team decide whether an
order export is safe to import into a dashboard, inventory workflow, or sales
report. The central problem is not merely finding dirty values: a user usually
lacks a defensible policy for ambiguous cases such as a negative quantity,
cancelled order, mixed date format, or duplicate order ID. Those choices can
silently distort revenue, fulfilled-order, and inventory decisions.

The AI agent does not invent a correction. It translates measured anomalies
into their operational consequences, asks the minimum policy questions needed
to resolve them, and writes the answers into a human-reviewable order-import
data contract.

### Minimum working flow

1. The browser parses a user-selected order CSV locally and computes its
   schema, null rates, duplicate OrderID candidates, order-status distribution,
   mixed date formats, quantity/price anomalies, and resulting KPI risks.
2. The user selects the intended use: sales dashboard, inventory workflow, or
   settlement review.
3. Only column names, inferred types, aggregate counts, KPI-risk flags, and
   the intended use are sent to the AI endpoint. Raw rows, identifiers, names,
   email addresses, and values are never sent by default.
4. The AI returns structured operational risk explanations and only the policy
   questions needed to create a contract. For example, it asks whether a
   negative quantity is a return, a cancellation adjustment, or an input error.
5. After the user's answers, the AI returns a reviewable order-import data
   contract: accepted statuses, return/cancellation treatment, date rule,
   required fields, and KPI inclusion rules. The browser validates the response
   schema and labels missing evidence as `UNKNOWN`.
6. The user can download the local diagnostic report and data contract. The
   MVP does not automatically modify source data, calculate a financial
   settlement, or trigger an external workflow.

### AI role and tool disclosure

The model is used for bounded operational-risk explanation, policy-question
selection, and data-contract drafting from an already computed aggregate
diagnostic. It is not used to parse CSV files, decide a financial settlement,
or silently change data. The submission describes:

- model/provider selected at approved deployment time;
- the aggregate-only input contract and response schema;
- local deterministic checks that run before and after the AI call; and
- AI-assisted development tools used to create and test the service.

No provider name, model capability, customer outcome, security certification,
or deployment status may be claimed until evidence exists.

## Deployment decision

- **Frontend:** static single-page application on Vercel.
- **AI boundary:** a same-origin serverless endpoint holds the provider key in
  platform-managed environment variables. It accepts a size-limited validated
  aggregate diagnostic only and returns validated JSON; it never accepts a raw
  CSV upload.
- **Abuse and cost controls:** enable platform rate limiting/WAF before public
  release, cap request size and output tokens, and keep provider spend limits
  enabled. Exact controls and configuration evidence are a pre-deployment
  gate, not assumptions.
- **Operational proof:** retain a public URL, a clean-browser smoke-test
  screenshot, endpoint health result, repository commit, and release-time
  SHA-256 checksums for attached deliverables. Recheck the URL during the
  judging window.

Vercel account creation, provider-key storage, spend settings, and public
release are external actions requiring explicit human approval. Until that
approval, the service remains a local implementation target rather than a
deployed service.

## Inputs and evidence

- Official event page: `https://event.wanted.co.kr/ai-championship/2026`
  (accessed 2026-09-04). It requires a deployed, working service link plus a
  problem statement, AI-use description, and tools used.
- Existing related product: `products/01-data-cleaning-toolkit/`.
- Data handling baseline: `docs/security.md` and `AGENTS.md`.

## Acceptance criteria

- [x] A real, bounded user problem and target user are stated.
- [x] A minimum user flow and explicit non-goals are stated.
- [x] AI receives no raw CSV data by default and has a schema-validated role.
- [x] Hosting, secret handling, abuse controls, and release evidence are
  specified without claiming a deployment.
- [x] Implement synthetic order-data profiling, KPI-risk detection, and a
  reproducible aggregate diagnostic matrix.
- [x] Implement and test the aggregate-only agent input, policy-question, and
  order-import data-contract response schemas with synthetic fixtures.
- [x] Implement a local browser UI skeleton that profiles CSV data locally,
  exposes policy questions, and downloads review artifacts without a network
  request or source-data transmission.
- [x] Complete an approved deployment and independent access check.

## Risk and authority

- Risk level: MEDIUM.
- External action required: YES. Hosting/provider accounts, credentials,
  spending configuration, public deployment, Wanted registration, and final
  submission each require explicit human approval.
- Sensitive-data handling: synthetic fixtures only during development; do not
  log, persist, or transmit raw CSV content in the planned service.

## Forbidden

- Do not add a provider key or any credential to the repository, browser
  bundle, diagnostic report, or test fixture.
- Do not present local tests, a mock endpoint, or a planned URL as a deployed
  service.
- Do not use real customer, employment, or personal data as a fixture.

## Completion record

- Files changed: this task record; `docs/wanted-a2-schemalens-decision.md`;
  `competitions/wanted-ai-championship-2026/` local MVP, experiment harness,
  static deployment configuration, and submission notes; and
  `scripts/verify.ps1`.
- Verification command and result: focused experiment tests -> 4 passed;
  `order_data_experiments.py --rows 10000 --variants 25` -> 200 cases,
  2,000,000 synthetic rows, all expected decisions matched (7.434s);
  `scripts/harness_check.ps1` -> passed; `scripts/verify.ps1` -> passed
  (40 test files).
- Evidence produced: official requirement extraction, product/deployment
  decision, and reproducible synthetic order-data experiment matrix.
- Deployment evidence: https://wanted-ai-championship-2026.vercel.app/ was
  opened in an independent browser on 2026-09-05; the landing page and local
  CSV controls rendered normally.
- Remaining risks: the static MVP has no runtime AI call, so its submission
  disclosure must not claim one. Final event-form fields and public URL must be
  rechecked immediately before submission.
- Confidence: HIGH for the static MVP and public availability; LOW for
  AI-utilization competitiveness without an approved runtime model boundary.
