class LLMConfig:
    def __init__(self, task_id, tokens, prompt, priority=3):
        if not (1 <= tokens <= 4000):
            raise ValueError("tokens必须在1~4000之间")
        self.task_id = task_id
        self.tokens = tokens
        self.priority = priority
        self.prompt = prompt

    def to_dict(self):
        return {"task_id": self.task_id,
                "tokens": self.tokens,
                "priority": self.priority,
                "prompt": self.prompt
                }