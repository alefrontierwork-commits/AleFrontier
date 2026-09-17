# TASK-EVIDENCEFIT-CAREER-GUIDANCE

## Goal
Ask for desired role and optional focus, show role fit and experience evidence separately, then up to three preparation actions before existing evidence review and drafts.

## Scope
- EvidenceFit only; no SchemaLens, payment, model or key changes.
- One Gemini call per analysis, existing free-use limits and kill switch preserved.
- Source-grounded role-fit proposal, no scores or hiring prediction.

## Inputs and evidence
- User requested minimal role questions, initial fit assessment and concise preparation direction, and approved tested deployment plus at most two synthetic live checks.
- User screenshot showed a question presupposing collaboration; original input was not supplied, so stale/contradictory input versus hallucinated question is not proven. New structured result replaces free-form follow-up display with conditional/future-directed wording.

## Acceptance criteria
- [x] Required role and optional focus; custom role supported; bounded inputs and explicit transmission consent.
- [x] Role fit and requirement evidence summaries separately displayed, with exact source quotes.
- [x] At most three preparation actions distinguish supported, under-described and explicitly absent experience.
- [x] Existing confirmation, edits, reanalysis and source-only drafts retained.
- [x] 35 focused tests, build/types, harness and full verification pass; browser checks and production receipt recorded.

## Risk and authority
- HIGH: updated production API/UI. User explicitly approved tested deployment and two bounded synthetic calls. No billing authority.
- Root response 2.0 for requests with preferences. Existing open tabs sending no preferences retain 1.0 contract; no persisted data migration. New UI validates 2.0 strictly.
- Failure stop: do not publish if build/tests fail; on live failure, diagnose within remaining bounded checks, otherwise preserve evidence and ask before further inference. Rollback is prior production dpl_4YEkKMfb45sVt61w4Vx2Goqrgtko (or paused release if cost risk).

## Forbidden
- No paid services, secrets in logs, made-up evidence, automatic retries, scores or contest submission.

## Completion record
- Implementation: career-guidance.ts/tests, ai-service.ts/tests, app/evidencefit.tsx, contract/decision docs.
- Focused tests: 35 passed. Local Next build/typecheck passed. harness_check.ps1 passed; verify.ps1 236 + 18 + 1 = 255 passed. git diff --check passed.
- Deployment: dpl_A9PSgrSi4LiKjNZz9Ehatx5kjXrF READY at https://evidencefit-o134ir7gs-alefrontier.vercel.app ; alias https://evidencefit.vercel.app . Cloud build/typecheck passed. Billing/key/model unchanged.
- Live browser case 1: desired data analyst/user behavior focus + matching SQL analysis job/experience -> 부합, three evidence-present items, maximum three emphasize-existing-experience actions. Confirmation enabled source-only draft. Replacing quote with absent 30% revenue claim reset confirmation, blocked confirmation and disabled draft.
- Live browser case 2: custom data analyst role + UX designer job + explicit no-design/no-collaboration experience -> 불일치, two non-positive items, two future-experience preparation actions and future-directed questions; no draft enabled. Exactly two live analyses, no retry.
- Browser validation: missing role blocked, custom-role input displayed, reanalysis preserved inputs and reset results, keyboard deletion cleared optional focus, refresh cleared all fields and consent. Empty focus is covered by contract tests; the second live case retained the earlier focus because automation fill-empty did not clear it, so do not claim an empty-focus live call.
- Mobile input checked at 390x844: visible controls readable, document width 375 <= viewport 390. Viewport reset and synthetic inputs cleared; production tab left open. New result layout inspected by DOM, not physical mobile-device testing.
- Limits: source presence is not semantic correctness; role fit and experience categories remain AI proposals. Summary/actions are explicitly initial-analysis snapshots; reanalysis refreshes them.
