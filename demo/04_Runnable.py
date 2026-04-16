"""
Runnable 数据流演示
演示：RunnablePassthrough 和 RunnableLambda 的用法
这是 RAG 项目中最核心的链式数据流技术
"""
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    base_url="https://api-inference.modelscope.cn/v1",
    api_key="ms-08e1f1d9-e1c8-480c-8e9b-fb17f6985713",
    model="Qwen/Qwen3-235B-A22B-Instruct-2507",
)

# RunnablePassthrough：将输入原样传递到下一步
# RunnableLambda：自定义处理函数

def add_reference(text: str) -> str:
    """在文本前后包裹参考资料标记"""
    return f"参考资料：{text}\n\n请根据以上参考资料回答问题。"


def format_prompt(value: dict) -> str:
    """将字典中的问题拼接为完整提示词"""
    return f"用户问题：{value['question']}，{value['reference']}"


# 构建数据流：
# 1. 原始输入经过 Passthrough 保留 question 字段
# 2. reference 字段经过 Lambda 处理加上参考资料标记
# 3. 最后拼接为完整 prompt 交给模型
chain = (
    {
        "question": RunnablePassthrough(),
        "reference": RunnableLambda(lambda x: add_reference(x))
    }
    | RunnableLambda(format_prompt)
    | model
)

result = chain.invoke("什么是 RAG？")
print(result.content)
