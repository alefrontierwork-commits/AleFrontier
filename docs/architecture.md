# AleFrontier Harness Architecture

## Purpose

AleFrontier uses a controlled work environment for AI-assisted internal work.
The PC is the only processing host. The laptop is limited to request entry,
result review, and human approval.

## Active workflow

```text
Task specification
  -> Security and evidence gates
  -> Local rule processing or PC Qwen analysis
  -> Codex implementation or technical review
  -> Automated verification
  -> Risk review and human approval
  -> Result validation and metadata-only audit record
  -> Approved, sanitized lessons only
```

## Component ownership

| Component | Responsibility | Authority boundary |
|---|---|---|
| Router and security gate | Validate input, classify risk, block unsafe content | Never forwards SECRET data to a model |
| PC Qwen | Analysis and low-precision drafts | Proposal only; cannot approve or execute |
| Codex | Implementation, technical review, test analysis | No external action without human approval |
| Test and verification scripts | Reproducible evidence | A passing result is required for code completion |
| Human | Scope, risk, deployment, external action, learning approval | Final authority |
| Trusted memory | Sanitized, approved lessons | No raw customer data or unverified model claims |

## Source locations

- Runtime and safety controls: `phi-worker/`
- Task contracts: `specs/tasks/`
- Verification entry point: `scripts/verify.ps1`
- Product deliverables: `products/`

`AI_WORKFORCE_ARCHITECTURE.md` is archived context, not an active design.
