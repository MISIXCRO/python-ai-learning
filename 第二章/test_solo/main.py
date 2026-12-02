from llm_tools import sort_models
from llm_client import LLMConfig

raw_tasks = [
    {"task_id": "T1", "tokens": 500, "priority": 2, "prompt": "提取合同金额"},
    {"task_id": "T2", "tokens": 9000, "priority": 1, "prompt": "超长文本"},  # 脏数据1：tokens 超出 1~4000
    {"tokens": 300, "priority": 3, "prompt": "漏掉编号"},                   # 脏数据2：缺 task_id
    {"task_id": "T3", "tokens": 200, "priority": 1, "prompt": "总结差评"},
    {"task_id": "T4", "tokens": 800, "prompt": "默认优先级"},                # 正常：没传 priority，默认 3
]

valid_models = []
for item in raw_tasks:
    try:
        comfig = LLMConfig(**item)
        valid_models.append(comfig.to_dict())
    except Exception as e:
        print(f"跳过脏数据:{e}")
sorted_models = sort_models(valid_models)
print("排序结果:")
for model in sorted_models:
    print(model)
