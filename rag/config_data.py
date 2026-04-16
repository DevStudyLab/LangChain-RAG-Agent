
md5_path = "./md5.text"

# Chroma
collection_name="rag"
persist_directory="./chroma_db"

# spliter
chunk_size= 1000
chunk_overlap= 100
separators =["\n\n","\n",".","!","?","。","！","？"," ",""]

max_spliter_char_number= 1000  # 文本分割阈值

# 相似度K值
similarity_threshold =1     # 检索返回匹配的文档数量

# Embedding 本地模型（无需API Key）
embedding_model_name="shibing624/text2vec-base-chinese"

# Chat 模型（ModelScope API）
chat_model_name="Qwen/Qwen3-235B-A22B-Instruct-2507"
base_url="https://api-inference.modelscope.cn/v1"
api_key="ms-08e1f1d9-e1c8-480c-8e9b-fb17f6985713"

#
session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}