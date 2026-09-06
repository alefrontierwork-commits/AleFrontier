select
    touchpoint_id,
    lead_id,
    cast(event_at as timestamp) as event_at,
    lower(event_name) as event_name,
    cast(event_weight as integer) as event_weight
from {{ ref('touchpoints') }}
