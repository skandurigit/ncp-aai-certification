# Vector Databases

> Module 04: Knowledge Integration — exam weight 10%.

### 3.1 Vector Database Comparison

| Database | Type | Strengths | Use Case |
|----------|------|-----------|----------|
| **FAISS** | In-memory | Fast, simple | Development, small datasets |
| **Milvus** | Distributed | Scalable, production-ready | Large-scale production |
| **Chroma** | Embedded | Easy setup, persistent | Small-medium production |
| **Pinecone** | Cloud | Managed, scalable | Cloud-native apps |
| **Weaviate** | Hybrid | GraphQL, multimodal | Complex queries |

### 3.2 Milvus Configuration

```python
from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType
from langchain.vectorstores import Milvus
from langchain.embeddings import NVIDIAEmbeddings

# Connect to Milvus
connections.connect(
    alias="default",
    host="localhost",
    port="19530"
)

# Define schema
fields = [
    FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
    FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=1024),
    FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=65535)
]

schema = CollectionSchema(fields, description="Document embeddings")

# Create collection
collection = Collection(name="documents", schema=schema)

# Create index for fast search
index_params = {
    "metric_type": "L2",
    "index_type": "IVF_FLAT",
    "params": {"nlist": 1024}
}
collection.create_index(field_name="embedding", index_params=index_params)

# Use with LangChain
embeddings = NVIDIAEmbeddings(model="nvidia/nv-embed-v1")

vectorstore = Milvus(
    embedding_function=embeddings,
    collection_name="documents",
    connection_args={"host": "localhost", "port": "19530"}
)

# Add documents
vectorstore.add_texts(
    texts=["Document 1 text", "Document 2 text"],
    metadatas=[{"source": "doc1.pdf"}, {"source": "doc2.pdf"}]
)

# Search
results = vectorstore.similarity_search("query", k=5)
```

### 3.3 Optimization Strategies

**Indexing:**
- **IVF (Inverted File)**: Partition space, fast search
- **HNSW (Hierarchical NSW)**: Graph-based, high recall
- **PQ (Product Quantization)**: Compressed, memory-efficient

**Configuration:**
```python
# HNSW for high accuracy
hnsw_params = {
    "metric_type": "L2",
    "index_type": "HNSW",
    "params": {
        "M": 16,  # Number of connections
        "efConstruction": 200  # Build-time search depth
    }
}

# IVF_PQ for large scale
ivf_pq_params = {
    "metric_type": "L2",
    "index_type": "IVF_PQ",
    "params": {
        "nlist": 1024,  # Number of clusters
        "m": 8,  # Subquantizers
        "nbits": 8  # Bits per subquantizer
    }
}
```

> 📝 **EXAM TIP**
> 
> HNSW for accuracy, IVF for speed, PQ for memory. Understand trade-offs: accuracy vs. speed vs. memory.

---
