# ETL Pipelines

> Module 04: Knowledge Integration — exam weight 10%.

### 6.1 Data Ingestion

```python
from langchain.document_loaders import (
    PyPDFLoader,
    UnstructuredWordDocumentLoader,
    CSVLoader,
    JSONLoader,
    WebBaseLoader
)

class DocumentIngestionPipeline:
    """ETL pipeline for document ingestion"""
    
    def __init__(self, vectorstore, embeddings):
        self.vectorstore = vectorstore
        self.embeddings = embeddings
        self.loaders = {
            ".pdf": PyPDFLoader,
            ".docx": UnstructuredWordDocumentLoader,
            ".csv": CSVLoader,
            ".json": JSONLoader
        }
    
    def ingest_file(self, filepath: str):
        """Ingest single file"""
        ext = os.path.splitext(filepath)[1]
        
        if ext not in self.loaders:
            raise ValueError(f"Unsupported file type: {ext}")
        
        # Load
        loader = self.loaders[ext](filepath)
        documents = loader.load()
        
        # Transform
        documents = self.clean_documents(documents)
        chunks = self.chunk_documents(documents)
        
        # Load to vector store
        self.vectorstore.add_documents(chunks)
        
        return len(chunks)
    
    def clean_documents(self, documents):
        """Clean and preprocess documents"""
        for doc in documents:
            # Remove extra whitespace
            doc.page_content = " ".join(doc.page_content.split())
            
            # Add metadata
            doc.metadata["ingestion_time"] = datetime.now().isoformat()
        
        return documents
    
    def chunk_documents(self, documents):
        """Chunk documents"""
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        return splitter.split_documents(documents)
```

### 6.2 Data Quality Checks

```python
class DataQualityChecker:
    """Validate data quality"""
    
    def check_document(self, document) -> Dict[str, Any]:
        """Run quality checks on document"""
        
        checks = {
            "has_content": len(document.page_content) > 0,
            "min_length": len(document.page_content) >= 100,
            "has_metadata": len(document.metadata) > 0,
            "encoding_valid": self._check_encoding(document.page_content),
            "no_excessive_whitespace": self._check_whitespace(document.page_content)
        }
        
        checks["passed"] = all(checks.values())
        
        return checks
    
    def _check_encoding(self, text: str) -> bool:
        """Check for encoding issues"""
        try:
            text.encode('utf-8')
            return True
        except UnicodeEncodeError:
            return False
    
    def _check_whitespace(self, text: str) -> bool:
        """Check for excessive whitespace"""
        whitespace_ratio = len([c for c in text if c.isspace()]) / len(text)
        return whitespace_ratio < 0.5
```

> 📝 **EXAM TIP**
> 
> ETL pipelines need error handling, data validation, and monitoring. Production systems should log ingestion metrics and handle failures gracefully.

---
