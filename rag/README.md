# RAG（检索增强生成）学习项目

> 本项目来源于 B站教程：[BV1yjz5BLEoY](https://www.bilibili.com/video/BV1yjz5BLEoY)

## 什么是 RAG

RAG（Retrieval-Augmented Generation，检索增强生成）是一种结合向量检索与大语言模型的技术。传统的 LLM 只能根据训练时的记忆回答问题，而 RAG 允许你提供外部知识文档，模型会先从这些文档中检索相关信息，再生成回答。

简单理解：**给大模型外挂一个知识库**。

## 项目文件详解

### 配置文件 `config_data.py`

整个项目的配置中心，包含：
- 向量数据库路径（ChromaDB）
- 文本分割参数（chunk_size、chunk_overlap、分隔符）
- 模型名称（Chat 模型、Embedding 模型）
- API 认证信息（base_url、api_key）

### 知识库服务 `knowledge_base.py`

负责将文本内容转化为向量并存储到 ChromaDB 中。核心流程：

1. **MD5 去重** — 计算文本的 MD5 哈希值，避免重复内容多次入库
2. **文本分割** — 使用 `RecursiveCharacterTextSplitter` 将长文本按自然段落分割成小块（每块约 1000 字符）
3. **向量化** — 使用 `HuggingFaceEmbeddings`（text2vec-base-chinese 本地模型）将每段文字转换为高维向量
4. **存入数据库** — 将向量和元数据（文件名、创建时间等）写入 ChromaDB

### 向量存储 `vector_stores.py`

ChromaDB 的封装类，提供：
- `get_retriever()` — 返回一个检索器，接收查询文本并返回最相似的文档片段

### RAG 核心 `rag.py`

RAG 的核心链路 `RagService`，将多个组件串联成一条执行链：

```
用户提问 → 检索器查找相似文档 → 格式化检索结果
    → 拼入 Prompt（参考资料 + 历史对话 + 用户问题）
    → ChatOpenAI 生成回答 → 解析输出
```

关键技术点：
- **RunnablePassthrough** — 将用户输入原样传递
- **RunnableLambda** — 自定义数据处理函数
- **RunnableWithMessageHistory** — 自动管理对话历史，实现多轮对话
- **stream()** — 流式输出，逐字显示回答过程

### 会话历史 `file_history_store.py`

实现 `BaseChatMessageHistory` 接口，将对话历史以 JSON 格式存储到本地文件。每个 session_id 对应一个独立文件，支持：
- 添加新消息（`add_messages`）
- 读取历史消息（`messages`）
- 清空历史（`clear`）

### Web 界面

| 文件 | 功能 |
|------|------|
| `app_file_upload.py` | 上传页面：通过 Streamlit 文件上传组件接收 TXT 文件，调用知识库服务入库 |
| `app_chat.py` | 聊天页面：展示历史消息 + 用户输入框 + 流式输出回答 |

## 启动方式

```bash
# 1. 进入 rag 目录
cd rag

# 2. 启动知识库上传页面
streamlit run app_file_upload.py

# 3. 上传 TXT 文件后，再开一个终端启动聊天页面
streamlit run app_chat.py
```
