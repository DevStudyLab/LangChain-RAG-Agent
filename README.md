# LangChain 学习项目

> 本项目来源于 B站教程：[黑马程序员大模型RAG与Agent智能体项目实战教程](https://www.bilibili.com/video/BV1yjz5BLEoY)

基于 LangChain + Chroma + ModelScope 的学习项目，包含 **RAG（检索增强生成）** 和 **Agent（智能体）**
两个子项目，帮助初学者理解大语言模型应用开发的核心概念。

## 目录结构

```
├── demo/                          # LangChain 基础示例（7个）
│   ├── 01_SimpleModel.py          #   最基础的模型调用
│   ├── 02_ChatHistory.py          #   链式调用 + 会话记忆
│   ├── 03_StreamOutput.py         #   流式输出 + 历史消息注入
│   ├── 04_Runnable.py             #   RunnablePassthrough + RunnableLambda 数据流
│   ├── 05_TextSplitter.py         #   文本分割器
│   ├── 06_Embedding.py            #   向量化与相似度计算
│   └── 07_Tool.py                 #   @tool 工具定义与绑定
├── rag/                           # RAG 项目（详见 rag/README.md）
│   ├── config_data.py             #   全局配置（模型、参数）
│   ├── knowledge_base.py          #   知识库服务（文本分割、向量化、MD5去重）
│   ├── vector_stores.py           #   向量存储服务（ChromaDB 封装）
│   ├── rag.py                     #   RAG 核心（检索 + Prompt + LLM 链）
│   ├── file_history_store.py      #   文件形式的会话历史存储
│   ├── app_file_upload.py         #   Streamlit 页面：知识库上传
│   └── app_chat.py                #   Streamlit 页面：智能客服聊天
├── agent/                         # Agent 项目（详见 agent/README.md）
│   ├── app.py                     #   Streamlit 页面：智能体聊天界面
│   ├── agent/                     #   Agent 核心逻辑
│   │   ├── react_agent.py         #   ReAct Agent 创建与流式执行
│   │   └── tools/                 #   Agent 工具集
│   ├── model/                     #   模型工厂
│   │   └── factory.py             #   Chat/Embedding 模型封装
│   ├── rag/                       #   Agent 内的 RAG 服务
│   │   ├── rag_service.py         #   RAG 总结服务
│   │   └── vector_store.py        #   向量存储与文件加载
│   ├── config/                    #   YAML 配置文件
│   └── utils/                     #   工具模块
└── README.md
```

## 技术栈

| 模块        | 技术                                     |
|-----------|----------------------------------------|
| LLM       | Qwen3-235B（通过 ModelScope API）          |
| Embedding | text2vec-base-chinese（本地运行，无需 API Key） |
| 向量数据库     | ChromaDB                               |
| 应用框架      | LangChain                              |
| Web 界面    | Streamlit                              |

## 快速开始

### 1. 环境准备

```bash
# 创建虚拟环境（可选）
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install langchain-core langchain-community langchain-openai langchain-chroma langchain-text-splitters sentence-transformers streamlit chromadb langgraph
```

### 2. 配置 API Key

编辑配置文件，填入你的 ModelScope API Key：

- `rag/config_data.py` — RAG 项目
- `agent/config/rag.yml` — Agent 项目

> API Key 获取方式：注册 [ModelScope](https://modelscope.cn) 账号 → 个人设置 → API Token

## 子项目

| 项目        | 说明                            | 快速启动                                  |
|-----------|-------------------------------|---------------------------------------|
| **rag**   | RAG 检索增强生成：上传文档后基于知识库问答       | 详见 [rag/README.md](rag/README.md)     |
| **agent** | ReAct 智能体：自动调用工具完成任务          | 详见 [agent/README.md](agent/README.md) |
| **demo**  | LangChain 基础示例：链式调用、会话记忆、流式输出 | 进入 demo 目录运行 `python xxx.py`          |
