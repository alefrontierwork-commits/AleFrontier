-- Warehouse-style example: rank transactions that are ready for analyst review.
-- `risk_score` is assumed to be produced from features available at transaction time.
WITH scored_transactions AS (
  SELECT
    transaction_id,
    transaction_timestamp,
    risk_score,
    amount,
    country_code
  FROM model_scored_transactions
  WHERE transaction_date = CURRENT_DATE
)
SELECT
  transaction_id,
  transaction_timestamp,
  risk_score,
  amount,
  country_code,
  ROW_NUMBER() OVER (ORDER BY risk_score DESC, transaction_timestamp ASC) AS review_rank
FROM scored_transactions
QUALIFY review_rank <= 100;
