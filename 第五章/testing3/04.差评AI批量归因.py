import json
import pandas as pd
from pygments import highlight

# 读取数据
df = pd.read_csv("dirty_reviews.csv")
# 剔除重复数据
df = df.drop_duplicates()
# keep='last' 保留重复值最后一行; keep='first' 保留重复值第一行;
df = df.drop_duplicates(subset=['review'], keep='first')
# 删掉空数据
df = df.dropna()  # 删除缺失值所在行
df = df.dropna(subset=["review"])
df = df[df["product"] != "测试商品"]  # 过滤掉测试商品


# 调用deepseek
import os
from openai import OpenAI

# 创建与AI大模型交互的客户端对象(DEEPSEEK_API_KEY环境变量的名字,值就是DEEPSEEK的API_KEY的值)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
issue_types = []
risk_levels = []
summaries = []
# 与AI大模型进行交互
for idx, row in df.iterrows():
    # TODO 3: 在循环里写上 try...except 异常捕获（出错时打印错误类型和原因）
    try:
        response = client.chat.completions.create(

            model="deepseek-flash",
            messages=[
                {"role": "system", "content": """
                1.issue_type：主因分类，必须且只能从 ["产品质量", "物流包装", "漏发配件", "服务售后"] 中选一个；
                2.risk_level：合规/客诉风险评级，涉及人身安全、虚假宣传或扬言平台投诉的标为 "高风险"，其余标为 "普通"；
                3.summary：一句话核心痛点总结（不超过 15 字）。
                4.只返回纯 JSON 对象，不要多余文字
                """
                 },
                {"role": "user", "content": row["review"]},
            ],
            stream=False,
            temperature=0.1,
        )
        print(response.choices[0].message.content)
        raw_text = response.choices[0].message.content
        data = json.loads(raw_text)
        issue_types.append(data["issue_type"])
        risk_levels.append(data["risk_level"])
        summaries.append(data["summary"])

    except Exception as e:
        print(f"评论 {row['review_id']} 处理失败 | 原因: {e}")
        issue_types.append("解析失败")
        risk_levels.append("解析失败")
        summaries.append("解析失败")
df["issue_type"] = issue_types
df["risk_level"] = risk_levels
df["summary"] = summaries
#导出 analyzed_reviews.xlsx
df.to_excel("analyzed_reviews.xlsx", index=False)
#按 issue_type 分组统计并筛出打印 "高风险"
high_risk_df = df[df["risk_level"] == "高风险"]
print(high_risk_df)
print(df.groupby("issue_type")["review_id"].count())
