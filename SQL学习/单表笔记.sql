#查看所有数据库
# ------------------DDL表操作------------------
#创建表(无约束)
create table user(
    id int comment 'ID, 唯一标识',
    username varchar(50) comment '用户名',
    name varchar(10) comment '姓名',
    age int comment '年龄',
    gender char(1) comment '性别'
) comment '用户信息表';


#创建表(有约束)
create table user(
    id int primary key auto_increment comment 'ID, 唯一标识',#主键约束, auto_increment 自动增长
    username varchar(50) not null unique comment '用户名', #非空且唯一约束
    name varchar(10) not null comment '姓名', #非空约束
    age int comment '年龄',
    gender char(1) default '男' comment '性别' #默认约束
) comment '用户信息表';

# ----案例 : 设计员工表 emp
# ----基础字段: id 主键; create_time 创建时间; update_time 修改时间
create table emp (
    id int unsigned primary key auto_increment comment 'ID,主键',
    username varchar(20) not null unique comment '用户名',
    password varchar(32) default '123456' comment '密码',
    name varchar(10) not null comment '姓名',
    gander tinyint unsigned not null comment '性别,1 男; 2 女',
    phone char (11) not null unique comment '手机号',
    job tinyint comment '职位,1 班主任; 2 讲师; 3 学工主管; 4 教研主管; 5 咨询师',
    salary int unsigned comment '薪资',
    entry_date date comment '入职日期',
    image varchar(255) comment '图像',
    create_time datetime comment'创建时间',
    update_time datetime comment'修改时间'
)comment '员工表';

# --------------------------------------------------W3D1练习--------------------------------------------------

USE w3_sql_practice;

CREATE TABLE orders (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '订单ID',
    order_no VARCHAR(20) NOT NULL UNIQUE COMMENT '订单编号',
    customer_name VARCHAR(30) NOT NULL COMMENT '客户姓名',
    category VARCHAR(20) NOT NULL COMMENT '商品类目',
    amount DECIMAL(10, 2) NOT NULL COMMENT '订单金额',
    status VARCHAR(20) DEFAULT '待支付' COMMENT '订单状态',
    city VARCHAR(20) COMMENT '收货城市',
    order_date DATE NOT NULL COMMENT '下单日期'
) COMMENT '电商订单练习表';

INSERT INTO orders (order_no, customer_name, category, amount, status, city, order_date) VALUES
('ORD001', '张三', '数码', 5999.00, '已完成', '深圳', '2026-12-01'),
('ORD002', '李四', '家居', 320.50, '已完成', '杭州', '2026-12-01'),
('ORD003', '王五', '数码', 1299.00, '已取消', '上海', '2026-12-02'),
('ORD004', '赵六', '服饰', 450.00, '已完成', '深圳', '2026-12-02'),
('ORD005', '张小明', '数码', 2899.00, '待发货', NULL, '2026-12-03'),
('ORD006', '孙七', '家居', 1580.00, '已完成', '杭州', '2026-12-03'),
('ORD007', '周八', '服饰', 199.00, '已退款', '北京', '2026-12-04'),
('ORD008', '张三', '家居', 880.00, '已完成', '深圳', '2026-12-05'),
('ORD009', '吴九', '数码', 4200.00, '已完成', '上海', '2026-12-05'),
('ORD010', '郑十', '服饰', 620.00, '待支付', NULL, '2026-12-06');

-- 上面是第一步的建表和插入（已经跑完，别再选中它）

-- ================= 第二步：增删改热身 =================
-- 1. 增（光标放这句里，按 Ctrl + Enter 单独跑）
INSERT INTO orders (order_no, customer_name, category, amount, city, order_date  ) values ('ORD011','测试员','数码',100.00, '广州','2026-12-06');


-- 2. 改
# UPDATE orders
# SET 列名1 = 新值1, 列名2 = 新值2
# WHERE 定位列名 = 定位值;
UPDATE orders
set status = '已完成', city = '广州'
WHERE order_no = 'ORD010';



-- 3. 删
DELETE FROM orders WHERE order_no = 'ORD011' ;


-- ================= 第三步：数据实战 =================
# SELECT 要看的列名       -- 看所有列就写 *
# FROM orders            -- 从哪张表查
# WHERE 筛选条件          -- 挑出符合条件的行
# ORDER BY 排序列 DESC   -- 排序（DESC 降序 / ASC 升序）
# LIMIT 3;               -- 只取前 3 条

