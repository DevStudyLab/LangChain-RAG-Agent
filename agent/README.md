# Agent（智能体）学习项目

> 本项目来源于 B站教程：[BV1yjz5BLEoY](https://www.bilibili.com/video/BV1yjz5BLEoY)

## 什么是 Agent

Agent（智能体）是一种能够自主调用工具完成任务的 AI 系统。与 RAG 的被动检索不同，Agent 会分析用户意图，主动选择合适的工具（如知识库检索、天气查询、外部数据查询等）来完成任务。

本项目使用 LangChain 的 **ReAct Agent**（Reason + Act），模型会先思考再行动。

## 项目文件详解

### 模型工厂 `model/factory.py`

采用工厂模式统一管理模型创建：
- `ChatModelFactory` — 通过 ModelScope API 创建 Chat 模型（ChatOpenAI）
- `EmbeddingsFactory` — 创建本地 Embedding 模型（HuggingFaceEmbeddings）

最终导出 `chat_model` 和 `embed_model` 供全局使用。

### 配置管理 `utils/config_handler.py`

使用 YAML 文件管理配置，避免硬编码。加载 4 个配置文件：
- `rag.yml` — 模型名称、API 信息
- `chroma.yml` — 向量库路径、分割参数
- `agent.yml` — Agent 外部数据路径
- `prompts.yml` — 提示词文件路径

### 工具集 `agent/tools/agent_tools.py`

定义了 Agent 可以调用的所有工具（函数），每个工具用 `@tool` 装饰器标注：

| 工具名 | 功能 | 说明 |
|--------|------|------|
| `rag_summarize` | 知识库检索并总结 | 从向量库中检索相关资料，交给 LLM 生成回答 |
| `get_weather` | 查询天气 | 模拟返回，真实项目中可对接天气 API |
| `get_user_location` | 获取用户城市 | 模拟返回，实际可对接 IP 定位 |
| `get_user_id` | 获取用户 ID | 模拟返回 |
| `get_current_month` | 获取当前月份 | 模拟返回 |
| `fetch_external_data` | 查询外部使用记录 | 从 CSV 文件中读取用户的设备使用记录 |
| `fill_context_for_report` | 触发报告场景 | 无实际输出，通过中间件触发提示词切换 |

### 中间件 `agent/tools/middleware.py`

LangChain Agent 的中间件，在工具调用前后和模型生成前插入自定义逻辑：

- **`monitor_tool`**（`@wrap_tool_call`）— 监控每个工具的调用，记录工具名称、传入参数、执行结果。日志方便调试和学习 Agent 的决策过程。
- **`log_before_model`**（`@before_model`）— 每次模型生成前输出日志，记录消息数量和最后一条消息内容。
- **`report_prompt_switch`**（`@dynamic_prompt`）— 动态切换提示词。当 `fill_context_for_report` 工具被调用时，将 runtime context 标记为 `report=True`，下次模型生成前自动切换为报告生成提示词。

### ReAct Agent `agent/react_agent.py`

Agent 的创建入口，使用 `create_agent` 组装：
- `model` — 从模型工厂获取 Chat 模型
- `system_prompt` — 从提示词文件加载系统提示词
- `tools` — 注册所有可用工具
- `middleware` — 注入监控、日志、动态提示词中间件

`execute_stream()` 方法将用户输入转为消息列表，以流式方式输出 Agent 的执行结果。

### Agent 内 RAG `rag/rag_service.py`

Agent 项目内部的 RAG 服务，与 rag 子项目的 RAG 原理相同，但更简洁：
- 接收用户查询 → 从向量库检索 → 拼接 Prompt → LLM 总结回答

### 向量存储 `rag/vector_store.py`

与 rag 子项目的 vector_stores.py 类似，但增加了**自动加载本地文件**的功能：
- 启动时扫描 `data/` 目录下的 txt 和 pdf 文件
- 自动分割、向量化、存入 ChromaDB
- 通过 MD5 去重，已处理的文件不会重复加载

### 提示词加载 `utils/prompt_loader.py`

从 txt 文件读取提示词内容，支持三种提示词：
- `main_prompt.txt` — Agent 的系统提示词（角色定义、行为规范）
- `rag_summarize.txt` — RAG 检索后的总结提示词
- `report_prompt.txt` — 报告生成的专用提示词

### Web 界面 `app.py`

Streamlit 聊天界面，展示对话历史并支持流式输出。

### 配置文件说明

**`config/rag.yml`**
```yaml
chat_model_name: Qwen/Qwen3-235B-A22B-Instruct-2507   # 聊天模型
embedding_model_name: shibing624/text2vec-base-chinese # 向量化模型（本地）
base_url: https://api-inference.modelscope.cn/v1      # API 地址
api_key: xxxxxx                                       # API Key
```

**`config/chroma.yml`**
```yaml
collection_name: agent              # 向量库集合名
persist_directory: chroma_db        # 本地存储路径
k: 3                                # 检索返回 Top-3 文档
data_path: data                     # 知识文件目录
allow_knowledge_file_type: [txt, pdf] # 支持的文件类型
chunk_size: 200                     # 每段文本最大字符数
chunk_overlap: 20                   # 段落重叠字符数
```

## 启动方式

```bash
cd agent
streamlit run app.py
```

知识文件放在 `agent/data/` 目录下，启动时会自动加载。
