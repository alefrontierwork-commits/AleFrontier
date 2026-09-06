---
name: writing-data-career
description: Create or tailor fact-based career documents for data engineer, data analyst, or data scientist roles. Use for resumes, career descriptions, or portfolio project summaries; do not invent metrics, outcomes, or production experience.
---

# Data Career Writing

Turn raw career facts into a Markdown career document targeted to one role: DE by default, or DA/DS when the user names it. Ask for the target JD only when tailoring materially depends on it.

## Source of truth

Treat the user's notes, supplied documents, repository history, and explicitly provided links as evidence. Keep claims traceable to a source. Do not infer a metric, data scale, business impact, production deployment, ownership, or causal outcome from the technology used. Mark missing but decision-relevant evidence as `[근거 필요: ...]` rather than fabricating it.

## Role lens

- **DE:** data modeling, ingestion and transformation architecture, orchestration, reliability, data quality, latency, scale, cost, security, and operating ownership.
- **DA:** decision context, metric definitions, analytical method, stakeholder action, and measured business outcome. Do not present a dashboard alone as impact.
- **DS:** problem framing, dataset and leakage controls, experiment design, baseline, evaluation metric, validation, deployment, and monitoring. Distinguish prototypes from production systems.

## Output

Write Korean Markdown in newest-first order. State dates as `YYYY.MM–YYYY.MM` and calculate duration only when both endpoints are known. Separate team outcomes from the user's individual role. Use concise bullet statements ending in `~하였음`; preserve technical names, metrics, and evidence links exactly. For each project, use: project/context, period and role, individual contributions, team outcomes, stack, and evidence/unknowns as applicable.

When producing multiple role versions, preserve facts and dates across all versions; only reorder and frame the same evidence according to the role lens. Include a short tailoring gap list when a JD was supplied.
