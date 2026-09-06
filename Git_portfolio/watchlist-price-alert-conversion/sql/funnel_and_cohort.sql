-- PostgreSQL-style SQL. analytics_events contains the generated CSV columns and event_date is DATE.

-- 1) Engagement funnel through watchlist registration.
WITH user_stages AS (
  SELECT
    user_id,
    MAX(CASE WHEN event_name = 'sign_up' THEN 1 ELSE 0 END) AS signed_up,
    MAX(CASE WHEN event_name = 'stock_search' THEN 1 ELSE 0 END) AS searched,
    MAX(CASE WHEN event_name = 'watchlist_add' THEN 1 ELSE 0 END) AS watchlist_added
  FROM analytics_events
  GROUP BY user_id
)
SELECT
  SUM(signed_up) AS sign_up_users,
  SUM(searched) AS stock_search_users,
  SUM(watchlist_added) AS watchlist_add_users,
  ROUND(100.0 * SUM(searched) / NULLIF(SUM(signed_up), 0), 1) AS search_conversion_pct,
  ROUND(100.0 * SUM(watchlist_added) / NULLIF(SUM(searched), 0), 1) AS watchlist_add_after_search_pct
FROM user_stages;

-- 2) Descriptive first-buy conversion of alert setters versus non-setters.
WITH user_stages AS (
  SELECT
    user_id,
    MAX(CASE WHEN event_name = 'sign_up' THEN 1 ELSE 0 END) AS signed_up,
    MAX(CASE WHEN event_name = 'stock_search' THEN 1 ELSE 0 END) AS searched,
    MAX(CASE WHEN event_name = 'watchlist_add' THEN 1 ELSE 0 END) AS watchlist_added,
    MAX(CASE WHEN event_name = 'price_alert_set' THEN 1 ELSE 0 END) AS alert_set,
    MAX(CASE WHEN event_name = 'price_alert_sent' THEN 1 ELSE 0 END) AS alert_sent,
    MAX(CASE WHEN event_name = 'price_alert_click' THEN 1 ELSE 0 END) AS alert_clicked,
    MAX(CASE WHEN event_name = 'stock_detail_view' THEN 1 ELSE 0 END) AS detail_viewed,
    MAX(CASE WHEN event_name = 'first_buy' THEN 1 ELSE 0 END) AS first_buy
  FROM analytics_events
  GROUP BY user_id
), alert_cohorts AS (
  SELECT
    CASE WHEN alert_set = 1 THEN 'alert_set' ELSE 'alert_not_set' END AS alert_cohort,
    *
  FROM user_stages
  WHERE watchlist_added = 1
)
SELECT
  alert_cohort,
  COUNT(*) AS watchlist_users,
  SUM(alert_sent) AS alert_sent_users,
  SUM(alert_clicked) AS alert_click_users,
  SUM(detail_viewed) AS detail_view_users,
  SUM(first_buy) AS first_buy_users,
  ROUND(100.0 * SUM(first_buy) / NULLIF(COUNT(*), 0), 1) AS first_buy_conversion_pct
FROM alert_cohorts
GROUP BY alert_cohort
ORDER BY alert_cohort;

-- 3) Compare alert-setting and first-buy conversion within product-relevant segments.
WITH user_stages AS (
  SELECT
    user_id,
    MAX(market) AS market,
    MAX(volatility_band) AS volatility_band,
    MAX(investor_experience) AS investor_experience,
    MAX(CASE WHEN event_name = 'watchlist_add' THEN 1 ELSE 0 END) AS watchlist_added,
    MAX(CASE WHEN event_name = 'price_alert_set' THEN 1 ELSE 0 END) AS alert_set,
    MAX(CASE WHEN event_name = 'first_buy' THEN 1 ELSE 0 END) AS first_buy
  FROM analytics_events
  GROUP BY user_id
), segment_rows AS (
  SELECT 'market' AS segment, market AS segment_value, * FROM user_stages
  UNION ALL SELECT 'volatility_band', volatility_band, * FROM user_stages
  UNION ALL SELECT 'investor_experience', investor_experience, * FROM user_stages
)
SELECT
  segment,
  segment_value,
  SUM(watchlist_added) AS watchlist_users,
  ROUND(100.0 * SUM(CASE WHEN watchlist_added = 1 AND alert_set = 1 THEN 1 ELSE 0 END) / NULLIF(SUM(watchlist_added), 0), 1) AS alert_set_rate_pct,
  ROUND(100.0 * SUM(CASE WHEN watchlist_added = 1 AND alert_set = 1 AND first_buy = 1 THEN 1 ELSE 0 END) / NULLIF(SUM(CASE WHEN watchlist_added = 1 AND alert_set = 1 THEN 1 ELSE 0 END), 0), 1) AS setter_first_buy_pct,
  ROUND(100.0 * SUM(CASE WHEN watchlist_added = 1 AND alert_set = 0 AND first_buy = 1 THEN 1 ELSE 0 END) / NULLIF(SUM(CASE WHEN watchlist_added = 1 AND alert_set = 0 THEN 1 ELSE 0 END), 0), 1) AS non_setter_first_buy_pct
FROM segment_rows
GROUP BY segment, segment_value
ORDER BY segment, segment_value;

-- 4) Mature cohorts: only users whose first buy was at least seven days ago are eligible.
WITH user_dates AS (
  SELECT
    user_id,
    MIN(CASE WHEN event_name = 'sign_up' THEN event_date END) AS signup_date,
    MIN(CASE WHEN event_name = 'first_buy' THEN event_date END) AS first_buy_date,
    MIN(CASE WHEN event_name = 'day7_return_after_buy' THEN event_date END) AS return_date
  FROM analytics_events
  GROUP BY user_id
), mature_cohort AS (
  SELECT * FROM user_dates
  WHERE first_buy_date IS NOT NULL
    AND first_buy_date <= CURRENT_DATE - INTERVAL '7 day'
)
SELECT
  DATE_TRUNC('week', signup_date)::date AS signup_week,
  COUNT(*) AS first_buy_users,
  ROUND(100.0 * COUNT(*) FILTER (WHERE return_date >= first_buy_date + INTERVAL '7 day') / NULLIF(COUNT(*), 0), 1) AS day7_return_after_buy_pct
FROM mature_cohort
GROUP BY signup_week
ORDER BY signup_week;
