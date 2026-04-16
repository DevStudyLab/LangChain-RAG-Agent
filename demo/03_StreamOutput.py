from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import (
    PromptTemplate,
    ChatPromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    base_url="https://api-inference.modelscope.cn/v1",
    api_key="ms-08e1f1d9-e1c8-480c-8e9b-fb17f6985713",
    model="Qwen/Qwen3-235B-A22B-Instruct-2507",
)

# prompt = PromptTemplate.from_template(
#     "你需要根据会话历史来回答用户问题。对话历史：{history_messages}，用户提问：{input_messages}，请回答。"
# )
prompt = ChatPromptTemplate(
    [
        ("system", "你需要根据会话历史来回答用户问题。对话历史："),
        MessagesPlaceholder("history_messages"),
        ("human", "请回答：{input_messages}"),
    ]
)
str_parser = StrOutputParser()


def print_prompt(full_prompt):
    print("=" * 20)
    print(full_prompt.to_string())
    return full_prompt


base_chain = prompt | print_prompt | model | str_parser

store = {}


def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


conversation_chain = RunnableWithMessageHistory(
    base_chain,
    get_history,
    input_messages_key="input_messages",
    history_messages_key="history_messages",
)

if __name__ == "__main__":
    session_config = {
        "configurable": {
            "session_id": "user_001",
        }
    }

    conversation_chain.invoke({"input_messages": "小明有一只虎"}, session_config)
    conversation_chain.invoke({"input_messages": "小红有一只龙"}, session_config)
    final_response = conversation_chain.invoke(
        {"input_messages": "总计几只动物"}, session_config
    )
    print("=" * 20, "\n", final_response)
