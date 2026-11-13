# TASK: Blog goals by horizon (2026-11-12)

## Goal

Record the user's short, medium, and long-term blog goals with measurable evidence and the clarified weekly and revenue scopes.

## Scope

- In scope: Local operating model and current status.
- Out of scope: Publishing posts, changing external calendars, applying to ambassador programs, or claiming revenue achieved.

## Inputs and evidence

- User goals and clarifications in this chat: one project weekly per specialist blog; monthly 3 million KRW short-term target and monthly 5 million KRW medium-term target across all operating blogs.
- `docs/blog-channel-operating-model.md`.

## Acceptance criteria

- [x] Each time horizon and its evidence are stated.
- [x] Weekly project scope and aggregate monthly revenue targets are explicit.
- [x] Ambassador selection and retention are represented as future, conditional outcomes.
- [x] Repository verification passes in the required order.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: No revenue account credentials or customer data.

## Forbidden

- Do not state that revenue or ambassador status has been achieved.
- Do not publish or submit an application as part of this documentation change.

## Completion record

- Files changed: `docs/blog-channel-operating-model.md`, `PROJECT_STATUS.md`, this task record, and `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Verification command and result: `scripts/harness_check.ps1` exit 0; `scripts/verify.ps1` exit 0 (301 passed, 18 passed and 1 deselected, 1 passed; product gate passed).
- Evidence produced: Current goal table and verification events in `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Remaining risks: Actual baseline revenue, start dates, and program criteria are not yet established.
- Confidence: HIGH for the recorded user goals; outcomes remain future targets.
