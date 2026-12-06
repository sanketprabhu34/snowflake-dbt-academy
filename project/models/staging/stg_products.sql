select product_id, trim(product_name) as product_name,
       trim(category) as category, unit_price::number(10,2) as unit_price
from {{ source('retail', 'products') }}
where product_id is not null
