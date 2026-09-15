# TASK-2026-SHARED-TEAM-CONTROL: Shared team status and instruction intake

## Goal

Show the seven-team orchestration ledger in the Control Center and let an operator register a bounded internal work contract without executing it.

## Scope

- Read the existing local `.orchestration` ledger, show team and step state, and create an explicit contract through the existing coordinator.
- No task claims, model calls, scheduled execution, Notion/Gmail delivery, customer data, external actions, or automation-state changes.

## Acceptance criteria

- All seven teams and their workflow ownership are visible, including empty teams.
- A registered contract requires a stable key, workflow, source reference, and authority reference, and cannot replace an existing contract.
- The Control Center reads the same PC ledger when accessed through the PC or a connected remote Codex host.
- Harness and repository verification pass.

## Risk and authority

MEDIUM: local work-ledger state only. The user authorized sequential automation preparation. A registered contract remains PENDING; execution remains controlled by the existing Kill Switch and step claims.

## Completion record

- Changed: `phi-worker/orchestration_dashboard.py`, `phi-worker/control_center_gui.py`, `phi-worker/test_orchestration_dashboard.py`, and this task specification.
- Focused regression: orchestration, dashboard, and Control Center GUI tests passed: 35 passed in 1.43s. The first sandbox run hit the known temporary-directory `WinError 5`; the approved rerun passed.
- `scripts/harness_check.ps1`: passed, 10 required artifacts and policy links.
- `scripts/verify.ps1` with the installed local Qwen smoke enabled: passed, 245 passed / 0 skipped in 39.44s.
- The new Control Center page reads the PC `.orchestration` ledger, exposes seven-team and per-step state, and registers only PENDING internal contracts. It does not execute, claim, schedule, deliver, or alter the Kill Switch.
- Remaining work: connect the existing morning schedule and reporting adapters only after an actual bounded pilot completes under the existing quality gate.
- Confidence: HIGH for local status/intake behavior; remote-device access depends on the PC Codex host connection remaining available.
