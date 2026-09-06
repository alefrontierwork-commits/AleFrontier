# B2B Lead Prioritization & Sales Ops Copilot

> All data, scores, and screens are synthetic examples created for a portfolio. They do not represent real customers, company systems, or business outcomes.

## 1. Problem

Sales representatives must inspect marketing acquisition, CRM opportunity, and activity data across separate tools. That fragmentation makes it slow to identify who to contact first and increases the chance of missing high-value signals.

This project demonstrates a decision-ready data mart and an explainable scoring rule that creates a daily follow-up queue.

## 2. Decision questions

1. Which leads should each representative review first today?
2. Which observed signals support that recommendation?
3. How can the recommendation become a safe, practical follow-up action?

## 3. Data and decision model

| Input | Purpose | Example fields |
| --- | --- | --- |
| Leads | Acquisition and customer context | Channel, campaign, owner, company size |
| Activity log | Purchase intent | Demo request, pricing-page view, proposal open |
| Opportunities | Potential value | Stage, expected contract value |
| Revenue | Channel-performance validation | Recognized revenue |

dbt staging models standardize the source fields and keys. `mart_lead_priority` then applies the following decision rule:

`Priority score = purchase-intent score + customer-fit score + expected-value score`

- P0: 40 points or more — contact today
- P1: 20–39 points — review context before the next outreach
- P2: 19 points or fewer — monitor for additional signals

This is an explainable rules-based demonstration, not a predictive model. In a real setting, its weights and thresholds should be validated with historical conversion data and Sales Ops review.

## 4. Operating workflow

1. The data mart refreshes the score and rationale for every lead.
2. A representative filters the action queue to their owned leads.
3. The Copilot drafts a next-step recommendation using approved mart fields only.
4. The representative reviews the evidence and customer context before creating a CRM task or sending a message.

## 5. Validation plan

This project makes no business-performance claim. A production rollout would compare the following with a baseline:

- Time from P0 qualification to first contact
- Representative adoption rate of recommendations
- Downstream-stage conversion of recommended versus non-recommended leads
- Data-quality failure rate and stale-data exposure
- Copilot groundedness and unauthorized-access incidents

## 6. Portfolio adaptation checklist

When adapting this demonstration to a personal portfolio, replace the following with evidence from your actual work:

- [Evidence needed: an operational problem you identified and defined]
- [Evidence needed: SQL/data-model contributions you personally delivered]
- [Evidence needed: collaborators and the decision process]
- [Evidence needed: measured user, operational, or business outcomes]
