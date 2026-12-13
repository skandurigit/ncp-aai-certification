# Hybrid Search

> Module 04: Knowledge Integration — exam weight 10%.

### 5.1 Combining Semantic and Keyword Search

```python
from langchain.retrievers import BM25Retriever, EnsembleRetriever
from langchain.vectorstores import FAISS

# Semantic retriever (vector search)
vectorstore = FAISS.from_documents(documents, embeddings)
semantic_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# Keyword retriever (BM25)
bm25_retriever = BM25Retriever.from_documents(documents)
bm25_retriever.k = 5

# Ensemble retriever (hybrid)
ensemble_retriever = EnsembleRetriever(
    retrievers=[semantic_retriever, bm25_retriever],
    weights=[0.7, 0.3]  # 70% semantic, 30% keyword
)

# Query
results = ensemble_retriever.get_relevant_documents(
    "NVIDIA TensorRT optimization"
)
```

### 5.2 Reranking

```python
from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import LLMChainExtractor

# Base retriever
base_retriever = vectorstore.as_retriever(search_kwargs={"k": 10})

# Reranker using LLM
compressor = LLMChainExtractor.from_llm(llm)

# Compression retriever
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=base_retriever
)

# Returns fewer, more relevant documents
compressed_docs = compression_retriever.get_relevant_documents(
    "How to optimize inference?"
)
```

> 📝 **EXAM TIP**
> 
> Hybrid search combines strengths: semantic for meaning, keyword for exact matches. Reranking improves precision by filtering initial results.

---