# 并且 / 或者：直接写英文 AND / OR（不用像 Pandas 那样记 & / |）。
#
# 属于列表中的某一个：city IN ('深圳', '杭州')
#
# 模糊匹配（姓张）：customer_name LIKE '张%'（% 代表后面跟任意个字）。
#
# 查空值：city IS NULL（死规矩：判空只能用 IS NULL，不能写 = NULL）。
#
# 查区间（含头尾）：order_date BETWEEN '2026-12-02' AND '2026-12-05'
#
# 不在列表中：status NOT IN ('已取消', '已退款')（或者用两个 != 配合 AND）。
#
# 去重查种类：SELECT DISTINCT 列名 FROM orders;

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

# ================================DDL修改表================================
# --查询当前数据库所有表
show tables;

#查询表的结构
desc emp;

#查询建表语句
show create table emp;

#字段1:添加字段 qq varchar(13)
alter table emp add qq varchar(13) comment 'QQ号码';

#字段2:修改字段类型 qq varchar(15)
alter table emp modify qq varchar(15) comment 'QQ号码';

#字段3:添加字段名 qq ---> qq_num varchar(15)
alter table emp change qq qq_num varchar(15) comment 'QQ号码';

#字段4:添加字段 qq_num
alter table emp drop column qq_num;

#字段5:修改表名
alter table emp rename employee;

#字段6:删除表
drop table employee;


# ================================DML增删改数据================================
#添加数据(INSERT)
#修改数据(UPDATE)
#删除数据(DELETE)

-- DML : 数据操作语言
-- DML : 插入数据 - insert
-- 1. 为 emp 表的 username, password, name, gender, phone 字段插入值
insert into emp (username, password, name, gender, phone) values ('Jiii','123456','冀', '男','13837133515');

-- 2. 为 emp 表的 所有字段插入值
# 方式1:
insert into emp(id, username, password, name, gander, phone, job, salary, entry_date, image, create_time, update_time)
        values(null,'Jiii2','125','冀hy','男','1254','大佬','50000','2026-12-8','1.jpg',now(),now());
# 方式2:
insert into emp values(null,'Jiii2','125','冀hy','男','1254','大佬','50000','2026-12-8','1.jpg',now(),now());

-- 3. 批量为 emp 表的 username, password, name, gender, phone  字段插入数据
insert into emp (username, password, name, gender, phone) values ('Jiii','123456','冀', '男','13837133515'),('Jii','1256','5', '男','13815');



-- DML : 更新数据 - update
-- 1. 将 emp 表的ID为1员工 用户名更新为 'zhangsan', 姓名name字段更新为 '张三'
update emp set username = 'shangsan',name = '张三' where id = 1;

-- 2. 将 emp 表的所有员工的入职日期更新为 '2010-01-01'
update emp set entry_date= '2010-01-01';

-- DML : 删除数据 - delete
-- 1. 删除 emp 表中 ID为1的员工
delete from emp where id = 1;

-- 2. 删除 emp 表中的所有员工
delete from emp;


# ================================DQL查询================================


# select: 字段列表

# from: 表名列表

# where: 条件列表

# group by: 分组字段列表

# having: 分组后条件列表

# order by: 排序字段列表

# limit: 分页参数

-- -------------DQL : 基本查询-------------

