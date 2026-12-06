select
  {{ dbt_utils.generate_surrogate_key(['order_item_id']) }} as order_item_key,
  {{ dbt_utils.generate_surrogate_key(['customer_id']) }} as customer_key,
  {{ dbt_utils.generate_surrogate_key(['product_id']) }} as product_key,
  order_id, order_item_id, order_date, quantity, unit_price,
  gross_line_amount as gross_sales
from {{ ref('int_order_items_enriched') }}
where order_status <> 'CANCELLED'
