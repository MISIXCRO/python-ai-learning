class LLMConfig:
    def __init__(self, name, score, price, temperature=0.7):
        if not (0 <= temperature <= 2):
            raise ValueError("temperature必须在0~2之间")
        self.name = name
        self.score = score
        self.price = price
        self.temperature = temperature

    def to_dict(self):
        return {"name": self.name,
                "score": self.score,
                "price": self.price,
                "temperature": self.temperature
                }