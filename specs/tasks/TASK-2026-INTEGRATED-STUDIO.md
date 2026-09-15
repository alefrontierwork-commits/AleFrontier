# TASK-2026-INTEGRATED-STUDIO: Local integrated tools

## Goal

Provide one local desktop workspace for data cleaning, manual automation, blog draft checking, and durable job history. Embed it in the existing Control Center and provide a standalone launcher.

## Scope

- In scope: CSV/XLSX input, explicit conservative cleaning, aggregate QA report, isolated delivery ZIP, aggregate-only blog draft, existing platform validator, local settings/history, synthetic regression tests.
- Out of scope: live customer sources, scheduled unattended execution, WordPress installation/publication, AI generation calls, customer edition installer/licensing.

## Inputs and evidence

- Existing Control Center Tkinter shell and blog platform validator.
- Existing product synthetic CSV; independently constructed synthetic test fixtures.
- docs/security.md and ale-data-quality skill.

## Acceptance criteria

- [x] Standalone and embedded workspace expose data, automation, blog, history, settings.
- [x] Original bytes preserved; malformed tables rejected; transformation counts verified.
- [x] Pipeline produces cleaned CSV, report, review-required draft and isolated ZIP.
- [x] Saved/reopened drafts use the existing validator; failures and review verdicts visible in history.
- [x] GUI smoke and synthetic edge-case tests pass.
- [x] scripts/harness_check.ps1 followed by scripts/verify.ps1 pass without skipped verification.

## Risk and authority

- Risk level: MEDIUM (local arbitrary input, filesystem outputs).
- External action required: NO.
- Sensitive-data handling: no network calls; audit history contains job IDs/status and generic errors, no rows, titles or input paths. Output files stay local and are explicitly selected for use.

## Forbidden

- Do not overwrite source files or infer ambiguous dates/currencies.
- Do not load credentials or upload data.
- Do not describe a generated outline as a validated finished article.

## Completion record

- Files changed: `phi-worker/studio_core.py`, `phi-worker/studio_app.py`, `phi-worker/test_studio.py`, `phi-worker/control_center_gui.py`, `run_studio.vbs`, `.gitignore`, `docs/integrated-studio.md`, this specification, additive project status and event records.
- Verification command and result:
  - `phi-worker/.venv/Scripts/python.exe -m pytest -q phi-worker/test_studio.py -p no:cacheprovider --basetemp .test-tmp/studio-focused-approved-01`: **19 passed in 2.38s**. Initial sandbox run failed due to Windows temporary-directory access; approved rerun passed.
  - `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/harness_check.ps1`: **10 required artifacts and policy links verified**.
  - With `ALEFRONTIER_RUN_PC_QWEN_SMOKE=1`, `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verify.ps1`: **199 passed, 0 skipped in 62.45s**, across 42 test files, including local Qwen and all new Studio tests.
  - `git diff --check -- .gitignore phi-worker/control_center_gui.py`: no whitespace errors.
  - `run_studio.vbs` started a live Python window titled `AleFrontier Studio · 통합 도구` (observed PID 28592). Application left open for the user.
- Evidence produced: synthetic parser/export/ZIP/history tests; actual Tk event-loop pipeline and blog-save tests; embedded navigation retains editor; standalone launcher window observed. Metadata-only events are in `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Independent data check: synthetic 4-row fixture yields 2 retained rows after one blank and one identical duplicate are removed; one whitespace cell changed and one required-value gap retained. Original bytes and CSV rows match expectations. No real customer data used. Aggregate reports deliberately omit representative raw values and inferred semantic types.
- Remaining risks: generic data rules do not validate business semantics; Excel display formatting is not retained; protective apostrophes affect exported text including negative-looking values. Forced shutdown can leave RUNNING jobs/partial files. WordPress connection, unattended scheduling and customer installer remain subsequent stages. Existing product files unchanged.
- Confidence: HIGH for implemented local scope; external publishing and customer deployment are unverified and out of scope.
