# TASK-2026-PRODUCT-04: AI Automation Starter Pack

## Goal

Create a self-serve starter pack for a solo operator to document one repeatable
administrative workflow, prepare a safe AI prompt, and generate a local review
checklist without API keys, hosted automation, or production credentials.

## Scope

- In scope: prompt library, editable workflow JSON template, local standard-
  library Python checker, Quick Start, synthetic example, and executable tests.
- Out of scope: calling an AI provider, storing credentials, browser control,
  cloud deployment, unattended execution, system integration, or processing
  customer data by AleFrontier.

## Acceptance criteria

- [ ] Prompt library separates source facts, required output, and review rules.
- [ ] Local checker rejects missing workflow fields and writes a reviewable
  Markdown checklist from a valid local JSON file.
- [ ] All sample workflow content is synthetic and contains no credentials.
- [ ] Buyer package and executable tests are verified.
- [ ] `scripts/harness_check.ps1` and `scripts/verify.ps1` pass.

## Risk and authority

- Risk level: MEDIUM
- External action required: NO for creation. Any external automation or
  credential use requires explicit human approval.
- Sensitive-data handling: synthetic local examples only.
