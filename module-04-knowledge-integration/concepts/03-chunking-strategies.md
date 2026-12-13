# Chunking Strategies

> Module 04: Knowledge Integration — exam weight 10%.

### 4.1 Chunking Methods

**Fixed-Size Chunking:**
```python
from langchain.text_splitter import CharacterTextSplitter

splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separator="\n"
)
chunks = splitter.split_text(text)
```

**Recursive Chunking (Recommended):**
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", ". ", " ", ""]  # Try in order
)
chunks = splitter.split_documents(documents)
```

**Semantic Chunking:**
```python
from langchain.text_splitter import SemanticChunker
from langchain.embeddings import NVIDIAEmbeddings

embeddings = NVIDIAEmbeddings(model="nvidia/nv-embed-v1")

splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",  # or "standard_deviation"
    breakpoint_threshold_amount=95
)
chunks = splitter.split_text(text)
```

### 4.2 Chunking Best Practices

| Document Type | Chunk Size | Overlap | Strategy |
|---------------|------------|---------|----------|
| **Technical Docs** | 800-1200 | 200 | Recursive |
| **Legal** | 1500-2000 | 300 | Semantic |
| **Chat Logs** | 500-800 | 100 | Fixed |
| **Code** | 1000-1500 | 200 | Language-aware |
| **Tables** | Keep intact | 0 | Custom |

```python
def smart_chunking(document, doc_type):
    """Choose chunking strategy based on document type"""
    
    if doc_type == "code":
        from langchain.text_splitter import Language, RecursiveCharacterTextSplitter
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=1000,
            chunk_overlap=200
        )
    elif doc_type == "legal":
        splitter = SemanticChunker(embeddings, breakpoint_threshold_amount=90)
    else:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
    
    return splitter.split_documents([document])
```

> 📝 **EXAM TIP**
> 
> Chunk size affects retrieval quality. Too small = loss of context. Too large = irrelevant information. Overlap prevents information loss at boundaries.

---
