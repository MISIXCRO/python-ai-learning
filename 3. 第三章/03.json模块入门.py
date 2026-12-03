#json文件的写入和读取：
# 序列化：json.jump()
#写入json文件：
import json

obj = {
    "name": "Jiii",
    "age": 24,
    "gender": "男",
    "hobbies": ["reading", "swimming"]
}
with open("resource/session.json", "w",encoding = "utf-8") as f:
    # 序列化
    # ensure_ascii 默认为True； ensure_ascii=False中文输出
    # indent x == 缩进x个空格
    json.dump(obj, f, ensure_ascii=False, indent=2)

#写入json文件：
# 反序列化：json.load()
# import json
with open("resource/session.json", "r",encoding="utf-8") as f:
    obj = json.load(f)
    print(obj) #反序列化














import json
import os


from openai import OpenAI


client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

raw_reviews = [
    "刚穿了两天鞋底就开胶了，质量太差劲了，赶紧给我退货退款！",
    "物流慢得要死，等了一个礼拜才到，不过衣服面料摸着还行，先凑合穿吧。",
    "什么破玩意儿，根本没法用，避雷！！！",
]

raw_list = []


for i, text in enumerate(raw_reviews):

    try:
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

with open("reviews_result.json", "w", encoding="utf-8") as f:
    json.dump(raw_list, f, ensure_ascii=False, indent=2)

print("差评清洗完毕，已保存至 reviews_result.json！")