-- 准备测试数据
INSERT INTO emp(id, username, password, name, gender, phone, job, salary, image, entry_date, create_time, update_time)
VALUES (1,'shinaian','123456','施耐庵',1,'13309090001',4,15000,'1.jpg','2000-01-01','2024-04-11 16:35:33','2024-04-11 16:35:35'),
     (2,'songjiang','123456','宋江',1,'13309090002',2,8600,'2.jpg','2015-01-01','2024-04-11 16:35:33','2024-04-11 16:35:37'),
     (3,'lujunyi','123456','卢俊义',1,'13309090003',2,8900,'3.jpg','2008-05-01','2024-04-11 16:35:33','2024-04-11 16:35:39'),
     (4,'wuyong','123456','吴用',1,'13309090004',2,9200,'4.jpg','2007-01-01','2024-04-11 16:35:33','2024-04-11 16:35:41'),
     (5,'gongsunsheng','123456','公孙胜',1,'13309090005',2,9500,'5.jpg','2012-12-05','2024-04-11 16:35:33','2024-04-11 16:35:43'),
     (6,'huosanniang','123456','扈三娘',2,'13309090006',3,6500,'6.jpg','2013-09-05','2024-04-11 16:35:33','2024-04-11 16:35:45'),
     (7,'chaijin','123456','柴进',1,'13309090007',1,4700,'7.jpg','2005-08-01','2024-04-11 16:35:33','2024-04-11 16:35:47'),
     (8,'likui','123456','李逵',1,'13309090008',1,4800,'8.jpg','2014-11-09','2024-04-11 16:35:33','2024-04-11 16:35:49'),
     (9,'wusong','123456','武松',1,'13309090009',1,4900,'9.jpg','2011-03-11','2024-04-11 16:35:33','2024-04-11 16:35:51'),
     (10,'lichong','123456','林冲',1,'13309090010',1,5000,'10.jpg','2013-09-05','2024-04-11 16:35:33','2024-04-11 16:35:53'),
     (11,'huyanzhuo','123456','呼延灼',1,'13309090011',2,9700,'11.jpg','2007-02-01','2024-04-11 16:35:33','2024-04-11 16:35:55'),
     (12,'xiaoliguang','123456','小李广',1,'13309090012',2,10000,'12.jpg','2008-08-18','2024-04-11 16:35:33','2024-04-11 16:35:57'),
     (13,'yangzhi','123456','杨志',1,'13309090013',1,5300,'13.jpg','2012-11-01','2024-04-11 16:35:33','2024-04-11 16:35:59'),
     (14,'shijin','123456','史进',1,'13309090014',2,10600,'14.jpg','2002-08-01','2024-04-11 16:35:33','2024-04-11 16:36:01'),
     (15,'sunerniang','123456','孙二娘',2,'13309090015',2,10900,'15.jpg','2011-05-01','2024-04-11 16:35:33','2024-04-11 16:36:03'),
     (16,'luzhishen','123456','鲁智深',1,'13309090016',2,9600,'16.jpg','2010-01-01','2024-04-11 16:35:33','2024-04-11 16:36:05'),
     (17,'liying','12345678','李应',1,'13309090017',1,5800,'17.jpg','2015-03-21','2024-04-11 16:35:33','2024-04-11 16:36:07'),
     (18,'shiqian','123456','时迁',1,'13309090018',2,10200,'18.jpg','2015-01-01','2024-04-11 16:35:33','2024-04-11 16:36:09'),
     (19,'gudasao','123456','顾大嫂',2,'13309090019',2,10500,'19.jpg','2008-01-01','2024-04-11 16:35:33','2024-04-11 16:36:11'),
     (20,'ruanxiaoer','123456','阮小二',1,'13309090020',2,10800,'20.jpg','2018-01-01','2024-04-11 16:35:33','2024-04-11 16:36:13'),
     (21,'ruanxiaowu','123456','阮小五',1,'13309090021',5,5200,'21.jpg','2015-01-01','2024-04-11 16:35:33','2024-04-11 16:36:15'),
     (22,'ruanxiaoqi','123456','阮小七',1,'13309090022',5,5500,'22.jpg','2016-01-01','2024-04-11 16:35:33','2024-04-11 16:36:17'),
     (23,'ruanji','123456','阮籍',1,'13309090023',5,5800,'23.jpg','2012-01-01','2024-04-11 16:35:33','2024-04-11 16:36:19'),
     (24,'tongwei','123456','童威',1,'13309090024',5,5000,'24.jpg','2006-01-01','2024-04-11 16:35:33','2024-04-11 16:36:21'),
     (25,'tongmeng','123456','童猛',1,'13309090025',5,4800,'25.jpg','2002-01-01','2024-04-11 16:35:33','2024-04-11 16:36:23'),
     (26,'yanshun','123456','燕顺',1,'13309090026',5,5400,'26.jpg','2011-01-01','2024-04-11 16:35:33','2024-04-11 16:36:25'),
     (27,'lijun','123456','李俊',1,'13309090027',5,6600,'27.jpg','2004-01-01','2024-04-11 16:35:33','2024-04-11 16:36:27'),
     (28,'lizhong','123456','李忠',1,'13309090028',5,5000,'28.jpg','2007-01-01','2024-04-11 16:35:33','2024-04-11 16:36:29'),
     (29,'songqing','123456','宋清',1,'13309090029',5,5100,'29.jpg','2020-01-01','2024-04-11 16:35:33','2024-04-11 16:36:31'),
     (30,'liyun','123456','李云',1,'13309090030',NULL,NULL,'30.jpg','2020-03-01','2024-04-11 16:35:33','2024-04-11 16:36:31');

-- 语法:
# 查询多个字段
# select字段1,字段2,字段3 from 表名;

# --查询所有字段(通配符)
# select * from 表名;

# --为查询字段设置别名，as关键字可以省略
# select 字段1 [as_别名1],字段2[as 别名2]from 表名;

# --去除重复记录
# select distinct 字段列表 from 表名;

--  =================== DQL: 基本查询 ======================
-- 1. 查询指定字段 name,entry_date 并返回
select name,entry_date from emp;

