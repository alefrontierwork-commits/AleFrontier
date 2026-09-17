# TASK-EVIDENCEFIT-VERCEL: Separate EvidenceFit deployment

## Goal
Prepare and deploy EvidenceFit as a separate Vercel project without changing SchemaLens.

## Scope
- EvidenceFit Next.js runtime and dedicated Vercel project.
- No SchemaLens edits, billing activation, or secret disclosure.

## Inputs and evidence
- User explicitly approved separate creation.
- EvidenceFit is currently a Vinext/Cloudflare project; API imports cloudflare:workers.

## Acceptance criteria
- [x] Next.js build and analysis tests pass.
- [x] Separate Vercel project/deployment verified by receipt.
- [x] scripts/harness_check.ps1 followed by scripts/verify.ps1 passes (255 tests).

## Risk and authority
- Risk level: HIGH (hosting/runtime migration).
- External action required: YES; separate project/deployment authorized by user.
- No paid settings or secret extraction. Missing credentials block external steps only.
- Stop on build failure or wrong target. Leave old deployments untouched for recovery.

## Forbidden
- Do not overwrite SchemaLens or publish credentials.
- Do not bypass verification or claim mocked Gemini calls are live evidence.

## Completion record
- Files changed: EvidenceFit package/lock, Next.js server route, PostCSS, Vercel configuration, origin validation/test, setup and decision records.
- Verification: Next.js 16.3.5 build/typecheck passed; 23 source/AI tests passed; npm audit reports zero vulnerabilities.
- Local production HTTP: homepage 200 with EvidenceFit title; missing-key POST 503; missing-consent POST 400; foreign-origin POST 403.
- Actual migration defect: Next internal request hostname caused legitimate POST to fail 403. HTTP Host comparison fixes it; regression reproduces before and passes after.
- Vercel CLI authenticated after user approved device login. Non-ASCII OS hostname breaks CLI OAuth headers; a process-local ASCII hostname workaround was used without renaming the computer or editing installed CLI files.
- Created alefrontier/evidencefit (prj_YQDO8CflqlLNYVX1vTShh9t3YLpv). Deployment dpl_EiKaQgKk9F8tVKL4Mt96TRyvKUky is READY at https://evidencefit.vercel.app. Vercel assigned the first deployment to production automatically, despite no --prod flag.
- Live HTTP: homepage 200 with EvidenceFit, no SchemaLens; no key 503; no consent 400; foreign origin 403. Cloud Next.js build/typecheck passed.
- CLI link generated ignored .env.local with deployment authentication metadata; contents are not logged and .env* is explicitly excluded from uploads.
- User registered GEMINI_API_KEY as Secret in Production and Preview. Values were not extracted. Three bounded synthetic Preview requests reached provider rejection (HTTP 400); successful inference is not verified. Invalid/expired-key allowlist did not match, so the key is NOT proven invalid.
- Latest diagnostic Preview dpl_3aizryBmbhAhPndRADX8nwDRWn5s is READY. Static error categories reveal no provider body, credentials or applicant data. No diagnostic logs or temporary endpoint were added.
- CLI curl automatically provisioned a deployment-protection bypass token for authenticated preview access. Token value was not printed or copied. Production alias remains on the original keyless deployment; SchemaLens and Sites unchanged.
- Resolved request boundary: same key/model/input succeeds when responseJsonSchema is omitted. Exact rejected schema subfeature is unknown. JSON MIME mode plus unchanged strict local contract/source validation is used; no automatic fallback.
- Clean Preview dpl_7bLktkwNkdRZ48NyTfgFVXkr4N9k READY at https://evidencefit-43bbuomqt-alefrontier.vercel.app. Temporary diagnostic output and unused provider-schema object removed.
- Live evidence: collaboration sample returns source-backed 근거 있음; negative collaboration/presentation sample returns 확인 필요 with exact negative quotations and follow-up questions, not positive claims.
- Verification: 24 Node tests passed; Vercel cloud build/typecheck passed; harness_check.ps1 passed; verify.ps1 255 passed; git diff --check passed.
- Remaining risks: final production deployment/access-usage safeguards and browser end-to-end confirmation. Production alias remains on original keyless deployment. Two successful synthetic examples are not a general model-quality guarantee.
- The entries above are chronological migration/Preview history; the current production status is recorded below and supersedes earlier keyless/pending statements.

