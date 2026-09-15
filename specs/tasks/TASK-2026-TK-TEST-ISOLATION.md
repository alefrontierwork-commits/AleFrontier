# TASK-2026-TK-TEST-ISOLATION: Tk GUI test process isolation

## Goal

Run the Studio GUI test in a fresh Python process so Tcl/Tk interpreter state from an earlier GUI test cannot invalidate later GUI verification.

## Scope

- Split only the standard verification execution into non-Studio tests, Studio non-GUI-first tests, and the Studio GUI-first test.
- Preserve every existing test and fail the verification on any failed phase.

## Acceptance criteria

- [x] The two previously conflicting Studio GUI test paths run in separate Python processes.
- [x] All standard test phases pass.
- [x] No product or GUI application code changes are made.

## Risk and authority

- Risk level: LOW.
- External action required: NO.
- Sensitive-data handling: none.

## Completion record

- Changed: `scripts/verify.ps1`.
- Reproduction: Studio non-GUI-first tests: 18 passed, 1 deselected; isolated GUI test: 1 passed.
- Standard verification: non-Studio 230 passed in 33.51s; Studio non-GUI-first 18 passed, 1 deselected in 1.57s; isolated Studio GUI 1 passed in 0.93s.
- Confidence: HIGH.
