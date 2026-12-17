select
    customer_id,
    customer_fname as first_name,
    customer_lname as last_name,
    customer_city as city,
    customer_state as state,
    customer_zipcode as zipcode,
    _source_file,
    _loaded_at
from {{ source('bronze', 'customers') }}
where customer_id is not null
{{ latest_record('customer_id') }}