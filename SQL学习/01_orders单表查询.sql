# --------------实战题目:

#1. 查询所有 状态为 '已完成' 且 金额 >= 1000 的订单（只显示 order_no, customer_name, amount 三列）。
select order_no, customer_name, amount from orders where status = '已完成' and amount >= 1000;

#2. 查询收货城市在 '深圳' 或 '杭州' 的所有订单（用 IN）。
select * from orders where city IN ('深圳','杭州') ;

#3. 查询所有 姓“张” 的客户订单（用 LIKE）。
select * from orders where customer_name like '张%' ;

#4. 查询 city 为空 的订单（用 IS NULL）。
select * from orders where city is null;

#5. 查询下单日期在 '2026-12-02' 到 '2026-12-05' 之间的订单（用 BETWEEN ... AND ...）。
select * from orders where order_date between '2026-12-02' and '2026-12-05';

#6. 查询所有 非 '已取消' 且非 '已退款' 的有效订单，按 amount 降序 排列。
select * from orders where status NOT IN ('已取消', '已退款') ORDER BY amount DESC ;

#7. 写两句：① 承接第 6 题，只取出金额排名前 3 的大单（加 LIMIT）；② 查出表里一共有哪些 不重复的 category（用 DISTINCT）。
select * from orders where status NOT IN ('已取消', '已退款') ORDER BY amount DESC limit 3;
select distinct category from orders ;

#8. 按商品品类（category）分组，统计每个品类的订单总笔数和总金额（用 COUNT(*) 和 SUM(amount)）。
select category,count(*) , sum(amount) from orders  group by category count(*) and sum(amount);
#9. 只统计状态为 '已完成' 的订单，按收货城市（city）分组，计算每个城市的平均订单金额（AVG(amount)），并按平均金额从高到低排序。
select status,city,avg(amount) from orders where status in ('已完成') group by city order by ROUND(AVG(amount), 2)  desc ;

#10. 筛选出所有非 '已取消' 且非 '已退款' 的有效订单，按客户姓名（customer_name）分组，找出累计消费金额大于 1000 的客户及其总消费金额（WHERE + GROUP BY + HAVING 综合演练）。
select customer_name, sum(amount) from orders where status not in ('已取消','已退款') group by customer_name having sum(amount)>1000 order by sum(amount) desc ;
