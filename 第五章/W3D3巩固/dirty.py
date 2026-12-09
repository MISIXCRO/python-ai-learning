import pandas as pd

raw_data = [
    {"sku": "M01", "warehouse": "上海仓",   "unit_price": "120",   "qty": 5, "total": "600"},
    {"sku": "M02", "warehouse": " 深圳仓 ", "unit_price": "¥80",   "qty": 4, "total": "320"},
    {"sku": "M03", "warehouse": "杭州仓 ",  "unit_price": "200",   "qty": 3, "total": "待报价"},
    {"sku": "M04", "warehouse": "上海仓",   "unit_price": "150元", "qty": 2, "total": "300"},
    {"sku": "M05", "warehouse": "深圳仓",   "unit_price": "90",    "qty": 5, "total": None},
    {"sku": "M06", "warehouse": "杭州仓",   "unit_price": "¥300",  "qty": 2, "total": "600"},
    {"sku": "M07", "warehouse": "上海仓 ",  "unit_price": "100",   "qty": 4, "total": "4000"},
    {"sku": "M08", "warehouse": "深圳仓",   "unit_price": "50",    "qty": 6, "total": "300"},
]

raw_df = pd.DataFrame(raw_data)
df = raw_df.copy()

# 任务 1：抓并洗「隐形空格」
# 需求：
# 1.先找出 warehouse（仓库）列里首尾藏了空格的行，打印出它们的 sku 列表；然后再把 warehouse 整列的空格洗干净。
# 验收：抓出的 sku 必须是 ['M02', 'M03', 'M07']。
bad_space = df[df["warehouse"] != df["warehouse"].str.strip()]
print("仓库含空格:", bad_space["sku"].tolist())

df ['warehouse']= df['warehouse'].str.replace(" ", "")
print(df ['warehouse'])

# 任务 2：抓并洗「带符号的单价」，强转真数字
# 需求：
# 1.先找出 unit_price（单价）列里直接转不成数字的异常行，打印出它们的 sku 列表；
# 2.接着把这列里的 ¥ 和 元 全部清掉，并真正转成数字类型覆写回原列（小心别踩“删完符号还是文字”的坑）。
# 验收：抓出的 sku 必须是 ['M02', 'M04', 'M06']；
# 洗净转数字后，打印整列 unit_price 的总和，必须等于 1090（如果印出了一长串拼接文字，说明还没转成数字）。
bad_figure = pd.to_numeric(df["unit_price"],errors="coerce")
bad_figures = df[bad_figure.isna()]
print(bad_figures["sku"].tolist())
df ["unit_price"] = df['unit_price'].str.replace("¥" , "")
df ["unit_price"] = df['unit_price'].str.replace("元" , "")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
print("单价总和:", df["unit_price"].sum())

# 任务 3：精准揪出 total 里的「混入文字」（绝不能误伤真缺值）
# 需求：
# 1.total 列里既有写着 "待报价" 的文字污染，也有原本就缺值的 None。
# 2.请你只抓出“原本有内容、但转不成数字”的那一行，打印出 sku 列表；
# 抓完之后，把 total 整列强转成数字类型覆写回去。
# 验收：抓出的 sku 必须刚好只有 ['M03']（如果把 M05 也抓进来了，说明条件写宽了）。
bad_total = pd.to_numeric(df["total"],errors="coerce")
bad_totals = df[bad_total.isna() & (df["total"].notna())]
print(bad_totals["sku"].tolist())
df["total"] = pd.to_numeric(df["total"], errors="coerce")
print(df["total"].tolist())

# 任务 4：算术复核 + 分仓汇总（收口串联）
# 需求：
#1. 在 total 不为空的行中，找出 单价 × 数量 != 总价 的算术错误行，打印出 sku 列表。
#2. 剔除掉 total 为空的行以及上面抓出的算术错误行，统计剩余有效记录的总条数、有效总金额，以及按 warehouse 分组的有效总金额。
# 验收：算术错误行：['M07']；
# 有效记录：5 条，有效总金额：2120 元；
# 按仓库汇总：上海仓 900、深圳仓 620、杭州仓 600（正好只有 3 个仓库，不会出现带空格的幽灵仓）。
bad_wrong = df[(df["unit_price"] * df["qty"] != df["total"]) & (df["total"].notna())]
print(bad_wrong["sku"].tolist())
valid_df = df[(df["total"].notna())&(df["unit_price"] * df["qty"] == df["total"])]
print("有效条数:",len(valid_df))
print("有效金额:",valid_df["total"].sum())
print(valid_df.groupby("warehouse")["total"].sum())