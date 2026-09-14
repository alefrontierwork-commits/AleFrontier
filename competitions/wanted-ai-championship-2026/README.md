# SchemaLens AI — local MVP and synthetic experiments

This is the evidence harness for SchemaLens AI for Order Exports. It generates
only project-owned synthetic order records and measures whether the local
diagnostic routes each controlled risk pattern to `READY`, `REVIEW`, or
`BLOCK`.

## Coverage

- duplicate OrderIDs;
- cancelled-order policy gaps;
- mixed date formats;
- negative quantities;
- zero prices;
- missing OrderIDs; and
- a combined-risk case.

The default matrix runs 200 cases and profiles 2,000,000 synthetic rows. It
retains only aggregate results in its JSON output. The future AI adapter may
receive only `build_agent_input` output; it must never receive order rows.

`contracts.py` validates the versioned aggregate input, policy-question
response, policy answers, and final order-import contract without a provider
dependency.

## Local browser MVP

`public/index.html` provides the service-screen skeleton. It profiles an order
CSV locally, displays the aggregate decision before any future AI step,
collects policy answers, and downloads JSON diagnostic and contract artifacts.
It makes no network request and performs no CSV correction. See
`DEPLOYMENT.md` for the explicit approval gates before any Vercel release.
For the free static submission path and paste-ready disclosure, see
`SUBMISSION_NOTES.md`. The visible AI-use disclosure and its precise runtime
boundary are recorded in `AI_USE_RECORD.md`.

The profiling logic itself lives in `public/lib.js` (pure functions, no DOM
access) and is imported by `public/app.js`, which only wires it to the page.
This lets the exact code that ships in the browser be covered by a Node test
suite instead of only by the separate Python reimplementation below.

```powershell
& .\phi-worker\.venv\Scripts\python.exe .\competitions\wanted-ai-championship-2026\order_data_experiments.py --output .\.test-tmp\wanted-a2\matrix.json
node --test .\competitions\wanted-ai-championship-2026\public\lib.test.mjs
```
