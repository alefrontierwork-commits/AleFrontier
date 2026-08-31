# TASK-2026-SUSTAINABLE-FINANCE-LIVE-APPLICATION: Sustainable Finance Live 2026 참가 신청

## Goal

Reconfirm that Sustainable Finance Live 2026 accepts an individual online participant, prepare a traceable application record, and submit only after the applicant supplies the required personal data and explicitly authorizes its transmission.

## Scope

- In scope: official-page and live-form verification, application-status record, and saving a submission receipt or submitted-answer copy after an authorized submission.
- Out of scope: creating an account, using real customer data, agreeing to declarations without the applicant, or inventing eligibility information.

## Inputs and evidence

- Schedule: `alefrontier_revised_plan_2026.ics`, 2026-08-31 project A event.
- Official hackathon page: `https://www.sustainablefinance.live/hackathon`.
- Official application form: `https://forms.cloud.microsoft/e/KSGhDmtEJL?origin=lprLink`.
- Work record: `competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md`.

## Acceptance criteria

- [x] Official event page, application status, online format, and individual route are reopened and recorded.
- [x] Required first-section inputs and the no-customer-data boundary are recorded.
- [x] Applicant email address was supplied and transmitted to the official form by the applicant.
- [x] The completed application was submitted by the applicant.
- [x] A submission confirmation screen was displayed and read back in the task conversation.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: MEDIUM.
- External action required: YES. Entering the email transmits personal data; final form submission is a representational external action. Both require action-time confirmation.
- Sensitive-data handling: Do not record the applicant email, credentials, or customer data in the repository. Do not upload files without separate confirmation.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not claim a submission or receipt before it exists.
- Do not use actual customer data.

## Completion record

- Files changed: `competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md`, this task file, `docs/obsidian-updates/0. 해커톤 지원 계획.md`.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1` -> passed (10 required artifacts and policy links); `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` -> 166 passed, 1 skipped in 34.18s.
- Evidence produced: official live-page and form inspection record; applicant-displayed Microsoft Forms submission confirmation screen stating that the application was submitted and the organiser will contact the applicant.
- Remaining risks: organiser acceptance, team formation, detailed brief, and final deliverable requirements remain pending. The official 10/16, 10/20, 10/27 14:00, and 10/28 milestones are not yet represented in the user-approved Google Calendar and Notion schedule.
- Confidence: HIGH for completed submission and receipt-screen confirmation; MEDIUM for later event obligations because organiser details remain pending.
