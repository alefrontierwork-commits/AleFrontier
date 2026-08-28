# TASK-2026-GITHUB-PORTFOLIO-FOUNDATION: Public portfolio foundation

## Goal

Provide the 2026-08-28 Project D design output: a safe public-repository
structure, a public/paid boundary, a license decision, and a representative
README outline with a runnable pre-publication check.

## Scope

- In scope: `portfolio-public-template/`, the portfolio blueprint, and a
  standard-PowerShell verifier for the template or a future public repository.
- Out of scope: GitHub repository creation, external publication, customer
  data, paid product files, product-specific portfolio pages (D-1 through D-5),
  and recurring maintenance (D-6).

## Inputs and evidence

- Relevant files: `AGENTS.md`, `docs/security.md`, `docs/runbook.md`,
  `docs/obsidian-updates/GithubStart 업로드 및 제작.md`.
- Required evidence: a clean verifier result for the included template and the
  repository harness checks.

## Acceptance criteria

- [x] Structure, prohibited-content list, license choice, and README outline
  are documented.
- [x] The public template contains no customer data, credentials, or paid
  product files.
- [x] `tools/verify_public_portfolio.ps1` passes for the template.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: YES for GitHub publication (human approval required)
- Sensitive-data handling: The verifier rejects common secret files and
  credential assignments; it does not read or expose credential values.

## Forbidden

- Do not publish, create a remote repository, or change external links.
- Do not copy any paid workbook, Apps Script, delivery archive, customer data,
  or production configuration into the template.

## Completion record

- Files changed: `docs/github-portfolio-blueprint.md`,
  `portfolio-public-template/`, `tools/verify_public_portfolio.ps1`, and this
  task record.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File
  .\portfolio-public-template\verify\prepublish.ps1` passed;
  `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`
  passed; `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`
  passed (161 passed, 1 skipped).
- Evidence produced: A runnable public template and a reusable publication
  check that passed against it.
- Remaining risks: Automated scanning cannot prove a repository is free of all
  confidential information; a human review remains required before publication.
- Confidence: HIGH
