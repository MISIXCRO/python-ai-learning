import pandas as pd

# 实用小配置：让终端 print(df) 时完整显示所有列，不折叠成 ...
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# === 步骤 1：读取脏表并体检（相当于 ipynb 第 1 格） ===
df = pd.read_csv("dirty_leads.csv")
print("【原始数据行数】:", len(df))
print("【各列空值统计】:\n", df.isna().sum())
print("-" * 50)

# === 步骤 2：干掉重复行、无需求废行、测试账号（相当于 ipynb 第 2 格） ===
# TODO 2.1: 用 df = df.drop_duplicates() 删除完全重复的行
# TODO 2.2: 用 df = df.dropna(subset=["note"]) 删除 note 为空的废行
# TODO 2.3: 用 df = df[df["industry"] != "测试"] 过滤掉测试账号

df = df.drop_duplicates()
df = df.dropna(subset=["note"])
df = df[df["industry"] != "测试"]

# 写完可以先取消下面这行注释，点运行看看是不是剩 6 行了：
print("【过滤后剩余行数】:", len(df))

# === 步骤 3：填补业务空值（相当于 ipynb 第 3 格） ===
# TODO 3: 用 fillna() 分别把缺失的 company 填成 "未知公司"、contact 填成 "未知联系人"、budget 填成 0
df = df.fillna( {"company" : "未知公司","contact" :"未知联系人","budget" : 0})

# 提示：可以一次性传字典 df = df.fillna({"company": "未知公司", ...})
print("【补完空值后的表格】:\n", df)

# === 步骤 4：新增业务打标列 "lead_level"（相当于 ipynb 第 4 格） ===
# TODO 4: 预算 >= 40000 标为 "高价值客户"，其余标为 "普通询盘"
# 提示：最直观的写法是用 df["lead_level"] = "普通询盘"，再把满足条件的行改掉：
df["lead_level"] = "普通询盘"
df.loc[df["budget"] >= 40000, "lead_level"] = "高价值客户"

# === 步骤 5：筛选高价值客户并按预算降序排序（相当于 ipynb 第 5 格） ===
# TODO 5: 筛出 lead_level == "高价值客户"，用 sort_values(by="budget", ascending=False) 排序，存进 vip_df
vip_df = df.loc[df["lead_level"] == "高价值客户"]
vip_df = vip_df.sort_values(by="budget", ascending=False)
print("【高价值客户表】:\n", vip_df)

# === 步骤 6：导出干净的 CSV 和 Excel（相当于 ipynb 第 6 格） ===
# TODO 6.1: df.to_csv("clean_leads.csv", index=False, encoding="utf-8-sig")
# TODO 6.2: vip_df.to_excel("vip_leads.xlsx", index=False)
df.to_csv("clean_leads.csv", index=False, encoding="utf-8-sig")
vip_df.to_excel("vip_leads.xlsx", index=False)
print("清洗完成！已导出 clean_leads.csv 和 vip_leads.xlsx")
