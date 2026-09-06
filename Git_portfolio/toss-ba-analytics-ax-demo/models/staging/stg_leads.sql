select
    lead_id,
    customer_id,
    cast(created_at as timestamp) as created_at,
    lower(channel) as channel,
    campaign,
    owner,
    lower(status) as status,
    lower(company_size) as company_size,
    lower(industry) as industry
from {{ ref('leads') }}
