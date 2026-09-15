# TASK-2026-RND-TEAM: Add R&D team

## Goal and scope

Add a seventh responsibility unit for applied prototypes, distinct from research evaluation and technical production. Update local routing, ownership regression and the active operating model. No calendar changes, live jobs, new schedules or external actions.

## Acceptance criteria

- New rnd contracts route to R&D with the existing quality gate.
- Research and technical ownership remains unchanged.
- Document prototype acceptance and handoff.
- Run scripts/harness_check.ps1 followed by scripts/verify.ps1 and record results.

## Risk and authority

LOW. User requested the additional team. Synthetic/local inputs only. No secrets or validation bypass.

## Completion record

- Changed: phi-worker/orchestration.py, phi-worker/test_orchestration.py, docs/six-team-operating-model.md and this task.
- scripts/harness_check.ps1: passed, 10 required artifacts and policy links.
- Initial scripts/verify.ps1: exit 1, sandbox PermissionError WinError 5 under .test-tmp; logged as failed.
- Approved scripts/verify.ps1 rerun with ALEFRONTIER_RUN_PC_QWEN_SMOKE=1: exit 0, 243 passed / 0 skipped in 45.65s. Includes new rnd ownership/quality-stage regression and existing team tests.
- Local registration and responsibilities verified. Calendar changes, real R&D jobs and unattended activation were not performed. Existing operational holds are not cleared by this test run.
- Confidence: HIGH for local routing addition; operational readiness is separate.
