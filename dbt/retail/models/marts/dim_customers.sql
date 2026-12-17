select
    customer_id,
    first_name,
    last_name,
    city,
    state,
    zipcode
from {{ ref('stg_customers') }}