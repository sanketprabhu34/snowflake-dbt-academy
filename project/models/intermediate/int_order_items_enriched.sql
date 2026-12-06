with items as (select * from {{ ref('stg_order_items') }}),
orders as (select * from {{ ref('stg_orders') }}),
products as (select * from {{ ref('stg_products') }})
select i.order_item_id, i.order_id, o.customer_id, o.order_date,
       o.order_status, i.product_id, p.product_name, p.category,
       i.quantity, p.unit_price, i.quantity * p.unit_price as gross_line_amount
from items i
join orders o using (order_id)
join products p using (product_id)
