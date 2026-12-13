# RAG System - SOLUTION

import math


class DocumentRetriever:
    '''Retrieve relevant documents for a query'''
    def __init__(self, documents):
        self.documents = documents
    
    def retrieve(self, query, top_k=3):
        results = []
        for doc in self.documents:
            if query.lower() in doc.lower():
                results.append(doc)
        return sorted(results, key=len, reverse=True)[:top_k]


class DocumentProcessor:
    '''Process and chunk documents for embedding'''
    def __init__(self, chunk_size=500, chunk_overlap=50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_document(self, content, metadata=None):
        chunks = []
        metadata = metadata or {}
        # Overlapping fixed-size chunks keep each chunk within the configured limit
        step = max(1, self.chunk_size - self.chunk_overlap)
        for i in range(0, len(content), step):
            chunk = content[i:i + self.chunk_size].strip()
            if chunk:
                chunks.append({"content": chunk, "metadata": metadata})
        return chunks


class VectorStore:
    '''Simple vector store for document similarity'''
    def __init__(self):
        self.vectors = []
        self.texts = []
    
    def add(self, vector, text):
        self.vectors.append(vector)
        self.texts.append(text)
    
    def search(self, query_vector, top_k=3):
        # Rank stored vectors by cosine similarity to the query vector
        def cosine_similarity(a, b):
            if not a or not b or len(a) != len(b):
                return 0.0
            dot = sum(x * y for x, y in zip(a, b))
            norm_a = math.sqrt(sum(x * x for x in a))
            norm_b = math.sqrt(sum(y * y for y in b))
            if norm_a == 0 or norm_b == 0:
                return 0.0
            return dot / (norm_a * norm_b)

        similarities = [
            (i, cosine_similarity(query_vector, vector))
            for i, vector in enumerate(self.vectors)
        ]
        ranked = sorted(similarities, key=lambda item: item[1], reverse=True)
        return [(self.texts[i], score) for i, score in ranked[:top_k]]


class RAGSystem:
    '''Complete RAG pipeline'''
    def __init__(self, documents):
        self.processor = DocumentProcessor()
        self.retriever = DocumentRetriever(documents)
        self.vector_store = VectorStore()
    
    def query(self, user_query, top_k=3):
        # Retrieve relevant documents
        retrieved = self.retriever.retrieve(user_query, top_k)
        
        # Add to vector store
        for doc in retrieved:
            embedding = [0.5] * 3  # Placeholder embedding
            self.vector_store.add(embedding, doc)
        
        # Return retrieved context with relevance scores
        results = self.retriever.retrieve(user_query, top_k)
        return f"Retrieved {len(results)} documents: {'; '.join(results)}"


def create_rag_system(documents):
    return RAGSystem(documents)