-- 2. 查询返回所有字段
select * from emp;

-- 3. 查询所有员工的 name,entry_date, 并起别名(姓名、入职日期)
select name as '姓名',entry_date as '入职日期' from emp;

-- 4. 查询已有的员工关联了哪几种职位(不要重复)
select distinct job from emp;


--  =================== DQL: 条件查询 ======================
-- 条件查询: select 字段列表from表名 where条件列表;

# between ...and :在某个范围之内(含最小、最大值)
# in(...) :在in之后的列表中的值，多选一
# like 占位符 :模糊匹配(_匹配单个字符，%匹配任意个字符)
# is null :是null

-- 1. 查询 姓名 为 柴进 的员工
select * from emp where name = '柴进' ;

-- 2. 查询 薪资小于等于5000 的员工信息
select * from emp where salary <= 5000;

-- 3. 查询 没有分配职位 的员工信息
select * from emp where job is null;

-- 4. 查询 有职位 的员工信息
select * from emp where job is not null;

-- 5. 查询 密码不等于 '123456' 的员工信息
select * from emp where password != 123456;

-- 6. 查询 入职日期 在 '2000-01-01' (包含) 到 '2010-01-01'(包含) 之间的员工信息
select * from emp where entry_date between '2000-01-01' and  '2010-01-01';

-- 7. 查询 入职时间 在 '2000-01-01' (包含) 到 '2010-01-01'(包含) 之间 且 性别为女 的员工信息
select * from emp where entry_date between '2000-01-01' and  '2010-01-01' and  gender = 2;

-- 8. 查询 职位是 2 (讲师), 3 (学工主管), 4 (教研主管) 的员工信息
select * from emp where job = 2 or job =3 or job =4;

-- 9. 查询 姓名 为两个字的员工信息
select * from emp where name like '__';

-- 10. 查询 姓 '李' 的员工信息
select * from emp where name like '李%';

-- 11. 查询 姓名中包含 '二' 的员工信息
select * from emp where name like  '%二%';

--  =================== DQL: 分组查询 ======================



-- 聚合函数: 不参与null值的统计
-- count(字段)
select count(username) from emp;
-- count(*)
select count(*) from emp;
-- count(常量)
select count(1) from emp;
-- 1. 统计该企业员工数量
select count(1) from emp;

-- 2. 统计该企业员工的平均薪资
select avg(salary) from emp;

-- 3. 统计该企业员工的最低薪资
select min(salary) from emp;

-- 4. 统计该企业员工的最高薪资
select max(salary) from emp;

-- 5. 统计该企业每月要给员工发放的薪资总额(薪资之和)
select sum(salary) from emp;




-- 分组
-- 分组查询
# select 字段列表 from 表名[where 条件列表]group by 分组字段名[having 分组后过滤条件];

    #     注意:分组之后的select 后面的字段列表不能随意书写,能写的一般是分组字段+聚合函数
-- 1. 根据性别分组 , 统计男性和女性员工的数量
select gender, count(*) from emp group by gender ;

-- 2. 先查询入职时间在 '2015-01-01' (包含) 以前的员工 , 并对结果根据职位分组 , 获取员工数量大于等于2的职位
select job,count(*) from emp where entry_date <= '2015-01-01' group by job having count(*)>=2;


--  =================== 排序查询 ======================
# 排序查询
# select 字段列表 from 表名[where 条件列表][group by 分组字段名 having 分组后过滤条件]order by 排序字段 排序方式;

# 排序方式:升序(asc)，降序(desc);默认为升序asc，是可以不写的。

-- 1. 根据入职时间, 对员工进行升序排序
select * from emp order by entry_date asc;

-- 2. 根据入职时间, 对员工进行降序排序
select * from emp order by entry_date desc;


-- 3. 根据 入职时间 对公司的员工进行 升序排序 ， 入职时间相同 , 再按照 更新时间 进行降序排序
select * from emp order by entry_date asc , update_time desc;

--  =================== 分页查询 ======================
# 排序查询
# select 字段 from 表名 [where 条件][group by 分组字段 having 过滤条件] [order by 排序字段] limit 起始索引,查询记录数;

-- 1. 从起始索引0开始查询员工数据, 每页展示5条记录
select * from emp limit 5;

-- 2. 查询 第1页 员工数据, 每页展示5条记录
select * from emp limit 0,5;

-- 3. 查询 第2页 员工数据, 每页展示5条记录
select * from emp limit 5,5;

-- 4. 查询 第3页 员工数据, 每页展示5条记录
select * from emp limit 10,5;

-- 页码
-- 起始索引 =( 页码 - 1 ) * 每页展示的记录数


