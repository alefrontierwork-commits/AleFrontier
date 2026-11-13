# TASK: Two-week specialist blog operating plan

## Goal

Set a concrete, verifiable two-week plan for the five specialist blogs for 2026-11-16 through 2026-11-29.

## Scope

- In scope: Local editorial plan, project topics, evidence requirements, publishing candidates, and measurement rules.
- Out of scope: Writing/publishing the 10 posts, starting paid API or AWS resources, changing external calendars, and claiming revenue.

## Inputs and evidence

- User goals and date choice in this chat.
- `docs/blog-channel-operating-model.md`, existing local draft inventory, and official technical documentation linked in the plan.

## Acceptance criteria

- [x] Five specialist channels each have one project in each of two weeks.
- [x] Each project names a testable artifact and distinguishes local from live verification.
- [x] Publishing, cost, hardware, and address gates are stated.
- [x] Naver/WordPress retain their existing scope; the monthly revenue target is not presented as two-week income.
- [x] First two weeks require zero new spending: no metered Claude API calls, AWS resources, paid assets, licenses, or domains.
- [x] `scripts/harness_check.ps1` then `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: LOW for planning; actual publication and paid service use require separate approval.
- External action required: NO for this task.
- Sensitive-data handling: Use synthetic inputs; no keys, customer data, or private analytics in public artifacts.

## Forbidden

- Do not label an unverified project as published or tested on a live service.
- Do not publish or deploy from this task.

## Completion record

- Files changed: `docs/blog-two-week-plan-20261116.md`, `docs/blog-channel-operating-model.md`, `PROJECT_STATUS.md`, this task record, and `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Verification command and result: `scripts/harness_check.ps1` exit 0; `scripts/verify.ps1` exit 0 (301 passed, 18 passed and 1 deselected, 1 passed; product gate passed).
- Evidence produced: Dated 12-project plan with official references and verification events in `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Remaining risks: Execution capacity, installed engine/GPU availability, NVIDIA/Unreal public URLs, and baseline analytics are not yet confirmed. Claude/AWS projects provide local validation only.
- Confidence: HIGH for the editorial plan; publication dates depend on execution and approval.
