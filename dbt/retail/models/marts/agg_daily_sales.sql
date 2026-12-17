-- Revenue counts only COMPLETE and CLOSED orders.
select
    order_date,
    count(*) as total_orders,
    count_if(order_status in ('COMPLETE', 'CLOSED')) as completed_orders,
    sum(
        case when order_status in ('COMPLETE', 'CLOSED') then order_amount else 0 end
    ) as revenue
from {{ ref('fct_orders') }}
group by order_date