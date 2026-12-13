# RAG Implementation Lab

# Document retrieval for RAG systems
class DocumentRetriever:
    '''Retrieve relevant documents for a query'''
    def __init__(self, documents):
        self.documents = documents
    
    def retrieve(self, query, top_k=3):
        # Simple keyword-based retrieval
        results = []
        for doc in self.documents:
            if query.lower() in doc.lower():
                results.append(doc)
        return results[:top_k]


# Document processing for embedding
class DocumentProcessor:
    '''Process and chunk documents for embedding'''
    def __init__(self, chunk_size=500, chunk_overlap=50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_document(self, content, metadata=None):
        chunks = []
        # Simple chunking
        for i in range(0, len(content), self.chunk_size - self.chunk_overlap):
            chunk = content[i:i + self.chunk_size]
            if chunk:
                chunks.append({"content": chunk, "metadata": metadata or {}})
        return chunks


# Vector store for similarity search
class VectorStore:
    '''Simple vector store for document similarity'''
    def __init__(self):
        self.vectors = []
        self.texts = []
    
    def add(self, vector, text):
        self.vectors.append(vector)
        self.texts.append(text)
    
    def search(self, query_vector, top_k=3):
        # Simple similarity search (placeholder - returns first N items)
        indices = list(range(min(top_k, len(self.texts))))
        return [(self.texts[i], 1.0 - (i * 0.1)) for i in indices]


# Complete RAG pipeline
class RAGSystem:
    '''Complete RAG pipeline'''
    def __init__(self, documents):
        self.retriever = DocumentRetriever(documents)
        self.vector_store = VectorStore()
    
    def query(self, user_query, top_k=3):
        # Retrieve relevant documents
        retrieved = self.retriever.retrieve(user_query, top_k)
        
        # Add to vector store (simplified)
        for doc in retrieved:
            # In a real system, this would be an embedding
            self.vector_store.add([0.5], doc)
        
        # Return retrieved context
        return f"Based on the context: {'. '.join(retrieved[:2])}"


# Factory function
def create_rag_system(documents):
    return RAGSystem(documents)