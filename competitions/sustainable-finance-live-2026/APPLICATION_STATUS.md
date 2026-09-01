# Sustainable Finance Live 2026 Hackathon — Application Status

**Checked:** 2026-08-31 (Asia/Seoul)
**Status:** SUBMITTED — organiser status update pending.

## 2026-09-01 status, official-channel, and bootcamp check

**Checked:** 2026-09-01 (Asia/Seoul) by reopening the public organiser pages.  This check does not access the applicant mailbox, enter personal data, or register for another event.

| Item | Official source and observed result | Status |
| --- | --- | --- |
| Hackathon participation | [Official hackathon page](https://www.sustainablefinance.live/hackathon) still states that applications are open, the programme runs 1 September–28 October 2026, and online completion is supported. The previous individual application receipt remains the only submission evidence; no organiser acceptance or rejection has been received in repository evidence. | SUBMITTED — organiser decision pending |
| Official updates | [Official hackathon key-dates page](https://www.sustainablefinance.live/hackathon-agenda) directs participants to the [Sustainable Finance Live LinkedIn page](https://www.linkedin.com/showcase/sustainable-finance-live/posts/?feedView=all) for updates. The official page also provides `events@finextra.com` for information and instructs individual entrants to contact the team with `SF Live Hackathon` in the subject when needed. | CONFIRMED |
| Kick-off webinar | [Official Finextra webinar page](https://www.finextra.com/event-info/622/investing-in-thriving-communities---preparing-for-the-sustainable-finance-live-hackathon) lists an online webinar on 1 September 2026 at 15:00 BST / 16:00 CEST / 10:00 EDT. Its registration form requires personal and work details; registration was not performed. | AVAILABLE — registration requires human approval |
| Hackathon bootcamp | The official key-dates page lists 16 October as the Hackathon Bootcamp. It does not publish a time, joining link, or detailed briefing. The public challenge page says the actor briefing will be shared at the bootcamp. | CONFIRMED date; joining details pending |
| Later milestones | The same official key-dates page lists 16–27 October for the hackathon, 20 October for the hybrid conference, 27 October 14:00–15:00 for submissions, and 28 October for pitches (10:00–12:00), judging (13:00–14:00), and awards (15:00–16:00). The page does not label the timezone for these milestones, so no Korea-time conversion is recorded. | CONFIRMED as published |

### Decisions and next action (2026-09-01)

- Keep the participation record as **SUBMITTED**, not accepted: an application receipt is not an organiser decision.
- Treat the public website, linked Finextra webinar page, LinkedIn page, and `events@finextra.com` as official channels. Do not treat search results, reposts, or third-party calendars as authoritative.
- Do not register for the webinar, send an individual-participant email, or add a calendar event without the applicant's explicit approval because each action transmits personal information or communicates externally.
- Use only public, synthetic, or organiser-provided authorised datasets during preparation; actual customer data remains out of scope.
- **Next action:** check the applicant-controlled mailbox and the official LinkedIn/agenda page for an acceptance message, bootcamp joining link, timezone, and actor briefing. If none is available by 2026-10-09, request organiser clarification only with explicit approval.

### Record re-open and verification result (2026-09-01)

- The updated record and its task specification were reopened after writing; the official links, submitted-versus-pending distinction, channel list, decisions, and next action are present.
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed: `10 required artifacts and policy links verified`.
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` did **not** complete successfully. It reached 100% of the discovered 39 test files, then pytest exited with code 1 while cleaning its temporary directory: `PermissionError: [WinError 5] Access is denied` for `C:\AleFrontier\.test-tmp\pytest-ac16f776c8de478d87a437918d5c8f30\pytest`. Read-only inspection found the same access-denied condition on multiple pre-existing `.test-tmp` subdirectories. This is recorded as an environment/temporary-directory blocker, not a test pass.
- **Resolved verification (2026-09-01):** after explicit approval, the current Windows user received explicit Full Control on only the pytest temporary-folder trees `C:\Users\ahnse\AppData\Local\Temp\pytest-alefrontier` and `C:\AleFrontier\.test-tmp`. The normal-environment run then passed: `scripts/verify.ps1` → **170 passed, 1 skipped in 18.93s**. The filesystem sandbox may still deny pytest cleanup, but the standard local verification gate is passed.

## Official evidence

- [Hackathon page](https://www.sustainablefinance.live/hackathon) opened on 2026-08-31. It states that applications are open, the event runs from **1 September to 28 October 2026**, and it is available live in London and online.
- [Application form](https://forms.cloud.microsoft/e/KSGhDmtEJL?origin=lprLink) opened on 2026-08-31. It is the `Sustainable Finance 2026 Hackathon` Microsoft Form linked from the official page.
- [Event home page](https://www.sustainablefinance.live/) identifies the conference date as **20 October 2026** and describes a hybrid format.

## Eligibility and format re-check

| Check | Official evidence | Result |
| --- | --- | --- |
| Individual participation | The hackathon FAQ says an individual can participate by contacting the Sustainable Finance Live team with the intended theme and the subject `SF Live Hackathon`. The application form separately offers `Individual` and `Team`. | CONFIRMED |
| Online participation | The FAQ says the hackathon is designed to be completed online; London attendance is beneficial but not required. | CONFIRMED |
| Relevant technical background | The participant list explicitly includes technologists, consultants, product managers, and AI infrastructure specialists. | CONFIRMED |
| Personal-data policy | No actual customer data will be entered or uploaded. Only applicant-supplied registration data may be submitted after explicit confirmation. | CONFIRMED |

## Application form evidence

The live form was reopened and inspected through its official link. It contains three sections. The first section requires:

1. `Email Address` — individual email, or team-member/team-leader addresses for a team entry.
2. `Are you entering the hackathon as a team or as an individual?` — `Individual` or `Team`.

The form was completed as an individual entry and submitted by the applicant. Personal contact details are intentionally not copied into this repository.

## Submission confirmation

- **Submitted:** 2026-08-31 (Asia/Seoul).
- **Evidence:** the official Microsoft Forms confirmation screen was displayed in this task after submission. It says: `Thank you for submitting your application to the Sustainable Finance Hackathon.`
- **Receipt state:** the screen says an organiser team member will contact the applicant about application status. It provides `events@finextra.com` for questions and an `Save my response` option.
- **Evidence boundary:** no screenshot file or applicant email address is copied into the repository; the confirmation screen remains in the task conversation as the submitted receipt evidence.

## Decision record

- The applicant used the **Individual** route.
- Do not infer or store the applicant's email address in the repository.
- Do not submit or accept any declaration on the applicant's behalf without action-time approval.
- The active problem theme is a coordination layer for community, place, and stewardship. The published starter challenge concerns duplicated or conflicting community plans; the detailed actor briefing will be shared at the bootcamp.

## Blocker, risk, and next action

| Item | Record |
| --- | --- |
| Blocker | None for the application submission. |
| Remaining risk | Acceptance, team formation, detailed challenge briefing, and final submission requirements remain controlled by the organiser and are not yet known. |
| Next action | Monitor the submitted mailbox for the organiser's status email. Before 2026-10-16, add the official bootcamp, 2026-10-20 conference, 2026-10-27 14:00 submission deadline, and 2026-10-28 pitch/judging milestones to the user-approved calendar and Notion schedule. |
