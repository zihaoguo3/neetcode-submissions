-- Write your query below
SELECT c.customer_id, c.customer_name
FROM customers c
JOIN orders o
  ON c.customer_id = o.customer_id
GROUP BY c.customer_id
having sum(case when o.product_name='A' then 1 else 0 end)>0
and sum(case when o.product_name='B' then 1 else 0 end)>0
and sum(case when o.product_name='C' then 1 else 0 end)=0
order by c.customer_name;
