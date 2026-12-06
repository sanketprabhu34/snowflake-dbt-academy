select order_id, customer_id, order_date::date as order_date,
       upper(trim(status)) as order_status
from {{ source('retail', 'orders') }}
where order_id is not null
