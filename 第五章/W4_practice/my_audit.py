import pandas as pd
df = pd.read_csv(r"E:\python files\第五章\W4_practice\live_orders.csv")
# print(df.shape)        # (22, 10) —— 行数、列数
# print(df.columns.tolist())  # 列名
# print(df.dtypes)       # 每列类型
# print(df.head())       # 前 5 行
# print(df.isna().sum()) # 每列缺失数
raw_data = df
raw_data = df.copy()
bad_re = df[df.duplicated()]
print(f"重复值: {bad_re}") # 查看重复值(所有的列的数据都重复)
raw_data = df
raw_data = df.copy()

# 1. 重复订单
check_re = df[df.duplicated(subset=['order_id'],keep=False)] # 查看重复值(指定列的数据重复)
print(f"重复订单: {check_re["order_id"].tolist()}")
#删除重复订单
df = df.drop_duplicates(keep="first")

# 8. 空值
bad_empty = df[df["channel"].isna() | df["product"].isna() ]
print(f"有空值的订单: {bad_empty["order_id"].tolist()}")
df = df.drop(bad_empty.index)

# 2. test订单
test_order = df[df["remark"] == "test"]
print(f"test订单: {test_order["order_id"].tolist()}")
df = df.drop(test_order.index)

# 3. channel 空格问题
bad_space = df[df["channel"].notna() & (df["channel"] != df["channel"].str.strip())]
print(f"空格问题的订单: {bad_space["order_id"].tolist()}")
df["channel"] = df["channel"].str.strip()

# 4. unit_price 的格式统一
# df["unit_price"] = df[df["unit_price"].replace("¥","") & df["unit_price"].replace("元","")]
bad_symbol = df[df["unit_price"].astype(str).str.contains("¥", na=False) | df["unit_price"].astype(str).str.contains("元", na=False) ]
print(f"unit_price 的格式有问题的订单: {bad_symbol["order_id"].tolist()}")
df["unit_price"] = df["unit_price"].astype(str).str.replace("¥", "", regex=False)
df["unit_price"] = df["unit_price"].astype(str).str.replace("元", "", regex=False)

# 5. qty负数问题(只剔除,放在待校验的版本)
bad_qty = df[df["qty"]<=0]
print(f"qty有问题的订单: {bad_qty["order_id"].tolist()}")
df = df.drop(bad_qty.index)

# 6. qty * unit_price == paid
valid_math_mask = df["unit_price"].notna() & df["qty"].notna() & df["paid"].notna()
bad_math = df[valid_math_mask & ((df["qty"].astype(float)*df["unit_price"].astype(float)).round(2) != df["paid"].astype(float).round(2))]
print(f"paid值有问题的订单: {bad_math["order_id"].tolist()}")
df = df.drop(bad_math.index)


# 7. order_time < pay_time的问题(只剔除,放在待校验的版本)
apply_dt = pd.to_datetime(df["order_time"], errors="coerce")
refund_dt = pd.to_datetime(df["pay_time"], errors="coerce")
bad_date = df[refund_dt < apply_dt]
print("日期倒挂:", bad_date["order_id"].tolist())
df = df.drop(bad_date.index)


# 9. paid要与status对应
bad_status = df[(df["status"] == "已退款") | (df["status"] == "已取消")]
print("退款和取消的订单:", bad_status["order_id"].tolist())
df = df.drop(bad_status.index)
# 10.order_time 和 pay_time的格式
bad_time = df[df["order_time"].astype(str).str.contains("/", na=False) | df["pay_time"].astype(str).str.contains("/", na=False) ]
print(f"时间表中的格式有问题的订单: {bad_time["order_id"].tolist()}")
df["order_time"] = df["order_time"].str.replace("/", "-")
df["pay_time"] = df["pay_time"].str.replace("/", "-")

#异常订单待人工审核:
bad_data = [
    bad_empty,
    bad_qty,
    bad_status,
    bad_date,
    bad_math,
    test_order
]
print(df)

#做异常表
bad_empty["异常类型"] = "空值"
bad_qty["异常类型"] = "qty<0"
bad_status["异常类型"]="paid未与status对应"
bad_date["异常类型"]="付款日期早于下单日期"
bad_math["异常类型"]="qty * unit_price 不等于 paid"
test_order["异常类型"]="test订单"
bad_all = pd.concat(bad_data, ignore_index = True)
bad_all = bad_all.drop_duplicates(subset=["order_id", "异常类型"])   #← 同一条同类型只留一次
print(bad_all)

df.to_csv(r"E:\python files\第五章\W4_practice\clean_orders.csv", index=False, encoding="utf-8-sig")
bad_all.to_csv(r"E:\python files\第五章\W4_practice\bad_orders.csv", index=False, encoding="utf-8-sig")

import pandas as pd
df = pd.read_csv(r"E:\python files\第五章\W4_practice\clean_orders.csv")
# 每个 channel 的订单数 + GMV（paid 合计）

agg = df.groupby("channel").agg(
    订单数=("order_id", "count"),
    GMV=("paid", "sum"),
)
print(agg)

# 每个 product 的销量（qty 合计）+ 销售额（paid 合计）
avv = df.groupby("product").agg(
    销量=("qty", "sum"),
    销售额=("paid", "sum"),
)
print(avv)

# 退款率：清洗后的 11 行中没有退款单，因此你要自行决定用哪张表计算，并写明理由。
import pandas as pd
df1 = pd.read_csv(r"E:\python files\第五章\W4_practice\live_orders.csv")

df11 = df1["order_id"].count()
print(df11)
df22 = df1[df1["status"] == "已退款"].count()
print(df22["status"])
print(f"退款率为:{df22["status"]/df11*100:.2f}%")
# 异常行清单：列出 order_id 和异常原因，直接使用 bad_all

print(bad_all[["order_id", "异常类型"]].sort_values("异常类型").to_string())
# 金额不一致的行：列出 bad_math 里的那 3 条
kk = bad_all[bad_all["异常类型"]== "qty * unit_price 不等于 paid"]
print(kk)