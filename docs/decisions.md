# AleFrontier Active Decisions

| Decision | Status | Source of truth |
|---|---|---|
| User-authorized three-hour Git snapshot runs pull, then commit when dirty, then push; conflicts stop further steps | Active | `phi-worker/SAFE_GIT_SYNC.md`, `specs/tasks/TASK-2026-SCHEDULED-PULL-COMMIT-PUSH.md` |
| PC is the only AI processing host; laptop is request/review/approval only | Active | `PROJECT_STATUS.md` |
| Codex performs primary implementation; Qwen is draft and bulk-work support | Active | `PROJECT_STATUS.md`, `AGENTS.md` |
| Claude is limited to final quality verification | Active | `PROJECT_STATUS.md` |
| All external actions require human approval | Active | `AGENTS.md`, `docs/security.md` |
| Approved, sanitized examples are used before any fine-tuning | Active | `PROJECT_STATUS.md` |
| Product 01 supports 1,000 Excel QA rows and uses a table-wide `REVIEW` / `MM/DD` / `DD/MM` date setting | Active | `specs/tasks/TASK-2026-PRODUCT-01-SPREADSHEET-HARDENING.md` |
| Product 03 is a self-serve, one-export Ecommerce Order & Inventory Dashboard with five fixed operational KPIs and no live integration or accounting reconciliation | Active | `specs/tasks/TASK-2026-PRODUCT-03-ECOMMERCE-DASHBOARD.md` |
| The offer catalog uses 16 distinct individual offers (4 catalog Master Products × download, diagnostic, configuration, fixed-scope implementation) plus 4 purpose-based bundles; all prices are non-binding pre-sale hypotheses | Active | `docs/offer-catalog.md`, `specs/tasks/TASK-2026-OFFER-CATALOG-B.md` |
| OpenProof keeps the OpenCV 5 analysis and the AWS consumer split across a versioned JSON evidence contract; the Lambda handler stays stdlib-only and is not deployed | Active | `competitions/opencv-ai-competition-2026/ARCHITECTURE.md`, `specs/tasks/TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-SUPPORT.md` |
| Competition eligibility is recorded as `UNKNOWN` until an official source is opened; an unverified requirement is never filled with an assumption | Active | `competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md`, `docs/obsidian-updates/0. 해커톤 지원 계획.md` |
| Career positioning is fixed to game planner roles for game-industry employment, and data scientist, data analyst, and data engineer roles for development and business work | Active | `PROJECT_STATUS.md` |
| Employment is an experience-acquisition route, not an alternative to AleFrontier: maintain the data-specialist direction while employed; use the same direction for entrepreneurship if employment does not materialize | Active | `PROJECT_STATUS.md` |
| Implemented sale products must fail visibly on documented suspicious input and capacity boundaries; a passing dashboard is never treated as proof that source data is complete or correct | Active | `products/EXTREME_QA.md`, `specs/tasks/TASK-2026-PRODUCT-EXTREME-QA.md` |
| Laptop Phi / PC Qwen work-sharing design | Retired | `AI_WORKFORCE_ARCHITECTURE.md` |

When an active decision changes, update this file and `PROJECT_STATUS.md` in
the same change.
