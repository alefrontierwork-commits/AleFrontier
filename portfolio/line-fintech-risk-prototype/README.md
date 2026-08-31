# Public-data fintech risk prediction prototype

> **Scope:** an offline portfolio case study using public, simulated payment-card transactions. It is not a production fraud system, financial policy, or evidence of customer or loss outcomes.

## At a glance

**Question.** With a fixed daily review capacity, which transactions should be investigated first?

**Approach.** I ranked transactions by predicted simulated-fraud risk, compared an interpretable logistic-regression baseline with `HistGradientBoosting`, and evaluated both only on a later, unseen period. The portfolio assumption is that an analyst reviews the **top 100 transactions per day**; it is not a real company policy.

**Final out-of-time result.** On 66,741 transactions from 2018-08-27 to 2018-09-02, the gradient-boosting model achieved **PR-AUC 0.732**, **Precision@100 63.7%**, and **Recall@100 72.6%**.

| Model | PR-AUC | Brier score | Precision@100 | Recall@100 |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression baseline | 0.555 | 0.066 | 55.1% | 62.9% |
| HistGradientBoosting | **0.732** | **0.036** | **63.7%** | **72.6%** |

`Precision@100` is the share of simulated frauds among the 100 transactions selected each day; `Recall@100` is the share of all simulated frauds captured by those daily selections. These metrics do **not** demonstrate prevented losses, customer impact, compliance, fairness, or online performance.

## Evidence

| Time-based evaluation | Final model comparison | Error analysis |
| --- | --- | --- |
| ![Time split](outputs/time_split.png) | ![Model comparison](outputs/model_comparison.png) | ![Fraud found vs missed by amount band](outputs/missed_fraud_by_amount.png) |

The final-test review queue was weakest for the simulated `50_to_99` transaction-amount band (94 of 160 simulated frauds captured; 58.8% recall). This is a diagnostic for further threshold, feature, and policy review—not a statement about real customers.

## Data and safeguards

- **Source:** [Fraud Detection Handbook — `simulated-data-transformed`](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/tree/main/Chapter_5_Transaction_Fraud_Detection).
- **Unit of analysis:** one simulated payment-card transaction; label: `TX_FRAUD`.
- **Data period profiled:** 2018-04-01 to 2018-09-30; 1,754,155 simulated transactions.
- **Not committed:** source data stays in `sources/`, which is excluded by the repository `.gitignore`.
- **Leakage controls:** the code excludes transaction/customer/terminal IDs, the target, and the simulator's fraud-scenario metadata from model inputs.
- **Features:** transaction amount, weekend/night indicators, and historical customer/terminal rolling-window features. Terminal risk fields are used under the source documentation's 7-day label-delay assumption.

## Validation design

The split is chronological rather than random, with a seven-day label-delay gap between training and assessment periods:

| Stage | Training period | Label-delay gap | Assessment period |
| --- | --- | --- | --- |
| Development | 2018-06-11 to 2018-08-05 | 2018-08-06 to 2018-08-12 | 2018-08-13 to 2018-08-19 |
| Final evaluation | 2018-06-11 to 2018-08-19 | 2018-08-20 to 2018-08-26 | 2018-08-27 to 2018-09-02 |

This keeps the final period unseen while reflecting the portfolio assumption that recent labels are not immediately available.

## Reproduce

### 1. Set up Python

The analysis was run with Python 3 and requires `numpy`, `pandas`, `scikit-learn`, and `matplotlib`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install numpy pandas scikit-learn matplotlib
```

### 2. Download the public source data

Clone the Fraud Detection Handbook repository and place its transformed simulated-data directory at:

```text
portfolio/line-fintech-risk-prototype/sources/simulated-data-transformed/data/
```

The required input files are the source repository's transformed transaction `.pkl` files. They are deliberately not included here. See the [source project's chapter and data instructions](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/tree/main/Chapter_5_Transaction_Fraud_Detection).

### 3. Run from the repository root

```powershell
python portfolio/line-fintech-risk-prototype/src/run_analysis.py
python portfolio/line-fintech-risk-prototype/src/build_portfolio_evidence.py
```

Outputs are written to `outputs/`:

- `metrics.json` — development and final test metrics
- `data_profile.json` — data-quality and distribution profile
- `model_card.md` — feature, split, and metric record
- `error_analysis.json` — review-queue segment analysis
- `*.png` — portfolio charts

## Repository map

```text
src/run_analysis.py              # leakage controls, chronological split, model comparison
src/build_portfolio_evidence.py  # charts and review-queue error analysis
tests/test_run_analysis.py       # guardrails for split and feature rules
outputs/                         # reproducible metrics, notes, and visual evidence
CASE_STUDY_DRAFT.md              # fuller case-study narrative
PORTFOLIO_6PAGE_OUTLINE.md       # concise presentation structure
```

## Boundaries and next steps

This work does not validate real-user representativeness, country or market differences, privacy and regulatory requirements, fairness, operational costs, or production impact. It also does not implement model serving, retraining, monitoring, or online experimentation.

Before using an approach like this operationally, I would validate feature availability and leakage controls on real governed data; define review, escalation, and customer-protection policies with risk stakeholders; calibrate thresholds to operational capacity and costs; and monitor data quality, drift, and segment performance after deployment.
