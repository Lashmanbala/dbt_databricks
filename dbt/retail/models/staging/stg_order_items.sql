select
    order_item_id,
    order_item_order_id as order_id,
    order_item_product_id as product_id,
    order_item_quantity as quantity,
    order_item_product_price as unit_price,
    order_item_subtotal as subtotal,
    _source_file,
    _loaded_at
from {{ source('bronze', 'order_items') }}
where order_item_id is not null
{{ latest_record('order_item_id') }}
