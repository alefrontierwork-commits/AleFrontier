# B2B Lead Prioritization & Sales Ops Copilot

> Portfolio demonstration only. All data, scores, and screens are synthetic examples; they do not represent real customers, company systems, or business results.

This analytics and automation project combines lead, activity, opportunity, and revenue data to help a sales team answer: **who should I contact first today, and why?** It turns the result into an explainable priority queue and recommended next action.

## Capabilities demonstrated

- Lead, activity, opportunity, and revenue data-mart design with SQL and dbt
- Data-quality tests for keys, required values, accepted values, and referential integrity
- Explainable lead scoring across purchase intent, customer fit, and expected value
- An action-queue interface for sales representatives
- AI Copilot guardrails that require evidence and explicit human confirmation

## Flow

```text
Synthetic CRM, marketing, and activity logs
            ↓
dbt staging models and data-quality tests
            ↓
Lead-priority and funnel/revenue data marts
            ↓
Action-queue dashboard and read-only Copilot
            ↓
Representative review, then follow-up action
```

## Demo interface

Open `app/index.html` in a browser to view a synthetic action queue. Filter by owner, then inspect each lead's score rationale and recommended next step.

## Quick start: data mart

Run with Python 3.11+.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
Copy-Item profiles.yml.example $HOME\.dbt\profiles.yml
dbt seed
dbt build
```

`mart_daily_growth` provides channel- and campaign-level funnel and revenue metrics. `mart_lead_priority` provides lead-level scores, rationale, and recommended actions.

## Portfolio documentation

- [Case study (English)](docs/case-study-en.md)
- [Case study (Korean)](docs/case-study-ko.md)
- [Copilot design principles and guardrails](docs/copilot-design.md)

## Repository map

| Path | Purpose |
| --- | --- |
| `seeds/` | Synthetic lead, activity, opportunity, and revenue data |
| `models/staging/` | Source standardization |
| `models/marts/` | Decision-ready data marts |
| `models/schema.yml` | dbt data-quality tests |
| `app/` | Static action-queue demo |
| `docs/` | Case studies and Copilot guardrails |

## Boundaries and validation plan

The current weights and thresholds are an explainable, rule-based demonstration rather than a predictive model. In production, Sales Ops should calibrate them with conversion data and compare time to first contact, recommendation adoption, downstream conversion, and data-quality failure rate against a baseline.
