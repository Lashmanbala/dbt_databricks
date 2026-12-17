select
    product_id,
    product_category_id as category_id,
    trim(product_name) as product_name,
    product_price,
    _source_file,
    _loaded_at
from {{ source('bronze', 'products') }}
where product_id is not null
{{ latest_record('product_id') }}