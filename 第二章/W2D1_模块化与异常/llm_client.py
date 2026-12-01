from ctypes import c_int16


class LLMConfig:
    def __init__(self, name , score , price , temperature = 0.7):
        self.name = name
        self.score = score
        self.price = price
        self.temperature = temperature
        if  not (0 <= temperature <= 2) :
            raise ValueError("temperature 必须在 0~2 之间")
    def to_dict(self):
        return {"name": self.name,
                "score": self.score,
                "price": self.price,
                "temperature": self.temperature
                }

if __name__ == "__main__":
    s = LLMConfig("gemini-2.5-pro", 7.5,80000,2)
    print(s.to_dict())
