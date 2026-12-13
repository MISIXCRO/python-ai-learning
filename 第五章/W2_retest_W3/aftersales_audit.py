# 第二步：业务方需求单（客服主管发来的消息）

# “刚从售后系统导出来的 12 月退款工单表 dec_aftersales_tickets.csv，
# 财务拿去入账时直接报错算不出总退款额，
# 我按来源渠道汇总时还发现 ‘App内反馈’被拆成了两行，
# 而且怀疑里面混进了重复单、测试单、甚至有客服手抖退超了原订单金额的异常单。
# 麻烦你在 30 分钟内 用纯 Pandas 帮我查清楚：
#
# 表里到底藏了哪些异常工单（按问题类型打印出对应的 ticket_id）；
#
# 修掉纯格式问题、剔除所有实质异常单和驳回单后，12 月真正有效已退款工单有几笔、总退款金额是多少（有余力的话顺手按 channel 分组算一下各渠道有效退款额）。”
#
# (提示：支持部分退款，即 refund_amount <= order_amount 是合法的；
# 但退款金额超过原单金额属于严重异常。)
import pandas as pd
raw_df = pd.read_csv("dec_aftersales_tickets.csv")
df = raw_df.copy()

# 1.字符错误:‘App内反馈’被拆成了两行
bad_space = df[df["channel"] != df["channel"].str.strip()]
print(f"此处有空行:{bad_space["ticket_id"].tolist()}")
#修复
df["channel"] = df["channel"].str.strip()
# 漏网 1：关键字段缺失（order_id 或 refund_amount 为空）→ 抓出 T3013
bad_missing = df[df["order_id"].isna() | df["refund_amount"].isna()]
print("关键字段缺失:", bad_missing["ticket_id"].tolist())

# 2. 退款项符号不统一 & 混入非数字文字
bad_symbol = df[df["refund_amount"].astype(str).str.contains("¥", na=False)]
print("金额含货币符号:", bad_symbol["ticket_id"].tolist())
df["refund_amount"] = df["refund_amount"].astype(str).str.replace("¥", "", regex=False)

num = pd.to_numeric(df["refund_amount"], errors="coerce")
bad_text = df[raw_df["refund_amount"].notna() & num.isna()]
print("金额混入非数字文字:", bad_text["ticket_id"].tolist())
df["refund_amount"] = num

# 1. 先单独抓带 ¥ 的格式单，并用 .str.replace 洗掉符号
bad_symbol = df[df["refund_amount"].astype(str).str.contains("¥", na=False)]
df["refund_amount"] = df["refund_amount"].astype(str).str.replace("¥", "", regex=False)

# 2. 洗完符号后，再转数字；此时依然转不动的（且原本非空），才是像 "待审核" 这种实质异常单
num = pd.to_numeric(df["refund_amount"], errors="coerce")
bad_text = df[raw_df["refund_amount"].notna() & num.isna()]  # 精准抓出 T3017，进黑名单剔除
df["refund_amount"] = num

#3.查测试单
test_order = df[df["issue_type"] == "内部测试工单"]
print(f"此行测试单:{test_order["ticket_id"].tolist()}")
# 修复
df = df.drop(test_order.index)

#4.重复单
double = df[df.duplicated(keep = "first")]
print(f"此行重复单:{double["ticket_id"].tolist()}")
# 修复
df = df.drop_duplicates(keep="first")

#5.中英不统一
eng_chi = df[~df["status"].isin(["已退款", "已驳回"])]
print("中英不统一:", eng_chi["ticket_id"].unique().tolist())
#修复
df["status"] = df["status"].replace("refunded","已退款")
# print(df["status"].tolist())



# 漏网 2：日期倒挂（退款日期早于申请日期）→ 抓出 T3012
apply_dt = pd.to_datetime(df["apply_date"], errors="coerce")
refund_dt = pd.to_datetime(df["refund_date"], errors="coerce")
bad_date = df[refund_dt < apply_dt]
print("日期倒挂:", bad_date["ticket_id"].tolist())

#6.异常单
#异常单1:退超了原订单金额的异常单
df["refund_amount"] = pd.to_numeric(df["refund_amount"], errors="coerce")
df["refund_amount"] = df["refund_amount"].astype("Int64")
unnormal = df[df["order_amount"] < df["refund_amount"]]
print(f"退超了原订单金额的异常单:{unnormal["ticket_id"].tolist()}")

# 异常单2:删完整行重复后，同一个 ticket_id（或 order_id）只要还出现 >=2 次，就一定是内容冲突
conflict_rows = df[df.duplicated(subset=["ticket_id"], keep=False)]
# 打印冲突单号（加 .unique() 防止同一个单号印两遍）
print("同单号金额冲突:", conflict_rows["ticket_id"].unique().tolist())

#异常单3.(数据打架)
bad_reject = df[(df["status"] == "已驳回") & (df["refund_amount"] > 0)]
print("数据打架:", bad_reject["ticket_id"].tolist())

#异常单4.(退款金额负数)
bad_ref = df[df["refund_amount"]< 0]
print("退款金额负数:", bad_ref["ticket_id"].tolist())

#异常单进黑名单
bad_ids = set(
    conflict_rows["ticket_id"].tolist()
    + bad_ref["ticket_id"].tolist()
    + unnormal["ticket_id"].tolist()
    + bad_reject["ticket_id"].tolist()
    + bad_date["ticket_id"].tolist()
    + bad_missing["ticket_id"].tolist()
    + bad_text["ticket_id"].tolist()
    + test_order["ticket_id"].tolist()
)

# 12 月真正有效已退款工单有几笔、总退款金额是多少
# 把前面抓出的所有实质异常单号放进 bad_ids（如果前面已经从 df 删干净了，就只保留第一个条件）
valid_df = df[(df["status"] == "已退款") & (~df["ticket_id"].isin(bad_ids))]

# 2. 直接算笔数和总额
count = len(valid_df)
total_refund = valid_df["refund_amount"].sum()

print(f"12 月真正有效已退款工单有:{count}笔,总金额为:{total_refund}")
print(valid_df.groupby("channel")["refund_amount"].sum())