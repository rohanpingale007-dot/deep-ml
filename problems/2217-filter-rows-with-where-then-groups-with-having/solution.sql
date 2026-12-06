-- Repeat buyers by completed orders
SELECT customer_id,count(*) as orders,sum(amount) as total_amount
from orders
where status='completed'
group by customer_id 
having count(*)>=2 and total_amount>=100;

