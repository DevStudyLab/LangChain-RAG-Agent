"""
最基础的 Model 调用
演示：直接发送消息给大模型并获取回答
"""
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    base_url="https://api-inference.modelscope.cn/v1",
    api_key="ms-08e1f1d9-e1c8-480c-8e9b-fb17f6985713",
    model="Qwen/Qwen3-235B-A22B-Instruct-2507",
)

# invoke：同步调用，等待完整回答
response = model.invoke("用一句话介绍什么是大语言模型")
print(f"完整回答：{response.content}")
print(f"\nToken 用量：{response.usage_metadata}")
