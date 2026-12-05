import json
import pandas as pd

#业务需求单（来自仓库主管老王）
# “这是 12 月的《采购入库结算单》dec_procurement_audit.csv（共 22 行），
# 发给财务打款前你帮我用脚本做个全量体检。我刚在 Excel 里瞄了一眼发现两个怪事：
# ① 汇总各仓库金额时，‘深圳仓’莫名其妙被拆成了两行；
# ② 总额列直接报错算不了总和。
# 你把里面所有隐藏的格式坑、重复坑、逻辑坑全给我揪出来，
# 然后算清真正有效已入库的有几笔、一共该给供应商结算多少钱。”


# 读取数据
raw_data = pd.read_csv("dec_procurement_audit.csv")#原始数据备份
df = pd.read_csv("dec_procurement_audit.csv")
#分析错误:
#1. supplier_id 或 total_cost 为空数据问题 #
#2. warehouse的空格问题 #
#3. unit_cost格式问题 #
#4. qty 和 total_cost 的负数问题
#5. total_cost的核对中问题 #
#6. order_date日期与arrive_date日期问题
#7. status中英文不一致问题 #
#8. status 已取消 且 total_cost > 0
#9. 订单重复问题:所以都一样 #
#10. 单号相同但金额冲突 #
#11. 内部测试行 #
#12.total_cost计算问题

#记录错误
#2. warehouse的空格问题
bad_space = df[df["warehouse"] != df["warehouse"].str.strip()]
print("仓库含空格:", bad_space["warehouse"].tolist())
#清洗干净列表1
df["warehouse"] = df["warehouse"].str.strip()

#3. unit_cost格式问题
#把unit_cost里的东西转成数字-存到临时变量里
cost_num = pd.to_numeric(df["unit_cost"], errors="coerce")
# 谁变成了空值 NaN，谁就是混了符号/非数字的脏行！
bad_format = df[cost_num.isna()]
print("符号错误:",bad_format["po_id"].tolist())
#清洗干净列表2
df['unit_cost'] = df['unit_cost'].str.replace('¥', '')
df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")#将'250'这个字符串转变为250 int

#7. status中英文不一致问题
bad_status = df[~df["status"].isin(["已入库", "已取消"])]
print("状态中英混杂:", bad_status["po_id"].tolist())
#清洗干净列表3
df["status"] = df["status"].replace("completed","已入库")

#5. total_cost的核对中问题
cost_n = pd.to_numeric(df["total_cost"], errors="coerce")
# 条件 A：原本不是空的 → df["total_cost"].notna()
# 条件 B：强转数字后变空了 → total_num.isna()
bad_check = df[(cost_n.isna()) & (df["total_cost"].notna())]
print("有订单在核对中:",bad_check["po_id"].tolist())
#清洗干净列表4
df["total_cost"] = cost_n

#STEP 2 : 重复与缺失
#9. 订单重复问题:所以都一样
bad_data = df[df.duplicated(keep="first")]
print("重复订单:",bad_data["po_id"].tolist())
#清洗干净列表5
df = df.drop_duplicates(keep="first")

#10. 单号相同但金额冲突
bad_datas = df[df.duplicated(subset=["po_id"], keep=False)]
print("同单号金额冲突订单:",bad_datas["po_id"].tolist())
#清洗干净列表6
df = df.drop_duplicates(keep="first")

#1. supplier_id 或 total_cost 为空数据问题
cond_missing = (df["supplier_id"].isna()) | (df["total_cost"].isna())
missing_rows = df[cond_missing]
print("关键字段缺失:", missing_rows["po_id"].tolist())
#清洗干净列表7
df = df.drop_duplicates(keep="first")

#11. 内部测试行
bad_test = df[
    (df["item_name"].str.contains("测试", na=False))
    | (df["supplier_id"].str.contains("TEST", case=False, na=False))
]
print("内部测试物料:", bad_test["po_id"].tolist())
#清洗干净列表8
# 算术核对：单价 * 数量 != 总金额
valid_math_mask = df["unit_cost"].notna() & df["qty"].notna() & df["total_cost"].notna()
bad_math = df[valid_math_mask & ((df["unit_cost"] * df["qty"]) != df["total_cost"])]
print("算术不一致:", bad_math["po_id"].tolist())

#6. order_date 与 arrive_date 日期问题：到货早于下单（先转成 datetime 再比大小）
order_dt = pd.to_datetime(df["order_date"], errors="coerce")
arrive_dt = pd.to_datetime(df["arrive_date"], errors="coerce")
bad_date = df[order_dt.notna() & arrive_dt.notna() & (arrive_dt < order_dt)]
print("到货早于下单:", bad_date["po_id"].tolist())

# #8. status 已取消 且 total_cost > 0（合法取消单金额应为 0 或空，>0 属于异常）
bad_cancel = df[(df["status"] == "已取消") & (df["total_cost"].notna()) & (df["total_cost"] > 0)]
print("已取消但有正金额:", bad_cancel["po_id"].tolist())

# 9B. 同单号冲突（删掉整行完全重复后，同一 po_id 出现 >= 2 次，keep=False 把两条全捞出）
bad_conflict = df[df.duplicated(subset=["po_id"], keep=False)]
print("同单号冲突:", bad_conflict["po_id"].unique().tolist())

# #1. supplier_id 或 total_cost 为空
bad_missing = df[(df["supplier_id"].isna()) | (df["total_cost"].isna())]
print("关键字段缺失:", bad_missing["po_id"].tolist())

# --- Step 5：汇总黑名单与最终平账 ---

# 收集所有“实质业务异常单号”进 bad_ids（不包含纯格式/空格类已清洗项，除非它本身也命中了逻辑异常）
bad_ids = set(
    bad_conflict["po_id"].tolist()
    + bad_missing["po_id"].tolist()
    + bad_test["po_id"].tolist()
    + bad_math["po_id"].tolist()
    + bad_date["po_id"].tolist()
    + bad_cancel["po_id"].tolist()
)

# 筛出“状态为已入库、关键金额完整、且不在 bad_ids 黑名单中”的有效结算订单
clean_settled_df = df[
    (df["status"] == "已入库")
    & (df["total_cost"].notna())
    & (~df["po_id"].isin(bad_ids))
]

print("黑名单单号:", sorted(bad_ids))
print(f"有效已入库结算单数: {len(clean_settled_df)} 笔")
print(f"有效总结算金额: {clean_settled_df['total_cost'].sum():.2f} 元")