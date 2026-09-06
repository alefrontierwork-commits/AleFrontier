select
    opportunity_id,
    lead_id,
    lower(stage) as stage,
    cast(expected_value as decimal(18, 2)) as expected_value,
    cast(created_at as timestamp) as created_at,
    cast(nullif(closed_at, '') as timestamp) as closed_at
from {{ ref('opportunities') }}
