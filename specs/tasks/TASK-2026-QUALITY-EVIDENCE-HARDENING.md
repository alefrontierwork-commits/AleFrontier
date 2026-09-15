# TASK-2026-QUALITY-EVIDENCE-HARDENING: Product-pilot review evidence

## Goal

Address the actionable Claude first-review gaps with local, machine-checkable product artifact, environment, command-scope, and source-revision evidence.

## Scope

- Add evidence fields only to future bounded product-pilot executions.
- Do not alter existing pilot evidence, mark quality complete, or send anything externally.

## Acceptance criteria

- [x] Build evidence includes hashes for shipped product files.
- [x] Build and verify evidence include provenance and each command's assertion.
- [x] Build regenerates the workbook and buyer ZIP before validation.
- [x] Product validation compares buyer-ZIP entries byte-for-byte with current source files.
- [x] Build executes formula/App-Script parity and Apps-Script behavior checks.
- [x] Verify evidence retains each executed pytest suite summary and skipped count.
- [x] Focused and repository verification pass.

## Risk and authority

- Risk level: LOW for local evidence shape.
- External action required: NO.
- Sensitive-data handling: no customer data or credentials are included.

## Completion record

- Focused checks: product regeneration/package/parity commands passed; pilot and two-stage review tests: 12 passed.
- Full verification: `scripts/harness_check.ps1` passed; `scripts/verify.ps1` passed with Qwen smoke enabled: 230 passed, then 18 passed/1 deselected, then 1 passed; no skipped tests.
- Next: execute a new bounded product pilot so this strengthened command contract is captured in review evidence.
