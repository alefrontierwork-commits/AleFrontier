# TASK-2026-NEXTORIAL-README: Unity documentation and application evidence

## Goal
Prepare the NexonPortfolio README, gameplay evidence, repeatable verification, and truthful application project copy requested in the September 6 Notion checklist.

## Scope
- In scope: inspect source; fix blocking defects; verify Unity; prepare README and application insertion draft.
- Out of scope: application submission and unapproved GitHub publication.

## Inputs and evidence
- Notion page: 3c9ae940862481a88a01d0647e5d25ce.
- Source: C:/Users/ahnse/NexonPortfolio; Unity 2022.3.62f2.

## Acceptance criteria
- [x] README matches implemented behavior and verified execution.
- [ ] Gameplay capture and GIF exist with actual runtime evidence.
- [ ] Full gameplay verification succeeds.
- [ ] Application copy and repository link are reflected in chosen documents.
- [ ] scripts/harness_check.ps1 and scripts/verify.ps1 pass.

## Risk and authority
- Risk level: LOW for local preparation.
- External action required: GitHub publication requires explicit approval.
- Sensitive-data handling: no credentials or private contacts in event records.

## Forbidden
- Do not claim execution from static inspection.
- Do not invent employment claims or repository URLs.

## Completion record
- Partial delivery; not complete. Original updated with 10 hash-verified artifacts and existing files backed up under outputs/nextorial_20260905/original-backup.
- Files: original NexonPortfolio README, MonsterSpawner.cs, PlayerController.cs, Main.unity, two Editor tools, GIF, screenshot, capture record and test results. Application insertion draft is outputs/nextorial_20260905/APPLICATION_PROJECT_DRAFT.md.
- Fixed reversed spawner null guard, disabled Main scene spawner, and unused Editor namespace import. Preserved source bytes outside ASCII edits.
- Unity command: Unity.exe -batchmode -nographics -projectPath C:/AleFrontier/outputs/nextorial_20260905/NexonPortfolio -executeMethod PortfolioVerification.Run. Final result: 11 PASS, 0 FAIL. Keyboard input is not tested; attacks invoked through reflection. Original-folder runtime not separately rerun.
- Capture: PortfolioDemo.Run generated 120 real Unity camera frames, converted to 720x405 GIF with 12000 ms duration (68 stored frames after duplicate compression). This is scripted demonstration, not manual gameplay recording. Screenshot inspected.
- Harness command: powershell -ExecutionPolicy Bypass -File scripts/harness_check.ps1; passed (10 required artifacts and policy links).
- Repository command: powershell -ExecutionPolicy Bypass -File scripts/verify.ps1; final 170 passed, 1 skipped in 15.45s, exit 0. A skipped verification is not represented as fully complete.
- Failed attempts: sandbox Unity licensing/database access; sandbox pytest temp access; first Play Mode run found disabled spawner. Permission-approved reruns resolved environment failures; scene fix and stronger new-instance assertion resolved the functional failure.
- Remaining: actual keyboard flow and manual video, chosen application documents and confirmed period, GitHub URL/publication. User asked asynchronously for document paths and existing repository URL; no answer received at time of record.
- No GitHub publication or Notion completion marking performed.
- Confidence: HIGH for 11 automated assertions and file copies; full checklist remains incomplete.

## GitHub publication follow-up — 2026-09-05

- User created and supplied https://github.com/RaphaelAhn/NexonPortfolio after agreeing to the upload workflow.
- Published 155 changed files (~3.8 MB) on main. Commit: 7dbe53104ca9bbd7b4233d743f3d63f0a5797f93. Remote SHA, README and 55308-byte GIF verified via GitHub.
- Local publishing checkout: outputs/nextorial_20260905/github-release. The original Unity folder is still not a Git checkout.
- Initial push failed with 403 for the default account. Existing RaphaelAhn login used only for the successful command; default login unchanged. No token values recorded.
- Excluded Unity caches, logs, capture frames and backups. Cleared local Unity cloud association in published settings. Included Codex contribution scope in README.
- Publication audit passed: required files/media, size limits, excluded paths and secret-pattern scan. Whole imported tree whitespace check reported pre-existing/generated trailing spaces; authored README and two Editor C# files pass the focused check. Generated asset formatting retained.
- harness_check.ps1 passed; verify.ps1 170 passed, 1 skipped in 27.46s. No claim of a fully completed manual gameplay checklist.
- Application insertion draft now includes the public URL. Existing application documents and manual keyboard verification remain pending.

## Submission PDF follow-up — 2026-09-05

- User requested an uploadable portfolio after supplying application screen constraints (PDF/DOC/DOCX/ZIP, 100 MB maximum).
- Prepared output/pdf/Ahn_Seongchan_Unity_Portfolio.pdf: 3 A4 pages, 119494 bytes, 8 clickable repository/source/evidence links.
- Content: applicant and project scope, actual Unity screenshot, implementation and code excerpt, 11 automatic Play Mode assertions and limitations, Codex contribution boundaries.
- Builder and matching HTML: outputs/nextorial_20260905/portfolio/. No unknown work dates, production outcomes or unrelated repository test totals included in the portfolio.
- Structural checks: pypdf reopen, 3-page count, Korean text extraction, expected terms and URI annotations, file size <100 MB passed. All 3 Poppler renders visually inspected; no overlap, clipping or missing glyphs observed.
- Canva editable-version workflow from career-brand-docs remains pending: user asked asynchronously to approve private Canva import or explicitly choose PDF-only workflow. No external portfolio upload or application submission performed.
