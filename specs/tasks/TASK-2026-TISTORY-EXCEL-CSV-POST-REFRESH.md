# TASK-2026-TISTORY-EXCEL-CSV-POST-REFRESH: Existing post refresh draft

## Goal

Prepare an evidence-checked refresh draft for one existing Tistory Excel post, adding a safe CSV-data troubleshooting section and correcting formula guidance without changing the public post.

## Scope

- In scope: Tistory post `https://raphaelstory777.tistory.com/86`, paste-ready Korean draft, source record, and local review checklist.
- Out of scope: editing or publishing in Tistory, changing product price or listing, handling customer data, and changing unrelated blog posts.

## Inputs and evidence

- Relevant files: `docs/blog-drafts/tistory-excel-countif-csv-update.md`, `docs/blog-keyword-bridge.md`, `docs/blog-portfolio-inventory.md`.
- Public target inspected: `https://raphaelstory777.tistory.com/86`.
- Formula guidance sources: Microsoft Support pages recorded in the draft.

## Acceptance criteria

- [x] One exact public target URL and its existing title are recorded.
- [x] The draft corrects formula-name, date-condition, and SUMIF-range guidance with cited primary documentation.
- [x] The added CSV examples contain no actual customer data.
- [x] The draft preserves the external-publication approval gate.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: YES (human approval required before Tistory edit/publish)
- Sensitive-data handling: No customer data, credentials, or private information used.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not edit the public Tistory post without explicit human approval.

## Completion record

- Files changed: `docs/blog-drafts/tistory-excel-countif-csv-update.md`; this task file.
- Verification command and result: `scripts/harness_check.ps1` passed (10 required artifacts and policy links); `scripts/verify.ps1` exited 0 after discovering 41 test files.
- Evidence produced: Public target inspection and linked Microsoft Support sources.
- Remaining risks: Tistory editor rendering and publication are not verified because no external action was authorized.
- Confidence: HIGH for the local draft; publication status remains pending human approval.
