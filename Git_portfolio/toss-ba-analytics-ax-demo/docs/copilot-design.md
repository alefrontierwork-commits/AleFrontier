# AI Sales Copilot: design boundary

## Purpose

The Copilot turns a read-only, approved slice of `mart_lead_priority` into a short daily brief. It is not an autonomous sales agent and it must not write to the CRM, contact a prospect, or make a financial decision without explicit human confirmation.

## Response contract

Every recommendation must contain:

1. the lead identifier and the assigned owner;
2. a short recommendation;
3. factual signals used to form it;
4. the source model and data refresh time;
5. unknown or missing information; and
6. a reminder that the user must validate the recommendation before action.

## Guardrails

- Enforce row-level access using the requester's owner/team scope before context retrieval.
- Use structured mart values as the only factual source. Do not invent customer facts.
- Label a missing value as `unknown`; do not infer it from company name or industry.
- Log request metadata, model version, retrieved record identifiers, and user feedback.
- Require a confirmation step before creating a CRM task or sending any message.

## Evaluation

| Area | Example measure |
| --- | --- |
| Groundedness | Share of sampled briefs whose cited values match the mart |
| Usefulness | Helpful rating and recommendation adoption rate |
| Productivity | Time from qualified lead to first contact |
| Safety | Unauthorized record exposure or unconfirmed write count |

Review a stratified sample weekly with Sales Ops. Treat a groundedness or access-control failure as a release blocker.
