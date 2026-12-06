select order_item_id, order_id, product_id,
       quantity::number(10,0) as quantity
from {{ source('retail', 'order_items') }}
where order_item_id is not null
