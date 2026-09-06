with lead_signals as (
    select
        lead_id,
        max(event_at) as last_activity_at,
        sum(event_weight) as intent_score
    from {{ ref('stg_touchpoints') }}
    group by 1
),
opportunity_value as (
    select lead_id, max(expected_value) as expected_value
    from {{ ref('stg_opportunities') }}
    group by 1
),
scored_leads as (
    select
        l.lead_id,
        l.customer_id,
        l.owner,
        l.channel,
        l.campaign,
        l.status,
        l.industry,
        l.company_size,
        l.created_at,
        s.last_activity_at,
        coalesce(s.intent_score, 0) as intent_score,
        coalesce(o.expected_value, 0) as expected_value,
        case when l.company_size = 'enterprise' then 15 when l.company_size = 'mid_market' then 8 else 3 end as fit_score,
        case when o.expected_value >= 100000 then 15 when o.expected_value >= 30000 then 8 else 0 end as value_score
    from {{ ref('stg_leads') }} l
    left join lead_signals s using (lead_id)
    left join opportunity_value o using (lead_id)
)
select
    *,
    intent_score + fit_score + value_score as priority_score,
    case
        when intent_score + fit_score + value_score >= 40 then 'P0'
        when intent_score + fit_score + value_score >= 20 then 'P1'
        else 'P2'
    end as priority_tier,
    case
        when intent_score >= 20 then 'Contact today: strong purchase-intent signal.'
        when expected_value >= 100000 then 'Contact today: high expected-value opportunity.'
        else 'Review context before next outreach.'
    end as recommended_next_action,
    concat('Intent ', intent_score, ' + fit ', fit_score, ' + value ', value_score) as score_reason,
    max(greatest(coalesce(last_activity_at, created_at), created_at)) over () as data_refreshed_at
from scored_leads
