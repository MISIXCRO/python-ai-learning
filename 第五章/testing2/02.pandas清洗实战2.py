# 零语法提示，按下面 6 条业务要求自己写完：
import pandas as pd

# 读取 dirty_orders.csv，去掉完全重复的订单。------------->查了代码，原因是：读取的语法没有记住df = pd.read_csv("dirty——lead.csv")
df = pd.read_csv("dirty_orders.csv")
# ------------- pd报错了，才发现没有写import pandas as pd
# 查了检验代码，原因：没有记住
print("【原始数据行数】:", len(df))
print("【各列空值统计】:\n", df.isna().sum())
print("-" * 50)
# 剔除两类无效订单：没有金额的、以及状态为 "已取消" 的。
df = df.drop_duplicates()  # ----------------> 删除了重复行
df = df.dropna(subset=["status"])
df = df[df["status"] != "已取消"]
df = df.dropna(subset=["amount"])
df["amount"] = df["amount"].astype(int)  # -----------------> 把金额列统一变成整数（不能带 .0）

# 补齐空缺字段：没填城市的统一写成 "未知城市"，没填备注的统一写成 "无"。
# 把金额列统一变成整数（不能带 .0）。
df = df.fillna({"city": "未知城市", "remark": "无"})
# 新增一列 order_tier：金额 满 5000（含 5000） 标为 "大单"，其余标为 "常规单"。
df["order_tier"] = "常规单"
df.loc[df["amount"] >= 5000, "order_tier"] = "大单"

# 导出两份结果表（均不要带行号索引列，Excel 打开中文不能乱码）：

# clean_orders.csv：上面洗干净后的全部有效订单；
df.to_csv("clean_orders.csv", index=False, encoding="utf-8-sig")

# sh_hz_big_orders.xlsx：只保留 上海或杭州的 "大单"，并按金额从高到低排好序。
huge_city_df = df["city"].isin(["上海", "杭州"])
huge_tier_df = df["order_tier"] == "大单"
sh_hz_big_orders = df.loc[huge_city_df & huge_tier_df]
sh_hz_big_orders = sh_hz_big_orders.sort_values(
    by="amount",
    ascending=False,
) #ascending=False 降序排序，=True 为升序排序
sh_hz_big_orders.to_excel("sh_hz_big_orders.xlsx", index=False)
