# RAG Fundamentals

> Module 04: Knowledge Integration — exam weight 10%.

### 1.1 Why Knowledge Integration?

**Knowledge integration** enables agents to access external information beyond their training data.

**Key Benefits:**
- **Up-to-date Information**: Access current data without retraining
- **Domain Expertise**: Leverage specialized knowledge bases
- **Factual Grounding**: Reduce hallucinations with source attribution
- **Scalability**: Add knowledge without model fine-tuning
- **Privacy**: Keep sensitive data separate from model weights

### 1.2 Knowledge Integration Patterns

| Pattern | Description | Use Case | Latency |
|---------|-------------|----------|---------|
| **RAG** | Retrieve then generate | Q&A, summarization | Medium |
| **Semantic Search** | Vector similarity only | Document discovery | Low |
| **Hybrid Search** | Combine semantic + keyword | Precise retrieval | Medium |
| **Knowledge Graph** | Structured relationships | Complex reasoning | Low-Medium |
| **SQL/Database** | Structured queries | Analytics, reporting | Low |

```mermaid
graph TB
    Query[User Query] --> Embedding[Generate Query Embedding]
    
    Embedding --> VectorSearch[Vector Search]
    Embedding --> KeywordSearch[Keyword Search]
    
    VectorSearch --> Hybrid[Hybrid Ranking]
    KeywordSearch --> Hybrid
    
    Hybrid --> Rerank[Reranking]
    Rerank --> Context[Retrieved Context]
    
    Context --> LLM[LLM Generation]
    Query --> LLM
    
    LLM --> Response[Final Response]
    
    style VectorSearch fill:#90EE90
    style KeywordSearch fill:#87CEEB
    style LLM fill:#FFD700
```

> 📝 **EXAM TIP**
> 
> Understand when to use each pattern. RAG for generation tasks, semantic search for discovery, hybrid for precision, knowledge graphs for relationships.


---

---

### 2.1 RAG Architecture

**Retrieval-Augmented Generation (RAG)** combines information retrieval with text generation.

**Core Components:**
1. **Document Loader**: Ingest documents
2. **Text Splitter**: Chunk documents
3. **Embedding Model**: Convert text to vectors
4. **Vector Store**: Store and search embeddings
5. **Retriever**: Find relevant chunks
6. **LLM**: Generate response with context

### 2.2 Implementing Basic RAG

```python
from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import NVIDIAEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# 1. Load documents
loader = PyPDFLoader("knowledge_base.pdf")
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""]
)
chunks = text_splitter.split_documents(documents)

# 3. Create embeddings with NVIDIA
embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embed-v1",
    nvidia_api_key="your-api-key"
)

# 4. Create vector store
vectorstore = FAISS.from_documents(chunks, embeddings)

# 5. Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5}
)

# 6. Create RAG chain
llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",  # stuff, map_reduce, refine, map_rerank
    retriever=retriever,
    return_source_documents=True
)

# Query
result = qa_chain({"query": "What is RAG?"})
print(f"Answer: {result['result']}")
print(f"Sources: {len(result['source_documents'])} documents")
```

### 2.3 Advanced RAG Patterns

**Multi-Query RAG:**
```python
from langchain.retrievers.multi_query import MultiQueryRetriever

# Generate multiple query variations
multi_query_retriever = MultiQueryRetriever.from_llm(
    retriever=vectorstore.as_retriever(),
    llm=llm
)

# Retrieves using multiple query formulations
docs = multi_query_retriever.get_relevant_documents(
    "How does vector search work?"
)
```

**Parent Document Retriever:**
```python
from langchain.retrievers import ParentDocumentRetriever
from langchain.storage import InMemoryStore

# Store full documents separately
store = InMemoryStore()

# Retrieve small chunks but return full parent documents
parent_retriever = ParentDocumentRetriever(
    vectorstore=vectorstore,
    docstore=store,
    child_splitter=RecursiveCharacterTextSplitter(chunk_size=400),
    parent_splitter=RecursiveCharacterTextSplitter(chunk_size=2000)
)
```

> 📝 **EXAM TIP**
> 
> Know the four chain types: stuff (simple), map_reduce (parallel), refine (iterative), map_rerank (scored). Stuff is fastest but limited by context window.

---
