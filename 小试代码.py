# 给一个 DataFrame，筛出「金额>5000 且城市是上海」的行
import pandas as pd

df = pd.DataFrame({
    "order_id": ["O001", "O002", "O003", "O004", "O005", "O006"],
    "customer": ["张三", "李四", "王五", "赵六", "钱七", "孙八"],
    "city":     ["上海", "杭州", "北京", "上海", "杭州", "深圳"],
    "amount":   [8500, 1200, 15000, 6000, 5000, 3200],
    "status":   ["已完成", "已完成", "已取消", "已完成", "已完成", "已完成"],
    "remark":   ["需开专票", None, "客户改单", "加急", None, "常规采购"],
})



#
# 任务 1 · 每个城市的订单总额
# 代码块

# 用 for 循环，算出每个城市的 amount 总和，输出成字典。
# 不用 groupby。
# 期望：{"上海": 14500, "杭州": 6200, "北京": 15000, "深圳": 3200}
# 提示：你需要一个空字典 + 遍历 + 判断键在不在。
# for:
total = {}
for i , row in df.iterrows():
    city = row["city"]
    amount = row["amount"]
    if city in total:
        total[city] = total[city]+amount
    else:
        total[city] = amount
print(total)

# get:
total = {}
for i , row in df.iterrows():
    city = row["city"]
    amount = row["amount"]
    total[city] = total.get(city,0) +amount
print(total)

# 1.1判断每个城市的订单量:
#for循环:
total= {}
for i , row in df.iterrows():
    city = row["city"]
    amount = row["amount"]
    if city in total:
        total[city]  = total[city] +1
    else:
        total[city] = 1
print(total)

# get():
total = {}
for i , row in df.iterrows():
    total [row["city"]] = total.get(row["city"],0)+1 #学习
print(total)

#pandas: value_counts() = 「统计每个值出现了几次」
print(df["city"].value_counts().to_dict())

# 任务 2 · 金额最高的订单
# 代码块
# 用 for 循环找出 amount 最大的那一行，打印订单号和金额。
# 不许用 max()。
max_amount = 0
max_order = ""
for i,item in df.iterrows():
    if item["amount"]>max_amount:
        max_amount= item["amount"]
        max_order = item["order_id"]
print(max_order,max_amount)

# 任务 3 · 已完成订单的平均金额
# 代码块
# 只算 status == "已完成" 的，保留 2 位小数。
df_sum=0
n= 0
df_status = df[df["status"] == "已完成"]
for i ,item in df_status.iterrows():
    df_sum = item["amount"]+df_sum
    n = n+1
avg_status = round(df_sum/n,2)
print(avg_status)

# .mean() 就是「平均值」。 加上显示：
print(f"{df[df['status'] == '已完成']['amount'].mean():.2f}")   # 4780.00


# 任务 4 · 删掉已取消的订单
# 代码块
# 用布尔索引生成一个新的干净的 df，原来的 df 不能被改。
# 然后分别打印两个 df 的行数，证明原 df 还在。
bad_order = df[df["status"] == "已取消"]
print(bad_order)
df_clean = df[~(df["status"] == "已取消")]
print(df_clean)
print(len(df))
print(len(df_clean))


# 练习 1 · 类型转换兜底（10 分钟）
# python

data = ["85", "92", "abc", "78", None, "90", "  87  "]

# 要求：
# 1. 把每个元素转成 int
# 2. 转换失败的，记到 failed = [] 里
# 3. 最后打印：成功几个、失败几个、成功的总和
# 期望输出大致是：
# 代码块
# 成功 5 个，失败 2 个，总和 432
# 注意 None 和 "abc" 会报不同的错——int(None) 是 TypeError，int("abc") 是 ValueError。
