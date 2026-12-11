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

# 11. 有效订单明细（两表联查）
# 需求：查询所有状态为 '已完成' 且能匹配到真实用户的订单，
# 显示：订单编号、用户姓名、所在城市、订单总额，按订单总额从高到低排序。
# 验收：共 7 行；第 1 行是 MO002 | 张三 | 深圳 | 1200.00，最后 1 行是 MO003 | 李四 | 杭州 | 300.00。
select order_records.order_no , users.name , users.city , order_records.total_amount
from order_records join users
on order_records.user_id = users.id
where status = '已完成'
order by total_amount desc;


# 12. VIP 客户购买全记录（三表联查）
# 需求：查询所有 vip_level = 'VIP' 用户的全部订单（不限订单状态），
# 显示：订单编号(order_records)、用户姓名(users)、商品名称(products)、商品类目(products)、购买数量(order_records)、订单总额(order_records)、订单状态(order_records)。
# 验收：共 5 行（张三 3 条 + 王五 2 条，包含那条已退款的 MO006）。
select order_records.order_no , users.name , products.product_name, products.category , order_records.quantity , order_records.total_amount ,  order_records.status
from order_records join products join users
on order_records.user_id = users.id and order_records.product_id = products.id
where users.vip_level = 'VIP';


# 13. 沉睡用户排查（查漏补缺）
# 需求：运营要做拉新唤醒，找出从来没有下过任何订单的用户，显示：用户ID、用户姓名、所在城市、会员等级。
# 验收：刚好 1 行（5 | 孙七 | 北京 | VIP）。
select users.id , users.name , users.city , users.vip_level
from users left join order_records on order_records.user_id = users.id where user_id IS NULL;


#14. 逻辑外键脏数据审计（抓“幽灵订单”）
# 需求：因为没建物理外键，数据审计怀疑订单表里混进了“查无此人”的孤儿订单。找出 order_records 表中在 users 表里找不到对应用户的异常订单，显示：订单编号、user_id、订单总额、订单状态。
# 验收：刚好 1 行（MO010 | 99 | 300.00 | 已完成）。
select order_records.order_no , order_records.user_id , order_records.total_amount , order_records.status
from order_records left join users
on order_records.user_id = users.id
where users.id IS NULL;


# 15. 高价值用户榜（多表联查 + 分组聚合 + 组后筛选）
# 需求：统计每个有 '已完成' 订单的真实用户的有效订单笔数和累计消费总额
# 只保留累计消费总额 ≥ 700 元的用户，
# 显示：用户ID、用户姓名、所在城市、有效订单数、累计消费总额，按累计消费总额从高到低排序。
# 验收：共 3 行，顺序必须是：张三 (3笔, 2600.00) → 王五 (1笔, 800.00) → 李四 (2笔, 750.00)。
select users.id, users.name, users.city, count(*) as '有效订单数',sum(order_records.total_amount) as '累计消费总额'
from order_records join users on order_records.user_id = users.id
where status = '已完成'
group by users.id,users.name , users.city
having sum(order_records.total_amount)>= 700
order by sum(order_records.total_amount) DESC;



# 16. 全量商品销量盘点（含滞销品 · 暗藏 ON vs WHERE 经典大坑）
# 需求：盘点 products 表里全部 6 款商品的 '已完成' 订单总销量（购买数量之和）和总销售额（订单总额之和），
# 要求没卖出去过的滞销商品也必须保留在结果里（不能凭空消失），按总销售额从高到低排序。
# 验收：必须刚好 6 行！排第 1 的是 降噪蓝牙耳机 (销量 3, 总额 1500.00)，最后 1 行必须出现 智能台灯 (NULL 或 0)；如果你跑出来只有 5 行，说明踩进经典大坑了，先自己想想为什么！
select  products.product_name , sum(order_records.quantity),sum(order_records.total_amount)
from products left join order_records
on order_records.product_id  = products.id and order_records.status = '已完成'
group by  products.product_name
order by sum(order_records.total_amount) desc;

# 17. 溢价商品筛选（基础子查询）
# 需求：找出单价（price）高于所有商品平均单价的商品，显示：商品名称、商品类目、单价，按单价从高到低排序。
# 验收：共 2 行（人体工学椅 1200.00、降噪蓝牙耳机 500.00）。
select avg(products.price) as avg_price from products where products.price;
select product_name, category, price from products
where price > (select avg(products.price) as avg_price from products)
order by price desc;

# 18. 类目性价比商品（派生表 + JOIN 压轴题）
# 需求：找出单价低于自己所属类目平均单价的商品（数码跟数码比、家居跟家居比），显示：商品名称、商品类目、单价、该类目平均单价。
# 验收：共 3 行（数码类 机械键盘 400.00，家居类 桌面加湿器 150.00 和 智能台灯 200.00）。
select products.category, avg(products.price)  as avg_price  from products group by products.category;
select products.product_name , products.category , t.avg_price,products.price from products join (select products.category, avg(products.price) as avg_price from products group by products.category)t
on t.category = products.category
where price < avg_price;

