# Model and validation note

## Scope

This is an offline prototype using public simulated transactions. It does not represent a production fraud system or financial decision policy.

## Inputs excluded to prevent direct leakage

- Identifiers: TRANSACTION_ID, CUSTOMER_ID, TERMINAL_ID
- Label and simulator metadata: TX_FRAUD, TX_FRAUD_SCENARIO

## Model inputs

- TX_AMOUNT
- TX_DURING_WEEKEND
- TX_DURING_NIGHT
- CUSTOMER_ID_NB_TX_1DAY_WINDOW
- CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW
- CUSTOMER_ID_NB_TX_7DAY_WINDOW
- CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW
- CUSTOMER_ID_NB_TX_30DAY_WINDOW
- CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW
- TERMINAL_ID_NB_TX_1DAY_WINDOW
- TERMINAL_ID_RISK_1DAY_WINDOW
- TERMINAL_ID_NB_TX_7DAY_WINDOW
- TERMINAL_ID_RISK_7DAY_WINDOW
- TERMINAL_ID_NB_TX_30DAY_WINDOW
- TERMINAL_ID_RISK_30DAY_WINDOW

## Time-based splits

- dev_train: 536,687 transactions, 4,776 simulated frauds
- dev_valid: 66,896 transactions, 601 simulated frauds
- final_train: 670,720 transactions, 5,947 simulated frauds
- final_test: 66,741 transactions, 614 simulated frauds

## Results

| Stage | Model | PR-AUC | Brier score | Precision@100 | Recall@100 |
| --- | --- | ---: | ---: | ---: | ---: |
| Development validation | logistic_regression | 0.5841 | 0.0653 | 0.5814 | 0.6772 |
| Development validation | hist_gradient_boosting | 0.7491 | 0.0340 | 0.6371 | 0.7421 |
| Final out-of-time test | logistic_regression | 0.5553 | 0.0660 | 0.5514 | 0.6287 |
| Final out-of-time test | hist_gradient_boosting | 0.7320 | 0.0355 | 0.6371 | 0.7264 |

## Interpretation boundary

Precision@100 and Recall@100 assume a portfolio-only review capacity of 100 transactions per day. They do not prove prevented losses, customer impact, fairness, regulatory compliance, or online performance.
