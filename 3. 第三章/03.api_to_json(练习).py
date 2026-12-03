import json
raw_inquiries = [
    "急急急！我是杭州筑梦设计院的王工，下周三前要上套施工图自动查图的小工具，预算大概五万左右，能私有化部署的话明天就能签合同。",
    "你好，问一下你们那个AI客服系统怎么卖？我们是做跨境电商的，深圳这边，目前还没定具体预算，先发份报价单看看吧，我姓李。",
    "老板让我打听下，有没有能批量审标书的AI？我们上海建工这边的，预算能给到12w，不急，下个月底前上线就行，联系张经理。",
    "在吗？？？发个资料，之前那个太难用了，我要能自动导Excel的，多少钱？"
]
import os
from openai import OpenAI

# 创建与AI大模型交互的客户端对象(DEEPSEEK_API_KEY环境变量的名字,值就是DEEPSEEK的API_KEY的值)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
# 与AI大模型进行交互
results = []
for i, text in enumerate(raw_inquiries, 1):
    print(f"正在处理第 {i} 条询盘...")
    try:
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {"role": "system","content":
                 """
                    你是一个B端客户询盘信息提取助手。请从用户输入的杂乱文本中提取关键信息，并严格只输出纯 JSON 字符串，不要包含 ```json 标记或任何解释文字。
                    必须包含以下 5 个字段（文本中未提及的填 null）：
                    - "contact_name": 联系人姓名或称呼（字符串，如 "王工"）
                    - "company": 公司或机构名称（字符串，如 "杭州筑梦设计院"）
                    - "budget_rmb": 预算金额，统一换算成纯数字（整数，如 50000，未提及填 null）
                    - "is_urgent": 是否加急（布尔值 true 或 false）
                    - "core_need": 核心业务需求一句话总结（字符串）
                 """
                 },
                {"role": "user", "content": text},
            ],
            stream=False,
            temperature=0.1,
        )
        # 1. 拿到模型返回的纯字符串，转成 Python 字典
        raw_text = response.choices[0].message.content
        data = json.loads(raw_text)
        if data.get("budget_rmb") and data["budget_rmb"] >= 30000:
            data["lead_level"] = "高价值客户"
        else:
            data["lead_level"] = "普通询盘"

        results.append(data)
        print(f"第 {i} 条清洗完成！")
    except Exception as e:
        print(f"第 {i} 条处理失败 | 类型: {type(e).__name__} | 原因: {e}")

    # 2. 写入本地 result.json 文件
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"全部处理完毕，共成功保存 {len(results)} 条记录到 result.json！")
