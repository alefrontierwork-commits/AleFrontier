# SchemaLens AI deployment gate

The local MVP is in `public/` and can be served by any static HTTP server for
local review. It has no external AI call, provider SDK, credential, telemetry,
or upload endpoint. CSV contents are parsed in the browser and only downloaded
locally by the user. `vercel.json` deploys `public/` as a no-build static site;
it contains no provider configuration or serverless function.

## Deployment record

- Public URL: https://wanted-ai-championship-2026.vercel.app/
- Hosting: Vercel Hobby static deployment.
- Independent access check: 2026-09-05, landing page title, local CSV input,
  and intended-use selector rendered in a separate browser session.
- Scope: the deployed app has no runtime AI call, API key, serverless function,
  database, telemetry, or source-data upload.

## Free static submission path

The project uses Framework Preset `Other`, no build command, and `public` as
the output directory. This app does not require an AI-provider account, API
key, database, or paid infrastructure.

## AI adapter (added 2026-09-15)

`api/explain.js` is a same-origin Vercel serverless function. It accepts only
the object produced by `build_agent_input` (mirrored and re-validated in
`api/_validate.js`), rejects any extra field or raw CSV row, and calls the
**Google Gemini free tier** (`gemini-2.0-flash`) for a short risk explanation
only. It never sends source order rows. Run its self-check with
`node api/_validate.test.js`.

**Budget decision (2026-09-15, explicit):** this project must never incur
spend. The Gemini API key must come from a Google AI Studio / Cloud project
that has **no Cloud Billing account attached** — free-tier requests are
rejected once the daily quota is hit, not billed. Do not attach billing to
this project for any reason.

## Human approval gates before any public release

1. Approve the Vercel account/project, public URL, and region.
2. ~~Select an AI provider and model, then approve its budget and spend
   limits.~~ Done: Gemini free tier, `gemini-2.0-flash`, no-billing-account
   constraint (2026-09-15).
3. Issue the Gemini API key (Google AI Studio, no card required) and store it
   only as the Vercel project's `GEMINI_API_KEY` environment variable.
4. Configure and evidence request-size limits, output-token limits, rate
   limiting, and WAF controls. (`api/explain.js` already caps output tokens
   and rejects any payload outside the aggregate contract; Vercel/WAF-level
   controls are still open.)
5. Run a clean-browser smoke test and record the public URL, endpoint health,
   release commit, and deliverable SHA-256 checksums.

Until items 1, 3, 4 (platform-level), and 5 are approved and evidenced, this
is a local, un-deployed implementation. No planned configuration is evidence
of a public service.
