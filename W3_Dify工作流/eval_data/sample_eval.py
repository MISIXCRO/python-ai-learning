import pandas as pd

SRC = r"E:\python files\W3_Dify工作流\eval_data\online_shopping_10_cats\online_shopping_10_cats.csv"
OUT = r"E:\python files\W3_Dify工作流\eval_data\eval_raw_30.csv"

df = pd.read_csv(SRC)
print("总行数:", len(df))
print("label 分布:", df["label"].value_counts().to_dict())

# 只要负向评论
neg = df[df["label"] == 0]
print("负向评论:", len(neg))

# 按品类分层：10 个品类各抽 3 条 = 30 条
parts = []
for cat, g in neg.groupby("cat"):
    parts.append(g.sample(3, random_state=42))
sample = pd.concat(parts, ignore_index=True)
print("抽到:", len(sample), "条，品类：", sample["cat"].value_counts().to_dict())

# 组装 Eval 表（期望列先空着，明天人工填）
eval_df = pd.DataFrame({
    "id": [f"R{i+1:02d}" for i in range(len(sample))],
    "feedback_text": sample["review"].astype(str).str.strip(),
    "channel": "App内反馈",
    "vip_level": "普通用户",
    "expected_category": "",
    "expected_priority": "",
    "actual_category": "",
    "actual_priority": "",
    "hit": "",
    "note": "",
})
eval_df.to_csv(OUT, index=False, encoding="utf-8-sig")
print("已保存:", OUT)
print(eval_df.head(3).to_string())