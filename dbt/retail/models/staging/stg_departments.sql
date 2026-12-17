select
    department_id,
    trim(department_name) as department_name,
    _source_file,
    _loaded_at
from {{ source('bronze', 'departments') }}
where department_id is not null
{{ latest_record('department_id') }}