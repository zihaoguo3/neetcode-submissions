-- Write your query below
select s.seller_name from seller s
where not exists (
    select 1 from orders o
    where extract(year from sale_date)=2020 and o.seller_id=s.seller_id
)
order by s.seller_name asc 