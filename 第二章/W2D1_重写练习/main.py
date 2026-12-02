from llm_client import LLMConfig
from llm_tools import sort_models

raw_models = [
    {"name": "Model-A", "score": 92, "price": 15.0, "temperature": 0.7},
    {"name": "Model-B", "score": 88, "price": 5.0, "temperature": 3.5},  # 脏数据1：温度超标
    {"score": 90, "price": 10.0, "temperature": 0.5},  # 脏数据2：缺 name
    {"name": "Model-C", "score": 92, "price": 8.0, "temperature": 0.3},
    {"name": "Model-D", "score": 95, "price": 25.0},  # 正常数据：没传温度，用默认 0.7
]






valid_models = []
for item in raw_models:
    try:
        comfig = LLMConfig(**item)
        valid_models.append(comfig.to_dict())
    except Exception as e:
        print(f"跳过脏数据:{e}")
sorted_models = sort_models(valid_models)
print("排序结果:")
for model in sorted_models:
    print(model)
