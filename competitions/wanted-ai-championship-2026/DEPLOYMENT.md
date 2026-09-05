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

## Intended Vercel release shape

Configure this folder's `public/` directory as the static output. A future
same-origin serverless endpoint must accept only the object produced by
`build_agent_input` in `order_data_experiments.py`, validate it with
`contracts.validate_agent_input`, and validate every provider response before
the browser receives it. It must reject raw CSV uploads and fields outside the
aggregate contract.

## Human approval gates before any public release

1. Approve the Vercel account/project, public URL, and region.
2. Select an AI provider and model, then approve its budget and spend limits.
3. Store the provider key only as a platform-managed environment variable.
4. Configure and evidence request-size limits, output-token limits, rate
   limiting, and WAF controls.
5. Run a clean-browser smoke test and record the public URL, endpoint health,
   release commit, and deliverable SHA-256 checksums.

Until all five items are approved and evidenced, this is a local, un-deployed
implementation. No planned configuration is evidence of a public service.
