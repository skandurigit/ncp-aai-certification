# Tests for RAG Implementation

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from rag_system import (
    DocumentRetriever,
    DocumentProcessor,
    VectorStore,
    RAGSystem,
    create_rag_system,
)


DOCUMENTS = [
    "NVIDIA NIM provides optimized inference microservices for production agents.",
    "Retrieval augmented generation combines document retrieval with language generation.",
    "Vector databases store embeddings and support similarity search at scale.",
]


class TestDocumentRetriever:
    def test_retrieve_matching_document(self):
        retriever = DocumentRetriever(DOCUMENTS)
        results = retriever.retrieve("NVIDIA")
        assert len(results) == 1
        assert "NVIDIA" in results[0]

    def test_retrieve_respects_top_k(self):
        retriever = DocumentRetriever(DOCUMENTS)
        results = retriever.retrieve("a", top_k=1)
        assert len(results) == 1

    def test_retrieve_no_match(self):
        retriever = DocumentRetriever(DOCUMENTS)
        assert retriever.retrieve("quantum") == []


class TestDocumentProcessor:
    def test_chunk_document_returns_metadata(self):
        processor = DocumentProcessor(chunk_size=60, chunk_overlap=10)
        chunks = processor.chunk_document(
            "First sentence. Second sentence. Third sentence.", {"source": "test"}
        )
        assert len(chunks) >= 1
        assert all(chunk["metadata"]["source"] == "test" for chunk in chunks)
        assert all(chunk["content"] for chunk in chunks)

    def test_chunk_size_is_bounded(self):
        processor = DocumentProcessor(chunk_size=50, chunk_overlap=0)
        chunks = processor.chunk_document("word " * 100)
        assert all(len(chunk["content"]) <= 60 for chunk in chunks)


class TestVectorStore:
    def test_add_and_search_orders_by_similarity(self):
        store = VectorStore()
        store.add([1.0, 0.0], "first")
        store.add([0.0, 1.0], "second")
        results = store.search([0.9, 0.1], top_k=2)
        assert results[0][0] == "first"
        assert results[0][1] > results[1][1]

    def test_search_respects_top_k(self):
        store = VectorStore()
        for i in range(5):
            store.add([1.0, float(i)], f"doc-{i}")
        assert len(store.search([1.0, 0.0], top_k=3)) == 3

    def test_search_empty_store(self):
        assert VectorStore().search([1.0, 0.0]) == []


class TestRAGSystem:
    def test_query_returns_retrieved_documents(self):
        rag = RAGSystem(DOCUMENTS)
        answer = rag.query("NVIDIA")
        assert "Retrieved 1 documents" in answer
        assert "NVIDIA" in answer

    def test_query_no_matches(self):
        rag = RAGSystem(DOCUMENTS)
        answer = rag.query("unknown-topic")
        assert "Retrieved 0 documents" in answer

    def test_factory(self):
        rag = create_rag_system(DOCUMENTS)
        assert isinstance(rag, RAGSystem)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
