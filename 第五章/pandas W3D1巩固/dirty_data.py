import pandas as pd

data = [
    {"id": 1, "city": "北京", "status": "已完成", "amount": 500},
    {"id": 2, "city": "SH", "status": "已取消", "amount": 1200},
    {"id": 3, "city": "上海", "status": "已完成", "amount": 300},
    {"id": 4, "city": "广州", "status": "待支付", "amount": 800},
    {"id": 5, "city": "BJ", "status": "已退款", "amount": 150},
    {"id": 6, "city": "深圳", "status": "已完成", "amount": 2000},
    {"id": 7, "city": "杭州", "status": "测试单", "amount": 9999},
    {"id": 8, "city": "上海", "status": "待发货", "amount": 450},
]
df = pd.DataFrame(data)

# ================= 在下面依次手敲完成 5 个微任务 =================
# 热身观察（不筛选，先看本质）：直接写 print(df["amount"] >= 500) 并运行——亲眼确认一下，单写条件算出来的不是表格，而是一列 True / False 开关。
print(df["amount"] >= 500)
# 任务 1（套上 df[...] 提取行）：把上面那列 True / False 开关塞进 df[...] 里，筛选出 amount >= 500 的订单并打印（预期输出 4 行）。
print(df[df["amount"] >= 500])

# 任务 2（单列批量替换 .replace()）：把 city 列里的 "BJ" 统一替换成 "北京"，"SH" 统一替换成 "上海"（注意：一定要写 df["city"] = ... 接住修改结果）。

df["city"] = df["city"].replace({"BJ": "北京", "SH": "上海"})
print(df["city"])

# 任务 3（正向点名 .isin([...])）：在替换完城市后，筛选出城市在 ["北京", "上海"] 里的所有订单并打印（预期输出 5 行：id 为 1、2、3、5、8）。
df_1 = df[df["city"].isin(["北京", "上海"])]
print(df_1)

# 任务 4（反向排除 ~ + .isin([...]) —— 专治上周痛点）：剔除掉 status 为 ["已取消", "已退款", "测试单"] 的无效订单，把剩下的有效订单存进 valid_df 并打印（预期输出 5 行：id 为 1、3、4、6、8）。
valid_df = df[~df["status"].isin(["已取消", "已退款", "测试单"])]
print(valid_df)

# 任务 5（反向抓异常 ~ + .isin([...])）：假设公司业务目前只覆盖 ["北京", "上海", "深圳"] 三个城市，用一行筛选把不在这三个城市里的异常订单（广州、杭州）捞出来打印（预期输出 2 行：id 为 4、7）。
df_2 = df[~df["city"].isin(["北京", "上海", "深圳"])]
print(df_2)
