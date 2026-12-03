import json
import os
from plistlib import InvalidFileException

from openai import OpenAI

# === 1. 固定外壳：客户端初始化（无需改动） ===
client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# === 2. 测试数据：3 条电商差评（无需改动） ===
raw_reviews = [
    "刚穿了两天鞋底就开胶了，质量太差劲了，赶紧给我退货退款！",
    "物流慢得要死，等了一个礼拜才到，不过衣服面料摸着还行，先凑合穿吧。",
    "什么破玩意儿，根本没法用，避雷！！！",
]

# === 3. 核心业务区：请合上参考代码，自己动手补全以下 4 步 ===
# TODO 1: 定义一个空列表，用来装洗出来的字典
raw_list = []

# TODO 2: 用 for 循环遍历 raw_reviews
for i, text in enumerate(raw_reviews):
    # TODO 3: 在循环里写上 try...except 异常捕获（出错时打印错误类型和原因）
    try:
        # TODO 4: 在 try 里面完成以下动作：
        #   (a) 调用 client.chat.completions.create（model="deepseek-flash", temperature=0.1）
        #       写好 system 提示词，要求 DeepSeek 只输出纯 JSON，包含 3 个字段：
        #       - "product_issue": 核心吐槽的问题（字符串，第3条没说清具体问题填 null）
        #       - "want_refund": 是否要求退款/退货（布尔值 true 或 false）
        #       - "anger_score": 情绪愤怒程度打分（1~5 的整数）
        #   (b) 用 json.loads() 把模型返回的文本转成字典
        #   (c) 加一条 Python 硬代码规则：如果 want_refund 为 True 或者 anger_score >= 4，
        #       给字典新增键值对 "action": "紧急人工介入"，否则为 "常规客服跟进"
        #   (d) 把处理好的字典 append 进你的结果列表里

        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {"role": "system", "content":
                    """
                    只输出纯 JSON，包含 3 个字段：
                    - "product_issue": 核心吐槽的问题（字符串，第3条没说清具体问题填 null）
                    - "want_refund": 是否要求退款/退货（布尔值 true 或 false）
                    - "anger_score": 情绪愤怒程度打分（1~5 的整数）
                    """
                 },

                {"role": "user", "content": text},
            ],
            stream=False,
            temperature = 0.1,
        )

        raw_text = response.choices[0].message.content
        data = json.loads(raw_text)
        if data["want_refund"] == True or data["anger_score"] >= 4:
            data["action"] =  "紧急人工介入"
        else:
            data["action"] = "常规客服跟进"
        raw_list.append(data)
        print(f"第 {i} 条清洗完成！")
    except Exception as e:
        print(f"第 {i} 条处理失败 | 类型: {type(e).__name__} | 原因: {e}")
# === 4. 固定外壳：统一落盘保存（把下面第一个参数改成你的结果列表变量名即可） ===
with open("reviews_result.json", "w", encoding="utf-8") as f:
    json.dump(raw_list, f, ensure_ascii=False, indent=2)

print("差评清洗完毕，已保存至 reviews_result.json！")
