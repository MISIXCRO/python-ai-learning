# from llm_tools import build_llm_config,sort_models
#
# s = build_llm_config("gemini-2.5-pro", stream=True, timeout=30)
# print(s)
#
# models = [
#     {"name": "Model-A", "score": 92, "price": 15.0},
#     {"name": "Model-B", "score": 88, "price": 5.0},
#     {"name": "Model-C", "score": 92, "price": 8.0},
# ]
# print(sort_models(models))

from llm_tools import sort_models
from llm_client import LLMConfig

raw_models = [
    {"name": "Model-A", "score": 92, "price": 15.0, "temperature": 0.7},
    {"name": "Model-B", "score": 88, "price": 5.0, "temperature": 3.5},
    {"score": 95, "price": 25.0, "temperature": 0.5},
    {"name": "Model-C", "score": 92, "price": 8.0, "temperature": 0.3},
]


valid_models = []
for item in raw_models:
    try:
        cfg = LLMConfig(**item)
        valid_models.append(cfg.to_dict())
    except (KeyError, ValueError, TypeError) as e:
        print("跳过脏数据:", e)
print(sort_models(valid_models))




