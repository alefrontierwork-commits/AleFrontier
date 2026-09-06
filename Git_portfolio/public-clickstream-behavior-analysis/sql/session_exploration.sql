-- Source columns follow the UCI Clickstream Data for Online Shopping schema.
WITH session_events AS (
  SELECT
    session_id,
    click_order,
    main_category,
    location
  FROM clickstream_events
),
session_summary AS (
  SELECT
    session_id,
    COUNT(*) AS clicks,
    MAX(click_order) AS max_click_order,
    MIN(main_category) AS first_main_category,
    MIN(location) AS first_location
  FROM session_events
  GROUP BY 1
)
SELECT
  first_main_category,
  COUNT(*) AS sessions,
  ROUND(AVG(clicks), 2) AS avg_clicks_per_session,
  ROUND(AVG(max_click_order), 2) AS avg_max_click_order
FROM session_summary
GROUP BY 1
ORDER BY avg_clicks_per_session DESC;
