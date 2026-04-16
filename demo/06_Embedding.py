"""
向量化（Embedding）演示
演示：将文本转换为高维向量，并计算文本之间的相似度
这是 RAG 知识库存储和检索的核心原理
"""
from langchain_community.embeddings import HuggingFaceEmbeddings

# 使用本地中文向量模型（首次运行会自动下载，约 400MB）
print("加载 Embedding 模型...")
embeddings = HuggingFaceEmbeddings(model_name="shibing624/text2vec-base-chinese")

# 将单段文本转换为向量
query_vector = embeddings.embed_query("扫地机器人")
print(f"向量维度：{len(query_vector)}")
print(f"向量前5维：{query_vector[:5]}\n")

# 批量转换多段文本
texts = [
    "扫地机器人适合小户型使用",
    "今天天气真不错",
    "推荐一款性价比高的扫拖一体机",
    "红烧肉的做法是什么",
]
doc_vectors = embeddings.embed_documents(texts)

# 计算查询与每段文档的相似度（余弦相似度）
def cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    norm1 = sum(a * a for a in v1) ** 0.5
    norm2 = sum(b * b for b in v2) ** 0.5
    return dot / (norm1 * norm2)

print("查询：扫地机器人\n")
for text, vec in zip(texts, doc_vectors):
    score = cosine_similarity(query_vector, vec)
    print(f"  [{score:.4f}] {text}")

print("\n相似度越高，说明语义越接近 —— 这就是向量检索的原理")
