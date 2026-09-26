# TASK-2026-BLOG-REVIEW-PREFERENCES

## Goal

Apply the existing blog generator rules to future blog revision and review requests, as requested by the user on 2026-09-17.

## Scope

- In scope: persistent repository instructions referencing the current generator sources.
- Out of scope: generator code changes, article rewrites, publication.

## Inputs and evidence

- User request; `phi-worker/blog_generator_app/tone_guide.py`, `content_strategy.py`, `rule_checks.py`.

## Acceptance criteria

- AGENTS.md directs future reviews to the generator's tone, platform, language, level, revision and validation rules.
- Explicit user scope takes priority; preserve factual dates and verify changing information.
- `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: LOW.
- External action required: NO.
- User explicitly requested this persistent preference; no sensitive data involved.

## Completion record

- Files changed: AGENTS.md; this task record; event log.
- Verification: `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed (10 required artifacts). `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` failed after 32 passing JavaScript tests: `delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx`. Overall verification remains incomplete; the unrelated product files were not changed by this task.
- Remaining risks: automated article checks cover only part of the writing rules; future reviews must also inspect untested criteria.
