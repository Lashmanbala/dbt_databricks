{{ config(
    materialized='incremental',
    incremental_strategy='merge',
    unique_key='order_item_id'
) }}

with joined as (
    select
        i.order_item_id,
        i.order_id,
        o.order_date,
        o.customer_id,
        i.product_id,
        o.order_status,
        i.quantity,
        i.unit_price,
        i.subtotal,
        greatest(i._loaded_at, o._loaded_at) as _loaded_at
    from {{ ref('stg_order_items') }} as i
    inner join {{ ref('stg_orders') }} as o
        on i.order_id = o.order_id
)

select * from joined

{% if is_incremental() %}
where _loaded_at >= (
    select coalesce(max(_loaded_at), timestamp '1900-01-01') from {{ this }}
)
{% endif %}