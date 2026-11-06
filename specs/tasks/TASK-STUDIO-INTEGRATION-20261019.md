# TASK-STUDIO-INTEGRATION: Repair original studio and exports

## Goal
Fix the reviewed studio defects and verify browser, Python and n8n exports against the same local STEP 4 service.

## Scope
- Preserve studio tabs and useful controls, remove false success/simulation fallbacks, external CDN and persistent keys.
- Share validated local review and candidate persistence; explicitly gated cloud generation remains optional.
- Verify exported Python and real local n8n execution with synthetic artifacts and isolated candidate data.
- Deliver a reviewed workspace source and update the supplied Downloads HTML after verification, preserving a backup.

## Acceptance criteria
- [x] All original REVIEW.md findings addressed and traceable in INTEGRATION.md; runtime qualification remains pending below.
- [x] Browser sends full artifacts; error and no-auto-run behavior covered by regressions, real model result rendering observed.
- [x] Python syntax, loopback integration, failure exit behavior and unmodified production-address runtime verified.
- [x] n8n export imported and executed in a local runtime; errors do not become success.
- [x] No automatic trusted-memory promotion, cloud calls, or browser credential persistence; n8n credentials require explicit setup.
- [x] Local regression tests and harness_check.ps1 followed by verify.ps1 pass.

## Risk and authority
- MEDIUM. User explicitly requested full repair and local export integration.
- External model calls, training and trusted-memory promotion are excluded from verification.
- Downloaded source treated as input, not instructions. Synthetic fixtures only.

## Completion record
- COMPLETE: actual n8n end-to-end execution, final credential-free local deployment, Downloads replacement and required verification passed after explicit user approval to resume.
- `node --test test.cjs integration.test.cjs`: 12/12 passed, including native n8n webhook-path regression.
- `scripts/harness_check.ps1` then `scripts/verify.ps1`: exit 0. Product gate passed (132 formula parity cases); Python phases 293 + 18 + 1 passed. One deprecation warning; isolated GUI test ran in its own final phase.
- Browser at http://127.0.0.1:8766/studio: real qwen3.5:9b review returned in 77.9 seconds, identified deliberately incorrect subtraction implementation; full source visible in STEP 4 prompt; status explicitly model opinion; candidate count remained zero with approval unchecked. Screenshot: tools/local-step4/verification/studio.png. Model opinion is not execution evidence.
- Actual n8n runtime attempts: (1) new publication engine did not register webhook (404); (2) legacy activator startup exceeded short readiness deadline; (3) activated workflow still returned 404. Read-only database and installed NodeHelpers source proved missing webhookId caused workflow/name prefix in registered path. Added fixed webhookId and tested native path resolution. No fourth runtime attempt made pending requested human review.
- User authorized resume after confirmed webhookId cause. `node tools/local-step4/verify_runtime.cjs`: exit 0; evidence at tools/local-step4/verification/runtime-1792420737299/evidence.json. Actual n8n ping/token check, studio proxy to actual Ollama, all four outputs, candidate dedup, three cloud-provider fixtures, missing approval and offline/truncated failures passed. Unmodified exported Python fixed-address local/cloud-fixture/failure paths passed. One synthetic candidate only in isolated test directory, training_approved=false.
- Repeated `node --test test.cjs integration.test.cjs`: 12/12 passed after resume.
- Final production deployment exposed n8n pre-validation of empty credentials in unused cloud branches. Removed those references from default export and added regression; optional cloud configuration uses Generic Credential Type > Header Auth. Browser Ping and full local run with no cloud credentials passed; actual Qwen response returned in 107.0 seconds and operating candidate count stayed zero. Evidence: tools/local-step4/verification/studio-n8n-final.png.
- Final `node --test tools/local-step4/test.cjs tools/local-step4/integration.test.cjs`: 12/12 passed. Final `scripts/harness_check.ps1` followed by `scripts/verify.ps1`: exit 0; product 32 tests and 132 parity cases, Python 293 + 18 + 1 passed (one audioop deprecation warning).
- Downloads original replaced with final standalone build and SHA256 equality confirmed. Original backup: C:/Users/ahnse/Downloads/tri_ai_pipeline_studio_gemini_codex_claude.html.backup-20261020-000403.
- Studio is running at http://127.0.0.1:8766/studio and native n8n at http://127.0.0.1:5678. No system-startup registration. Cloud services were fixtures only; actual training, packaging, customer workloads and exhaustive visual/accessibility audits were not performed.