# 第 19 题（COUNT(DISTINCT ...) 去重计数）
# 需求：按城市 city 统计「已完成」且能匹配到真实用户的订单数据，显示：城市、有效下单人数（去重）、有效订单笔数、有效总金额，按总金额降序排。
# 验收：共 3 行（深圳 2人/4笔/3100.00 → 上海 1人/1笔/800.00 → 杭州 1人/2笔/750.00）。
select users.city , count(distinct users.id),count(*) , sum(order_records.total_amount) from users join order_records
on users.id = order_records.user_id
where status = '已完成'
group by users.city
order by sum(order_records.total_amount) desc;

# 第 20 题（IFNULL / COALESCE 空值兜底）
# 需求：统计 users 表中全部 6 位用户的「已完成」订单总金额，要求没消费或没完成订单的用户总金额必须显示 0.00（不能显示 NULL），按总金额降序排。
# 验收：共 6 行，最后两行是孙七 0.00、周八 0.00。
select users.name,  ifnull(sum(o.total_amount),0.00)  from users left join order_records o
on users.id = o.user_id and o.status = '已完成'
group by users.id
order by ifnull(sum(o.total_amount),0.00) desc;



# 第 21 题（CASE WHEN 金额分档统计）
# CASE
#     WHEN 条件1 THEN '标签1'
#     WHEN 条件2 THEN '标签2'
#     ELSE '其他标签'
# END AS 档位别名
# 需求：把 order_records 里所有 '已完成' 的订单（含 MO010）按 total_amount 分成三档：>= 1000 为 '大单'、500 到 999 为 '中单'、< 500 为 '小单'，统计每个档位的订单笔数和总金额。
# 验收：共 3 行（大单 2笔/2200.00、中单 2笔/1300.00、小单 4笔/1450.00）。

select
CASE
    WHEN total_amount IS NULL THEN '缺失'
    WHEN total_amount >=1000 THEN '大单'
    WHEN total_amount < 500  THEN '小单'
    ELSE '中单'
END AS level ,count(*),sum(total_amount) from order_records where status = '已完成'
group by level
order by sum(total_amount) desc;


# 第 22 题（CASE WHEN 条件聚合 · 行转列）
# 需求：查出所有下过单的真实用户（不含幽灵单），每个用户一行，分别展示：用户姓名、已完成金额、已退款金额、已取消金额（没有对应状态的显示 0.00）。
# 验收：共 5 行（例如王五：已完成 800.00、已退款 1200.00、已取消 0.00；周八：已完成 0.00、已退款 0.00、已取消 300.00）。
select users.name,sum(
case
    when order_records.status = '已完成' then order_records.total_amount
    else 0
end) as 已完成金额 ,
sum(
case
    when order_records.status = '已退款' then order_records.total_amount
    else 0
end) as 已退款金额,

sum(
case
    when order_records.status = '已取消' then order_records.total_amount
    else 0
end )as 已取消金额

from order_records join users
on order_records.user_id = users.id

group by users.name,users.id;



# 第 23 题（多层 IN 列子查询）
# 需求：不用 JOIN，纯用子查询找出买过 '数码' 类目商品且订单状态为 '已完成' 的用户，显示：id、name、city。
# 验收：共 3 行（1 张三、3 王五、4 赵六）。
select products.id from products where category = '数码' ;
select order_records.user_id from order_records where product_id in
(select products.id from products where category = '数码') and order_records.status = '已完成';
select users.id , users.name , users.city from users where users.id in (select order_records.user_id from order_records where product_id in
(select products.id from products where category = '数码') and order_records.status = '已完成')

# 第 24 题（日期函数 MIN / MAX / DATEDIFF）
# 需求：统计每位有 '已完成' 订单的真实用户的：用户姓名、注册日期 register_date、首次下单日期、最近下单日期，以及从注册到首次下单间隔了多少天。
# 验收：共 4 行（张三、李四、王五、赵六）。
select users.name,users.register_date,min(order_date),max(order_date),DATEDIFF(min(order_date),(users.register_date))
from users join order_records o
on users.id = o.user_id
where status = '已完成'
group by users.name,users.register_date;



# 第 25 题（综合：类目有效销售额及占比）
# 需求：统计 products 关联 order_records 中所有 '已完成' 订单的各商品类目有效总销售额，以及该类目占全平台有效总销售额的百分比（保留 2 位小数，如 54.55），按销售额降序排。
# 验收：共 3 行（数码 2700.00 / 54.55% → 办公 1200.00 / 24.24% → 家居 1050.00 / 21.21%）。
select products.category,sum(total_amount) from products join order_records
on products.id = order_records.product_id
where order_records.status = '已完成'
group by products.category
order by sum(total_amount) desc

select sum(o.t)  from (select products.category,sum(total_amount) t from products join order_records
on products.id = order_records.product_id
where order_records.status = '已完成'
group by products.category
order by sum(total_amount) desc )o

select products.category,sum(total_amount),
       round( (sum(total_amount) / (select sum(o.t)
                             from (select products.category, sum(total_amount) t
                                   from products
                                            join order_records
                                                 on products.id = order_records.product_id
                                   where order_records.status = '已完成'
                                   group by products.category
                                   order by sum(total_amount) desc) o) )*100, 2 )as 该类目占全平台有效总销售额的百分比

from products join order_records
on products.id = order_records.product_id
where order_records.status = '已完成'
group by products.category
order by sum(total_amount) desc