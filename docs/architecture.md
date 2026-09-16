# AleFrontier Harness Architecture

## Purpose

AleFrontier uses a controlled work environment for AI-assisted internal work.
The laptop can run approved local Ollama models for offline draft and review
work. The PC remains an optional processing host for task-specific services.
Human approval remains the authority for external and high-risk actions.

## Active workflow

```text
Task specification
  -> Security and evidence gates
  -> Gemma4 local draft
  -> Qwen3.5 local completeness review
  -> Approved, sanitized Claude review when needed
  -> Codex Sol implementation and automated verification
  -> Codex Astra evidence review
  -> Human risk review and approval
  -> Result validation and metadata-only audit record
  -> Approved, sanitized lessons only
```

## Component ownership

| Component | Responsibility | Authority boundary |
|---|---|---|
| Router and security gate | Validate input, classify risk, block unsafe content | Never forwards SECRET data to a model |
| Gemma4 local | Initial drafts and requirement summaries | Proposal only; runs locally |
| Qwen3.5 local | Completeness and consistency review | Proposal only; runs locally |
| Claude Sonnet | Approved sanitized-packet quality review | External use requires human approval; proposal only |
| Codex Sol | Implementation, test, recalculation, and static verification | No external action without human approval |
| Codex Astra | Independent review of diff, criteria, and verification evidence | Cannot replace human approval or missing evidence |
| Test and verification scripts | Reproducible evidence | A passing result is required for code completion |
| Human | Scope, risk, deployment, external action, learning approval | Final authority |
| Trusted memory | Sanitized, approved lessons | No raw customer data or unverified model claims |

## Source locations

- Runtime and safety controls: `phi-worker/`
- Task contracts: `specs/tasks/`
- Verification entry point: `scripts/verify.ps1`
- Product deliverables: `products/`

`AI_WORKFORCE_ARCHITECTURE.md` is archived context, not an active design.