## Production acceptance — 2026-09-17

User authorized the production deployment and ordered checks. No contest submission, billing activation, secret extraction, or SchemaLens modification was performed.

### Deployment and executable verification

- Production deployment `dpl_CW4UcyrMCKHEVrEk7mPo4vrTDq9r` is READY. Receipt: https://vercel.com/alefrontier/evidencefit/CW4UcyrMCKHEVrEk7mPo4vrTDq9r
- Deployment URL: https://evidencefit-is6dy5603-alefrontier.vercel.app ; production alias: https://evidencefit.vercel.app
- Cloud Next.js build and TypeScript checks passed. `scripts/harness_check.ps1` passed, followed by `scripts/verify.ps1`: 236 + 18 + 1 = 255 passed.
- Anonymous production POST with synthetic collaboration experience returned HTTP 200, schemaVersion 1.0, exact source quotation and `근거 있음`. No cookies, deployment bypass credentials or API key were provided by the caller.

### Actual browser checks

- Empty inputs blocked; missing Gemini consent blocked; analysis disables duplicate submission and input edits.
- First two-requirement analysis showed the sanitized `AI 서비스에 연결하지 못했습니다` error. A manual retry with identical input succeeded. The exact upstream status/cause was not recorded; do not claim this intermittent failure is fixed or that the key is invalid.
- Successful two-requirement result matched SQL analysis and designer collaboration to exact input quotations.
- Replacing a quotation with absent `매출을 30% 개선했습니다.` was rejected on confirmation. Restoring the actual quotation allowed confirmation.
- Confirmed two rows produced only original experience text grouped by requirement. Unconfirmed rows cannot initially generate a draft.
- Copy button displayed `초안을 복사했습니다.`. End-to-end clipboard payload verification is INCOMPLETE: browser automation's virtual clipboard was empty and paste was blocked by the tool, not by an observed app error.
- Editing a confirmed quote reset that row's confirmation and hid the prior draft. Returning to inputs preserved original inputs. Reanalysis reset confirmations to zero.
- Cancel returned to enabled inputs with a cancellation notice; subsequent analysis succeeded.
- Negative collaboration/presentation input returned two `근거 부족` items with exact negative quotations and follow-up questions; no positive evidence or draft was produced. Earlier Preview classified a similar sample `확인 필요`: category consistency is not guaranteed, though neither case asserted positive experience.
- 390 x 844 viewport: input, review and draft screens were readable; measured document width 375 <= viewport 390. This is browser responsive testing, not physical-device certification. Viewport override reset afterward.
- Refresh cleared both inputs and consent, as documented. Production homepage left open without synthetic applicant data.

### Public access and security checks

- Anonymous homepage HTTP 200. Loaded homepage and seven public JS resources contained no Google API-key pattern; this limited pattern scan is not a comprehensive security audit.
- Anonymous POST without consent returned HTTP 400; foreign Origin returned HTTP 403.
- Source enforces input/body/output sizes, timeout, exact quotation contract and two concurrent requests per server instance. That is NOT an account-wide quota, authentication, or robust abuse prevention; Origin can be supplied by a non-browser client.
- Google billing/free-quota settings and Vercel platform-wide rate-limit policy remain unverified. No changes to paid settings or access policy were authorized or made.

### Submission consistency and remaining gates

- Current service is EvidenceFit: job requirements vs applicant experience; SchemaLens/order CSV analysis is unrelated.
- Implemented production stack: Next.js, React, Gemini and Vercel. Codex was used in development; do not describe Codex as the runtime inference provider. Only select ChatGPT separately if actually used in the user's production workflow.
- Accurate problem statement: `채용공고의 요구사항에 맞는 경험을 찾고 부족한 설명을 보완할 수 있도록, 공고와 경험의 연결 근거를 정리하는 데 초점을 두고 만들었습니다.`
- Accurate AI description: `제미나이가 채용공고의 요구사항을 추출하고 입력한 경험에서 관련 원문과 연결 이유, 보완 질문을 제안합니다. 프로그램은 인용문이 입력 원문에 실제로 있는지 검사하고, 사용자가 연결과 판정을 검토·수정한 뒤 확정하도록 했습니다. 지원서 초안은 사용자가 확인한 ‘근거 있음’ 항목의 경험 원문만 요구사항별로 묶습니다. AI의 판단이나 합격 가능성을 보장하지 않습니다.`
- Service link: https://evidencefit.vercel.app
- Latest user-provided submission screenshots show empty representative-image, service-link and screenshot fields. Their current form state and final image uploads have NOT been checked. Do not infer submission completion.
- Before unconditional submit-ready sign-off: review intermittent provider failure risk, confirm free usage/abuse safeguards, verify copy/paste in the user's ordinary browser, and finish actual representative image/screenshots/form consistency. Core flow worked in the observed tests; final submission approval remains withheld.

