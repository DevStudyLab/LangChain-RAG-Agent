"""
工具（Tool）演示
演示：用 @tool 装饰器定义 Agent 可调用的工具
这是 Agent 项目中 agent_tools.py 的基础
"""
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI


# 用 @tool 定义一个工具，description 会告诉 Agent 什么时候调用它
@tool(description="将摄氏度转换为华氏度，接收一个数字参数")
def celsius_to_fahrenheit(celsius: float) -> str:
    f = celsius * 9 / 5 + 32
    return f"{celsius}°C = {f}°F"


@tool(description="计算两个数字的和")
def add(a: int, b: int) -> int:
    return a + b


# 手动调用工具（不经过 Agent）
result = celsius_to_fahrenheit.invoke({"celsius": 25})
print(f"手动调用：{result}")

# 查看工具的元信息
print(f"\n工具名称：{celsius_to_fahrenheit.name}")
print(f"工具描述：{celsius_to_fahrenheit.description}")

# 将工具绑定到模型
tools = [celsius_to_fahrenheit, add]
model_with_tools = ChatOpenAI(
    base_url="https://api-inference.modelscope.cn/v1",
    api_key="ms-08e1f1d9-e1c8-480c-8e9b-fb17f6985713",
    model="Qwen/Qwen3-235B-A22B-Instruct-2507",
).bind_tools(tools)

# 让模型决定是否调用工具
response = model_with_tools.invoke("25摄氏度是多少华氏度？")

print(f"\n模型回复：{response.content}")
if response.tool_calls:
    print(f"\n模型决定调用工具：{response.tool_calls[0]['name']}")
    print(f"传入参数：{response.tool_calls[0]['args']}")
