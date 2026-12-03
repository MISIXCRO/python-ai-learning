# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI
#创建与AI大模型交互的客户端对象(DEEPSEEK_API_KEY环境变量的名字,值就是DEEPSEEK的API_KEY的值)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
#与AI大模型进行交互
print(client.base_url)
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "你是谁"},
    ],
    stream=False,
    temperature = 0.1,
    extra_body={"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)