## Zero-cost prerequisite mitigation — 2026-09-17

- User required no incremental development/maintenance cost for a noncommercial hackathon and explicitly approved temporary production AI blocking.
- Default-off gate added at `analyze` before provider fetch. API key presence alone no longer enables calls. Only server configuration boolean true enables inference; route maps exact EVIDENCEFIT_AI_ENABLED=true. Client input cannot enable it.
- Server page passes only the enable boolean to the existing client UI, now in app/evidencefit.tsx. Disabled UI displays a pause notice and disables analysis. No unrelated feature, dependency, or SchemaLens change.
- Mock regression failed before the fix and passed afterward. 25 source/service tests passed. No live Gemini inference was performed in this turn.
- Initial local build failed with EPERM .next/trace. Explicitly permitted retry passed compilation and TypeScript. Mandatory harness then full verify passed: 236 + 18 + 1 = 255 tests. git diff --check passed.
- Production receipt: dpl_7MwuqJeREj9kCLVvxwNrfHyVsrAk READY; https://evidencefit-7fjqpud4d-alefrontier.vercel.app ; alias https://evidencefit.vercel.app . Build and runtime opt-in explicitly false.
- Post-deploy HTTP: homepage 200 with pause marker, then API 503 with expected pause text. Only the new paused deployment was tested, after confirming its homepage marker.
- MITIGATION, not a guarantee of zero total account cost: prior deployment URLs, other applications using the key, in-flight earlier requests, existing subscriptions/charges and platform billing are outside this gate. Old deployments were not deleted and keys were not revoked.
- User asked how to inspect billing: directed to AI Studio project Plan/Tier and billing association, with API-key/payment details hidden; do not click upgrade/setup billing/top-up.
- Next prerequisite is user-provided free-tier/billing status. No paid setting, automatic top-up, new paid dependency or final submission authorized. Do not reenable inference until verified and approved. Connection root cause, ordinary-browser clipboard payload, submission assets and final form remain open; this turn does not claim all four items repaired.

## Free-tier reactivation request — 2026-09-17

- User supplied an AI Studio screenshot showing Default Gemini Project as 무료 등급 and 결제 설정, then explicitly requested AI reactivation and a live check. Reenable only the existing EvidenceFit deployment opt-in, not billing or automatic top-up.
- Screenshot establishes the displayed project's free tier; encrypted Vercel key-to-project equality has not been independently inspected. The user identifies this as their free version. Do not claim account-wide zero-cost certification or extract secrets to compare.
- Existing request limits, strict source validation and default-off safety switch remain unchanged. The same source will be deployed with build/runtime EVIDENCEFIT_AI_ENABLED=true. Rollback target for a failed activation is the paused deployment dpl_7MwuqJeREj9kCLVvxwNrfHyVsrAk.
- Bounded synthetic live checks only; do not stress quota or enable paid services. Existing intermittent upstream failure and final contest submission gates remain separate.
- Reactivation completed: dpl_4YEkKMfb45sVt61w4Vx2Goqrgtko READY at https://evidencefit-3qjvootsh-alefrontier.vercel.app, aliased to https://evidencefit.vercel.app. Build/runtime EVIDENCEFIT_AI_ENABLED=true; key, model and billing settings unchanged.
- Verification: 25 mock/source tests, mandatory harness and 255 repository tests passed; cloud build/typecheck passed. Anonymous homepage HTTP 200 contains enabled AI button and no pause marker. Two bounded real API requests returned HTTP 200: positive collaboration -> 근거 있음 with exact quotation; explicit no-collaboration -> 확인 필요 with exact negative quotation and follow-up questions. Script assertions passed for source containment and expected non-positive handling. No automatic retry or load test.
- This verifies current inference function, not account-wide billing status, universal semantic correctness, clipboard payload, or contest submission readiness.
