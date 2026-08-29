# TASK-2026-CAREER-SKILLS-DS-DEV: Data and engineering career-document skills

## Goal

Add reusable, role-specific guidance for data-science and software-engineering
job applications while keeping claims bounded by evidence.

## Scope

- In scope: Two workspace-local career-document skills and their validation.
- Out of scope: Rewriting a specific resume or portfolio; changing the existing
  game-design career guidance; external publication or installation.

## Inputs and evidence

- Relevant files or source documents: User-provided career-skill index,
  `C:\Users\ahnse\.codex\skills\career-brand-docs\SKILL.md`, and `AGENTS.md`.
- Required schemas, tests, or source evidence: Skill frontmatter and the
  bundled skill quick validator.

## Acceptance criteria

- [ ] A data-science career-document skill separates analysis, modeling, and
  production claims and requires evidence-bound metrics.
- [ ] A software-engineering career-document skill separates prototypes, team
  contributions, deployments, and operational claims.
- [ ] Both skills include role-specific positioning and a 10-second review.
- [ ] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: Do not include credentials, private employer data,
  or personally identifying source material.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: `skills/data-science-career-docs/SKILL.md`,
  `skills/software-engineering-career-docs/SKILL.md`, and this task record.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File
  .\\scripts\\harness_check.ps1` passed. `powershell -ExecutionPolicy Bypass
  -File .\\scripts\\verify.ps1` passed with 161 passed and 1 skipped after a
  sandbox-only temporary-folder permission failure; a Windows-user rerun
  completed successfully.
- Evidence produced: Both files contain required YAML frontmatter and a final
  review section. SHA-256 checks confirmed their installed copies in
  `C:\\Users\\ahnse\\.codex\\skills` match the workspace sources.
- Remaining risks: The bundled `quick_validate.py` could not run because its
  `yaml` dependency is absent from both available Python environments. No
  dependency was installed solely for this metadata-only validation.
- Confidence: HIGH
