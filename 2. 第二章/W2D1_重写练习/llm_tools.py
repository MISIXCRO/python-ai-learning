def sort_models(model_list):
    return sorted(model_list, key=lambda item: (-item["score"], item["price"]))
