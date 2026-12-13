# Lab 01: RAG Implementation

## Objective
Implement the retrieval, chunking, vector search, and query stages of a retrieval-augmented generation pipeline.

## Setup
```bash
cd module-04-knowledge-integration
python -m pytest labs/lab-01-rag-implementation/tests/ -v
```

## Instructions
1. Review `concepts/01-rag-fundamentals.md` and the RAG notebook.
2. Implement the stubs in `starter-code/rag_system.py`.
3. Run the tests after each stage: retriever, processor, vector store, end-to-end query.
4. Compare with `solution/rag_system_solution.py` after attempting the exercise.

## What You'll Learn
- How keyword retrieval and top-k selection work
- How chunk size and overlap affect document splitting
- How cosine similarity ranks vectors
- How a RAG system composes retrieval and context construction

## Expected Behavior
- `DocumentRetriever` returns matching documents truncated to `top_k`.
- `DocumentProcessor` produces chunks that respect the configured size limit and carry metadata.
- `VectorStore.search` ranks stored texts by cosine similarity.
- `RAGSystem.query` reports the number of retrieved documents and their content.
