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

This version sends no network request for CSV processing and contains no AI
provider SDK, model key, serverless AI endpoint, telemetry, or upload path.
Any future runtime model integration may receive only the validated aggregate
diagnostic; raw rows and identifying values are excluded. Provider selection,
key storage, spend limits, rate limiting, and a release check require explicit
human approval before implementation.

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
