select
    p.product_id,
    p.product_name,
    p.product_price,
    c.category_name,
    d.department_name
from {{ ref('stg_products') }} as p
left join {{ ref('stg_categories') }} as c
    on p.category_id = c.category_id
left join {{ ref('stg_departments') }} as d
    on c.department_id = d.department_id