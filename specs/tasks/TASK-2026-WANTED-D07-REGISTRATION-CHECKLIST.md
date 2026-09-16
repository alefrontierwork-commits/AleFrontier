# TASK-2026-WANTED-D07: Wanted AI Championship registration checklist

## Goal

Create an evidence-backed registration checklist for the Wanted AI Championship 2026 before the registration deadline.

## Scope

- In scope: Confirm official eligibility, team requirements, deadlines, and required registration steps; record the checklist in the linked Notion schedule item.
- Out of scope: Selecting a team, submitting a registration form, or submitting the competition assignment.

## Inputs and evidence

- Linked schedule item: https://app.notion.com/p/3d6ae940862481439179eb66fecac91b
- Official source: https://static.wanted.co.kr/ai-championship/2026/landing.html

## Acceptance criteria

- [x] Checklist covers eligibility, individual/team choice, team size, invitation deadline, and registration deadline.
- [x] Checklist identifies the official source and distinguishes registration from assignment submission.
- [x] The linked Notion schedule item contains the completed checklist and is marked complete.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO; an actual registration submission requires human approval.
- Sensitive-data handling: Do not record personal contact or account details.

## Forbidden

- Do not submit a registration form or invite team members.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: This task record; `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Verification command and result: `scripts/harness_check.ps1` passed (10 required artifacts and policy links); `scripts/verify.ps1` passed (179 passed, 1 skipped).
- Evidence produced: Official Wanted AI Championship 2026 landing page; updated linked Notion page.
- Remaining risks: Actual applicant eligibility, team choice, and account information must be confirmed by the user before submission.
- Confidence: HIGH
