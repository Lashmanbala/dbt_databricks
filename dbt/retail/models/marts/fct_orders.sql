with totals as (
    select
        order_id,
        count(*) as item_count,
        sum(subtotal) as order_amount
    from {{ ref('stg_order_items') }}
    group by order_id
)

select
    o.order_id,
    o.order_date,
    o.customer_id,
    o.order_status,
    coalesce(t.item_count, 0) as item_count,
    coalesce(t.order_amount, 0) as order_amount
from {{ ref('stg_orders') }} as o
left join totals as t
    on o.order_id = t.order_id