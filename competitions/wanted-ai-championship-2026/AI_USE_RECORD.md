# SchemaLens AI — AI use record

## What AI did

Codex assisted with implementation review, synthetic-fixture design, and
automated-test development for this prototype. Its output was reviewed against
the repository's data-handling and verification requirements before it was
accepted.

## What the live application does

The public static application uses browser-native JavaScript to parse a
selected CSV locally, calculate aggregate diagnostics, render the resulting
decision, collect operator policy answers, and create downloadable local JSON
artifacts. Those displayed diagnostics are deterministic program output, not a
runtime model response.

## Runtime AI boundary

CSV parsing and profiling still happen entirely in the browser with no network
request. A separate, user-initiated "Explain risk (AI)" action makes one
same-origin request to `api/explain.js`, a Vercel serverless function. That
function accepts only the validated aggregate `agent_input` contract (schema
version, purpose, column names, and the diagnostic counts/flags/decision) —
raw rows and identifying values are rejected before any provider call. It
forwards that payload to the Google Gemini free tier (`gemini-3.6-flash`) and
returns a length-capped explanation string after re-validating the response.

Provider selection (2026-09-15, explicit human approval): Google Gemini free
tier only, on a Google Cloud project with no Cloud Billing account attached,
so the adapter cannot incur spend — requests are rejected past the free quota
rather than billed. The key is stored only as the Vercel project's
`GEMINI_API_KEY` environment variable.

## Verification evidence

- The Python reimplementation used for the synthetic-fixture matrix (aggregate
  contract checks, decision logic) is covered by `test_order_data_experiments.py`.
- The actual browser profiler shipped in the deployed app lives in
  `public/lib.js` (imported by `public/app.js`) and is covered directly by
  `public/lib.test.mjs` (`node --test public/lib.test.mjs`), including the
  three exception states (empty input, no results, processing failure) and
  the CSV-quoting edge case.
- The application exposes this record in its visible UI so the submission
  disclosure matches its actual runtime behavior.
