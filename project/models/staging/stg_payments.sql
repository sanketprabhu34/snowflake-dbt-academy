select payment_id, order_id, upper(trim(payment_method)) as payment_method,
       amount::number(10,2) as amount, upper(trim(payment_status)) as payment_status
from {{ source('retail', 'payments') }}
where payment_id is not null
