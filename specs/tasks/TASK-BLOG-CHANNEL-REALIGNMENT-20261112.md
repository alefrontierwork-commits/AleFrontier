# TASK: Blog channel realignment (2026-11-12)

## Goal

Record the user's new channel assignments as the current local planning rule and distinguish previous roadmaps from current publication plans.

## Scope

- In scope: Current operating model, status, decision index, and historical roadmap notice.
- Out of scope: Publishing, editing existing posts, changing connected accounts, and rescheduling posts.

## Inputs and evidence

- User's channel assignment in this chat on 2026-11-12.
- Shared planning conversation: https://chatgpt.com/share/6af53c2f-b108-83ee-a994-1601ce186341
- Existing `docs/blog-channel-operating-model.md` and `docs/blog-year2-weekly-roadmap.md`.

## Acceptance criteria

- [x] Naver remains unchanged.
- [x] Tistory alone focuses on Anthropic and Claude.
- [x] Blogspot 1 is Unity, 2 NVIDIA, 3 AWS, and 4 Unreal.
- [x] User-provided URLs/admin IDs are recorded without assuming unpublished public URLs.
- [x] The older roadmap is identified as historical for changed channels.
- [x] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass in order.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: No customer data or credentials.

## Forbidden

- Do not publish, update external editorial calendars, or modify historical posts.
- Do not infer blog URLs from old channel labels.

## Completion record

- Files changed: `docs/blog-channel-operating-model.md`, `docs/blog-year2-weekly-roadmap.md`, `docs/decisions.md`, `PROJECT_STATUS.md`, this task record, and `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Verification command and result: `scripts/harness_check.ps1` exit 0; initial sandbox `scripts/verify.ps1` stopped after 9 Python errors; host rerun exit 0 (301 passed, 18 passed and 1 deselected, 1 passed; product gate passed).
- Evidence produced: The current channel table, historical roadmap notice, and verification events in `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- Remaining risks: Personal Naver URL and Blogspot 2 NVIDIA/Blogspot 4 Unreal public URLs remain unconfirmed. Earlier channel numbering was superseded by the user's correction.
- Confidence: HIGH for the user-provided channel mapping; public availability of several URLs is unverified.
