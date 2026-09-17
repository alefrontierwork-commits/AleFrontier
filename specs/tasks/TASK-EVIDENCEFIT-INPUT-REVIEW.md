# EvidenceFit input and evidence-review foundation

## Goal
Implement steps 1 and 2: separate inputs, validation, and source-grounded review rows.

## Scope
Local input/review foundation. Runtime AI and publication follow in subsequent steps.

## Inputs and evidence
Git_portfolio/wanted-application-check and submission brief.

## Acceptance criteria
- Separate inputs with whitespace and length validation.
- Preserve requirement and quote text; no invented evidence.
- Manual review labelled until AI integration.
- Build and behavior tests pass.
- scripts/harness_check.ps1 and scripts/verify.ps1 results recorded.

## Risk and authority
LOW. Inputs stay in browser memory. External deployment requires explicit approval.

## Completion record
Files: app/page.tsx, app/layout.tsx, lib/evidence.ts, lib/evidence.test.mjs.
Behavior tests: node --experimental-strip-types --test lib/evidence.test.mjs — 4 passed.
Production: npm run build — passed with approved temporary-file access.
Sites build helper failed resolving npm-cli.js; direct project build succeeded.
Harness: scripts/harness_check.ps1 — passed.
Workspace: scripts/verify.ps1 — failed in existing Studio Tcl/Tk init.tcl setup; 236 non-Studio and 17 Studio tests passed, 1 Studio test failed, final isolated phase not reached.
Full verification and runtime AI remain incomplete. No publication performed.
Local browser: HTTP 200, empty-input errors/focus, two requirement rows, valid quote confirmation, fabricated quote rejection confirmed. git diff --check passed.
