with lead_daily as (
    select
        cast(created_at as date) as metric_date,
        channel,
        campaign,
        count(*) as leads,
        sum(case when status in ('mql', 'sql', 'opportunity') then 1 else 0 end) as mqls,
        sum(case when status in ('sql', 'opportunity') then 1 else 0 end) as sqls,
        sum(case when status = 'opportunity' then 1 else 0 end) as opportunities
    from {{ ref('stg_leads') }}
    group by 1, 2, 3
),
revenue_daily as (
    select cast(r.recognized_at as date) as metric_date, l.channel, l.campaign, sum(r.net_revenue) as net_revenue
    from {{ ref('stg_revenue') }} r
    join {{ ref('stg_leads') }} l using (lead_id)
    group by 1, 2, 3
)
select
    coalesce(ld.metric_date, rd.metric_date) as metric_date,
    coalesce(ld.channel, rd.channel) as channel,
    coalesce(ld.campaign, rd.campaign) as campaign,
    coalesce(ld.leads, 0) as leads,
    coalesce(ld.mqls, 0) as mqls,
    coalesce(ld.sqls, 0) as sqls,
    coalesce(ld.opportunities, 0) as opportunities,
    coalesce(rd.net_revenue, 0) as net_revenue
from lead_daily ld
full outer join revenue_daily rd using (metric_date, channel, campaign)
