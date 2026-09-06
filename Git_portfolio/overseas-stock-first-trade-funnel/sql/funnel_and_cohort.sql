-- PostgreSQL-style SQL. analytics_events must contain the columns in the generated CSV,
-- with event_date stored as DATE (or cast to DATE before DATE_TRUNC / interval arithmetic).

-- 1) Funnel and first-fill conversion by user.
WITH user_stages AS (
  SELECT
    user_id,
    MAX(CASE WHEN event_name = 'sign_up' THEN 1 ELSE 0 END) AS signed_up,
    MAX(CASE WHEN event_name = 'overseas_home_view' THEN 1 ELSE 0 END) AS overseas_home_viewed,
    MAX(CASE WHEN event_name = 'exchange_info_view' THEN 1 ELSE 0 END) AS exchange_info_viewed,
    MAX(CASE WHEN event_name = 'exchange_complete' THEN 1 ELSE 0 END) AS exchange_completed,
    MAX(CASE WHEN event_name = 'order_submit' THEN 1 ELSE 0 END) AS order_submitted,
    MAX(CASE WHEN event_name = 'order_filled' THEN 1 ELSE 0 END) AS order_filled
  FROM analytics_events
  GROUP BY user_id
)
SELECT
  SUM(signed_up) AS sign_up_users,
  SUM(overseas_home_viewed) AS overseas_home_users,
  SUM(exchange_info_viewed) AS exchange_info_users,
  SUM(exchange_completed) AS exchange_complete_users,
  SUM(order_submitted) AS order_submit_users,
  SUM(order_filled) AS first_fill_users,
  ROUND(100.0 * SUM(exchange_completed) / NULLIF(SUM(exchange_info_viewed), 0), 1) AS exchange_completion_pct,
  ROUND(100.0 * SUM(order_filled) / NULLIF(SUM(order_submitted), 0), 1) AS fill_after_submit_pct,
  ROUND(100.0 * SUM(order_filled) / NULLIF(SUM(signed_up), 0), 1) AS first_fill_conversion_pct
FROM user_stages;

-- 2) First-fill conversion by product-relevant segments.
WITH user_stages AS (
  SELECT
    user_id,
    MAX(investor_experience) AS investor_experience,
    MAX(cash_status) AS cash_status,
    MAX(session_type) AS session_type,
    MAX(CASE WHEN event_name = 'sign_up' THEN 1 ELSE 0 END) AS signed_up,
    MAX(CASE WHEN event_name = 'exchange_complete' THEN 1 ELSE 0 END) AS exchange_completed,
    MAX(CASE WHEN event_name = 'order_submit' THEN 1 ELSE 0 END) AS order_submitted,
    MAX(CASE WHEN event_name = 'order_filled' THEN 1 ELSE 0 END) AS order_filled
  FROM analytics_events
  GROUP BY user_id
), segment_rows AS (
  SELECT 'investor_experience' AS segment, investor_experience AS segment_value, * FROM user_stages
  UNION ALL
  SELECT 'cash_status', cash_status, * FROM user_stages
  UNION ALL
  SELECT 'session_type', session_type, * FROM user_stages
)
SELECT
  segment,
  segment_value,
  SUM(signed_up) AS users,
  ROUND(100.0 * SUM(exchange_completed) / NULLIF(SUM(signed_up), 0), 1) AS exchange_complete_pct,
  ROUND(100.0 * SUM(order_submitted) / NULLIF(SUM(signed_up), 0), 1) AS order_submit_pct,
  ROUND(100.0 * SUM(order_filled) / NULLIF(SUM(order_submitted), 0), 1) AS fill_after_submit_pct,
  ROUND(100.0 * SUM(order_filled) / NULLIF(SUM(signed_up), 0), 1) AS first_fill_pct
FROM segment_rows
GROUP BY segment, segment_value
ORDER BY segment, segment_value;

-- 3) Mature first-fill cohorts: return event must be at least seven days after first fill.
WITH user_dates AS (
  SELECT
    user_id,
    MIN(CASE WHEN event_name = 'sign_up' THEN event_date END) AS signup_date,
    MIN(CASE WHEN event_name = 'order_filled' THEN event_date END) AS first_fill_date,
    MIN(CASE WHEN event_name = 'day7_return_after_fill' THEN event_date END) AS return_date
  FROM analytics_events
  GROUP BY user_id
), mature_cohort AS (
  SELECT *
  FROM user_dates
  WHERE first_fill_date IS NOT NULL
    AND first_fill_date <= CURRENT_DATE - INTERVAL '7 day'
)
SELECT
  DATE_TRUNC('week', signup_date)::date AS signup_week,
  COUNT(*) AS first_fill_users,
  ROUND(
    100.0 * COUNT(*) FILTER (WHERE return_date >= first_fill_date + INTERVAL '7 day')
      / NULLIF(COUNT(*), 0),
    1
  ) AS day7_return_after_fill_pct
FROM mature_cohort
GROUP BY signup_week
ORDER BY signup_week;
