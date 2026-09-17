# Source-based drafting — accepted for current MVP

## Career fit and preparation — accepted 2026-09-17
Context: User requests desired-role intake, a fit summary before evidence review, and concise preparation actions. A screenshot question presupposed an experience; its original input is unavailable.
Evidence: Existing items validate exact quotations but free-form model questions can still contain unsupported presuppositions. Existing open tabs consume the 1.0 API.
Decision: One provider call with bounded preferences returns a strict 2.0 envelope containing existing analysis, cited role fit and aligned experience categories. Deterministic conditional/future-directed questions and maximum three preparation actions replace free-form follow-up wording in the new flow. Keep no-preference 1.0 responses for existing tabs. Keep summary an explicitly labelled initial-analysis snapshot.
Alternatives considered: A second AI call adds quota usage; hiring scores suggest unsupported certainty; inferring no experience merely from missing information is misleading.
Consequences: Categories and semantic relevance remain AI proposals. Preparation advice is intentionally short and templated; absence needs a source quotation, not merely missing text. No new dependency, billing change, retry or data storage.
Verification: Preference bounds, source citations, malformed envelopes, category consistency, no-presupposition wording, three-action cap, single-call routing and old source-only draft tests. Browser/live acceptance recorded in the task.
Revisit when: User requests deeper plans or all 1.0 clients are known to be retired. Rollback keeps the complete prior deployment, not mixed contracts.

## Context
AI matching proposes evidence, but application text must not fabricate history.
## Evidence
The existing analysis contract checks exact source quotations, not semantic truth of newly generated prose.
## Decision
Gemini performs requirement matching. Drafts deterministically assemble only user-confirmed source quotations under requirement headings.
## Alternatives considered
Free-form Gemini rewriting would require additional claim-level verification and could change facts.
## Consequences
Draft wording may need user editing; no invented transitions, roles, results or metrics are added by the app.
## Verification
Regression tests check confirmation gating, invalid citations and confirmation reset.
## Revisit when
The user requests rewriting and a claim-level validation approach is agreed.

# Default-off external AI — accepted 2026-09-17

## Context
User requires no incremental cost for a noncommercial hackathon. Provider billing status is unverified.
## Evidence
Previous production called Gemini whenever a key existed. Request size and per-instance concurrency limits do not enforce billing policy.
## Decision
Default to no external inference at the provider boundary. Only server-side EVIDENCEFIT_AI_ENABLED=true enables it. The page receives only the boolean and displays a pause notice. User approved temporary production blocking, not billing activation or final contest submission.
## Alternatives considered
Stopping developer tests alone leaves visitor calls possible. Removing keys from unrelated projects could break SchemaLens. A boolean labelled free does not verify a billing account; do not describe this gate as a zero-cost guarantee.
## Consequences
The main new deployment cannot perform live analysis until explicitly reenabled. Existing deployment URLs and preexisting charges remain outside this mitigation. Do not silently restore an older callable release as rollback.
## Verification
Mock regression reproduces the former default-open behavior, then verifies zero provider calls for missing/false/malformed enable flags even with an API key, including direct API requests and injected body flags. Enabled mock path retains existing tests. Production must show pause and return 503 before any provider call.
## Revisit when
Free tier and billing-disabled status are verified, residual old-deployment access is addressed, and the user approves reactivation.

# Separate Vercel project — accepted 2026-09-17

## Gemini request compatibility — 2026-09-17
Context: Live generateContent calls returned HTTP 400 INVALID_ARGUMENT with the submitted responseJsonSchema.
Evidence: Same key, model, synthetic job and experience succeeded after omitting only responseJsonSchema (Preview dpl_C4gHHpvrcvjopTYt9k81Kpve38y6). The precise rejected schema element remains unknown; this does not imply all Gemini structured output is unsupported.
Decision: Request application/json output and enforce the existing strict local analysis contract and source quotations before rendering.
Alternatives considered: Changing the user's key or model lacked evidence; removing local validation would admit fabricated or malformed results.
Consequences: The provider does not enforce the output schema. Invalid generated shape fails closed; users may need to retry. No automatic fallback or extra provider request was introduced.
Verification: Live collaboration comparison succeeded; strict contract tests retain fabricated-quote, malformed-output and status validation coverage.
Revisit when: A compatible provider schema is verified independently against the exact model/API combination.

## Context
The existing Vercel project serves SchemaLens, not EvidenceFit. User approved separate creation.
## Evidence
EvidenceFit previously used Vinext with cloudflare:workers; Vercel screenshot shows an unrelated order-export application.
## Decision
Use standard Next.js App Router and a Node.js API route in a separate evidencefit Vercel project. Preserve existing SchemaLens and old Sites deployment.
## Alternatives considered
Overwriting SchemaLens would replace a different product. Keeping Cloudflare-specific runtime would not match the requested host.
## Consequences
Server secrets must be configured separately. Legacy Vite configuration files are retained as history, but unused Cloudflare/Vinext dependencies were removed after npm audit reported vulnerable transitive packages. Restoring the old runtime requires its old manifest/lockfile from git. No billing changes or automatic key transfer.
## Verification
Next.js build, source-contract tests, local HTTP checks, repository checks and external deployment receipt are required. No live-AI success without an actual synthetic call.
## Revisit when
Deployment requires a different runtime or old Sites hosting is explicitly retired. Rollback means retain old deployments and withhold promotion of a failing Vercel preview.
