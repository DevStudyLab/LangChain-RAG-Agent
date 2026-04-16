"""
文本分割演示
演示：RecursiveCharacterTextSplitter 将长文本分割为小片段
这是 RAG 知识库上传环节的核心操作
"""
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 模拟一段长文本
text = """
RAG（Retrieval-Augmented Generation）是一种结合检索与大模型的技术。
传统的语言模型只能根据训练数据中的记忆来回答问题。

RAG 则不同，它分为两个阶段：
第一阶段是检索，将用户问题向量化后，从知识库中查找最相似的文档片段。
第二阶段是生成，将检索到的文档和用户问题一起发送给大模型，让模型基于参考资料生成回答。

这样做的好处是，模型不会凭空编造信息，而是基于你提供的真实资料作答。
同时，你可以随时更新知识库，而无需重新训练模型。

在实际应用中，RAG 被广泛用于智能客服、企业内部问答、文档检索等场景。
"""

# 创建文本分割器
splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,        # 每段最大 150 字符
    chunk_overlap=20,      # 相邻段落重叠 20 字符
    separators=["\n\n", "\n", "。", "，", " ", ""],  # 按此顺序尝试分割
)

# 执行分割
chunks = splitter.split_text(text)

print(f"原文总长度：{len(text)} 字符")
print(f"分割后片段数：{len(chunks)} 段\n")

for i, chunk in enumerate(chunks):
    print(f"--- 第 {i+1} 段（{len(chunk)} 字符） ---")
    print(chunk)
    print()
