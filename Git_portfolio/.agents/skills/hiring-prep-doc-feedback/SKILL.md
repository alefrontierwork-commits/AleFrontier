---
name: hiring-prep-doc-feedback
description: Red-team resumes and data-career portfolios for recruiter and hiring-manager credibility, evidence gaps, and DE, DA, or DS role fit. Use for review and feedback; do not rewrite the document unless asked.
---

# Hiring Document Red Team

Review the provided resume, career description, portfolio, and optional target JD from two perspectives: an initial recruiter screen and a data-role hiring manager. Identify only actionable, evidence-based issues.

## Check

- Does each quantified claim specify its baseline, measurement window, owner, and source when those are necessary to trust it?
- Are personal contributions distinct from team or product outcomes?
- Does the causality claim match the evidence, rather than treating tool adoption, a dashboard, or a model prototype as impact?
- Does the DE/DA/DS emphasis match the target role? Flag unsupported production, scale, reliability, statistical-significance, or model-performance claims.
- Are dates, job titles, scope, and stack internally consistent and easy to scan?

## Output

Return findings in severity order. For each finding, provide: location or quoted claim, why a recruiter or hiring manager could discount it, and the smallest credible correction or evidence needed. Label unverified claims as `근거 필요`; never propose made-up numbers. End with the three highest-value revisions and any JD keywords genuinely absent from the evidence.
