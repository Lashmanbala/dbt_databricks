select
    order_id,
    cast(order_date as date) as order_date,
    order_customer_id as customer_id,
    upper(trim(order_status)) as order_status,
    _source_file,
    _loaded_at
from {{ source('bronze', 'orders') }}
where order_id is not null
{{ latest_record('order_id') }}