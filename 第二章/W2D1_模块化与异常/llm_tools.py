def build_llm_config(model_name, temperature=0.7, max_tokens=1024, **kwargs):
    config = {
        "model_name": model_name,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    config.update(kwargs)
    return config


def sort_models(models):
    """按分数从高到低、同分按价格从低到高排序"""
    return sorted(models, key=lambda item: (-item["score"], item["price"]))


# 只有直接运行 llm_tools.py 时才会执行下面；被 main.py 导入时会自动跳过
if __name__ == "__main__":
    test_cfg = build_llm_config("deepseek-chat", stream=True)
    print("自测输出:", test_cfg)