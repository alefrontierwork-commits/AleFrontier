# AleFrontier Active Decisions

| Decision | Status | Source of truth |
|---|---|---|
| PC is the only AI processing host; laptop is request/review/approval only | Active | `PROJECT_STATUS.md` |
| Codex performs primary implementation; Qwen is draft and bulk-work support | Active | `PROJECT_STATUS.md`, `AGENTS.md` |
| Claude is limited to final quality verification | Active | `PROJECT_STATUS.md` |
| All external actions require human approval | Active | `AGENTS.md`, `docs/security.md` |
| Approved, sanitized examples are used before any fine-tuning | Active | `PROJECT_STATUS.md` |
| Product 01 supports 5,000 Excel QA rows and uses a table-wide `REVIEW` / `MM/DD` / `DD/MM` date setting | Active | `specs/tasks/TASK-2026-PRODUCT-01-SPREADSHEET-HARDENING.md` |
| Laptop Phi / PC Qwen work-sharing design | Retired | `AI_WORKFORCE_ARCHITECTURE.md` |

When an active decision changes, update this file and `PROJECT_STATUS.md` in
the same change.
