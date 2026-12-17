{% macro latest_record(key) -%}
qualify row_number() over (
    partition by {{ key }}
    order by _loaded_at desc, _source_file desc
) = 1
{%- endmacro %}