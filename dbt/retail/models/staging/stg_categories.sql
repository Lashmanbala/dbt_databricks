select
    category_id,
    category_department_id as department_id,
    trim(category_name) as category_name,
    _source_file,
    _loaded_at
from {{ source('bronze', 'categories') }}
where category_id is not null
{{ latest_record('category_id') }}