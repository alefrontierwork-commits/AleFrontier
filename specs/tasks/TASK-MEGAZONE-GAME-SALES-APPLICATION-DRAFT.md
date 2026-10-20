# TASK-MEGAZONE-GAME-SALES-APPLICATION-DRAFT

## Goal

Create an editable resume and self-introduction draft for the MegazoneCloud AWS Cloud Game Sales application.

## Scope

- In scope: one local DOCX containing verified game-planning experience and the required Trinity Values response.
- Out of scope: uploading the file or submitting the application.

## Inputs and evidence

- Job posting: https://career.megazone.com/job_posting/XBGvXeFS
- Trinity Values: https://career.megazone.com/
- Career facts: `outputs/wanted_game_data_resume_20260926.md` and `outputs/77st_ld_20261012/build_resume.py`
- Visual references for revision: `Git_portfolio/reference_render/reference_안성찬_이력서_1.pdf` and `outputs/rush8_portfolio_20261012/안성찬_이력서_Rush8.pdf`
- Public work evidence: `https://app.notion.com/p/3e7ae94086248150bb3bd92c5f2640b7` (game-planning portfolio, previously verified as publicly accessible and opened during this revision).
- Canva design references supplied by the applicant: `EAG_qp0cJ84`, `EAF_jyjM-mA`, `EAHOUVsqZsc`, and `EAGQkOJlN9A`. The second reference informed the revised single-column gray hierarchy.

## Acceptance criteria

- [x] Resume and self-introduction are in one editable file.
- [x] The Trinity Values response names an official value and gives a concrete, sourced experience.
- [x] No cloud sales, AWS operations, or revenue results are invented.
- [x] Rendered pages are visually checked.
- [x] `scripts/harness_check.ps1` then `scripts/verify.ps1` pass.
- [x] A working portfolio reference is clickable in the resume without claiming an unverified human referee.
- [x] The Canva-informed design revision is editable, ATS-readable, and visually checked.
- [x] The header has visible phone and email icons with editable placeholders for the applicant's private contact details.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: Keep the draft local; do not place contact information in work event logs.

## Completion record

- Files changed: `outputs/megazone_game_sales_20261017/build_application.py`, the generated DOCX, this task record, and the Obsidian work event log.
- Verification command and result: `scripts/harness_check.ps1` exited 0; `scripts/verify.ps1` exited 0 on repeat with 293 core Python tests, 18 additional tests, one isolated GUI test, 32 JS tests, and 132 formula parity cases. The first sandboxed verification encountered five synthetic Git fixture setup errors.
- Evidence produced: `render_docx.py` produced two page PNGs and a PDF; both pages were visually inspected with no clipping or missing text. The visual revision uses the references' navy heading hierarchy and Noto Sans KR typography while keeping one column and selectable text. The public game portfolio link was opened and its DOCX hyperlink relationship was checked.
- Canva revision evidence: the new `안성찬_메가존클라우드_Game_Sales_이력서_자기소개서_디자인개선.docx` follows the second supplied template's gray summary panel and career hierarchy, renders as two A4 pages, and retains the portfolio hyperlink and Trinity Values answer. It does not add unsupported photo, education, or qualifications.
- Contact revision evidence: `안성찬_메가존클라우드_Game_Sales_이력서_자기소개서_연락처입력란.docx` has phone and envelope glyphs, editable contact placeholders, and the original portfolio hyperlink. Its two A4 pages were visually checked. An initial console check stopped on cp949 output encoding before document assertions; the corrected check passed.
- Remaining risks: The draft has a contact-information reminder that must be replaced before uploading. The applicant should confirm the exact scope of each experience statement. The application itself remains unsubmitted.
- Confidence: HIGH for document structure and known career facts; MEDIUM for employer fit because the target role is a sales career transition.
