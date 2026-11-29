#模拟大模型参数配置函数

def build_llm_config(model_name, temperature=0.7, max_tokens=1024, **kwargs):

    config = {
        "model_name": model_name,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    config.update(kwargs)
    return config
s = build_llm_config ("gemini-2.5-pro",stream = True,timeout=30)
print(s)

#游戏角色创建器
def create_character(name, job = "战士", *skills,**kwargs ):
    character = {
        "name": name,
        "job": job,
        "skills": list(skills)
    }
    character.update(kwargs)
    return character
c1 = create_character("亚索")
print(c1)
c2 = create_character("盖伦", "坦克", "沉默", "大宝剑", hp=500, speed=340)
print(c2)
#练习2: 用 lambda 对字典列表排序
models = [
    {"name": "Model-A", "score": 92, "price": 15.0},
    {"name": "Model-B", "score": 88, "price": 5.0},
    {"name": "Model-C", "score": 92, "price": 8.0},
    {"name": "Model-D", "score": 95, "price": 25.0},
]
models.sort(key = lambda item: item["score"], reverse = True)

models.sort(key = lambda item:item["price"])
print(models)
new_list = sorted(models,key = lambda item: item["score"], reverse = True)
print(new_list)
new_list_2 = sorted(models,key = lambda item: item["price"])
print(new_list_2)

#进阶任务（多条件排序）：
# 按 score 从高到低排；如果 score 相同（比如 Model-A 和 Model-C 都是 92 分），再按 price 从低到高排。
# 提示：lambda 可以返回一个元组，比如 lambda item: (-item["score"], item["price"])。
# 期望顺序：Model-D (95) → Model-C (92, 价格8) → Model-A (92, 价格15) → Model-B (88)。
#新列表 = sorted(要排序的数据, key=排序规则, reverse=False)
result = sorted(models, key = lambda item:(-item["score"],item["price"]))
print(result)


