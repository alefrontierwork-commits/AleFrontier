select
    revenue_id,
    lead_id,
    cast(recognized_at as date) as recognized_at,
    cast(net_revenue as decimal(18, 2)) as net_revenue
from {{ ref('revenue') }}
