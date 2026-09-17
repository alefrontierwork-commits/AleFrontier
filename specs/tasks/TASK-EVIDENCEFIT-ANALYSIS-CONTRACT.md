# EvidenceFit step 1: analysis contract

## Goal
Define and validate source-grounded AI proposal structure before provider integration.

## Scope
Types, boundary parser, documentation, tests. No API calls, UI migration, or deployment.

## Inputs and evidence
Existing manual review and agreed EvidenceFit requirement/experience matching design.

## Acceptance criteria
- Six fields per requirement and a versioned result.
- Evidence status does not assert ability absence or verified career history.
- Reject missing fields, fabricated quotes and contradictory states.
- Run focused tests, harness check and workspace verification.

## Risk and authority
Local-only module; no external transmission and no secrets accessed.

## Completion record
Implemented lib/analysis-contract.ts, lib/analysis-contract.test.mjs and ANALYSIS_CONTRACT.md.
Focused Node tests: 12 passed (8 new contract tests plus 4 existing tests).
Strict TypeScript check of analysis-contract.ts: passed.
scripts/harness_check.ps1 and git diff --check: passed.
scripts/verify.ps1: failed in existing Studio Tcl/Tk init.tcl environment; 236 non-Studio and 17 Studio tests passed; 1 Studio test failed; final isolated phase not executed.
Full workspace acceptance remains blocked. No live model call or UI integration claimed.
