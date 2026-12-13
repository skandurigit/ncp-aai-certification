# Module 1: Evolution of Search to RAG Systems

## Slide 1: Module 1: Evolution of Search to RAG Systems

Understanding the Journey from Traditional Search to Modern RAG

Learning Objectives:
• Understand classic search architecture
• Compare BM25 vs semantic search paradigms
• Explore enterprise hybrid systems
• Learn when to use each approach

**Visual Notes:** Title slide with course branding and module icon

**Speaker Notes:** Welcome students. This module covers 30-45 minutes. Set expectations for hands-on notebook at the end.

---

## Slide 2: Classic Search Architecture

The Traditional Search Pipeline:

1. Crawling: Discover and fetch web pages
2. Analysis: Extract text and metadata
3. Indexing: Build inverted index structures
4. Ranking: Score and order results


```mermaid
graph LR
    A[Web Pages] --> B[Crawler]
    B --> C[Analyzer]
    C --> D[Indexer]
    D --> E[Index Storage]
    F[User Query] --> G[Ranking Engine]
    E --> G
    G --> H[Ranked Results]
```


**Visual Notes:** Show data flow from web pages through to ranked results

**Speaker Notes:** Emphasize that this architecture dominated for decades. Google, Bing, etc. all use variations of this.

---

## Slide 3: BM25: The Keyword Ranking Algorithm

Best Match 25 (BM25) - Industry Standard

Key Characteristics:
• Term frequency (TF): How often does term appear?
• Inverse document frequency (IDF): How rare is the term?
• Document length normalization
• Tunable parameters (k1, b)

Strengths: Fast, interpretable, works well for exact matches
Limitations: No semantic understanding, synonym problems

**Visual Notes:** Show BM25 formula with color-coded components

**Speaker Notes:** BM25 is still widely used in production. It's not obsolete - it's complementary to semantic search.

---

## Slide 4: The Semantic Search Revolution

From Keywords to Meaning

Semantic Search Capabilities:
• Understand query intent, not just keywords
• Handle synonyms and paraphrases
• Capture contextual meaning
• Multi-dimensional similarity matching

Powered by: Embedding models + Vector stores


```mermaid
graph TB
    A[Query: 'car repair'] --> B[Embedding Model]
    B --> C[Vector: [0.2, 0.8, ...]]
    D[Documents] --> E[Embedding Model]
    E --> F[Vector Store]
    C --> G[Similarity Search]
    F --> G
    G --> H[Results: 'automobile maintenance', 'vehicle service']
```


**Visual Notes:** Contrast with BM25 - show how semantic search finds 'automobile maintenance' for 'car repair'

**Speaker Notes:** This is the key innovation. Embeddings capture meaning in high-dimensional space.

---

## Slide 5: BM25 vs Semantic Search: When to Use Each

Decision Framework:

Use BM25 When:
• Exact keyword matching is critical (legal, compliance)
• Query contains specific identifiers (product codes, IDs)
• Low latency is paramount
• Interpretability is required

Use Semantic Search When:
• Natural language queries
• Synonym and paraphrase handling needed
• Conceptual similarity matters
• Multi-language support required

**Visual Notes:** Side-by-side comparison table with checkmarks

**Speaker Notes:** Most production systems use BOTH. This isn't either/or - it's about combining strengths.

---

## Slide 6: Enterprise Hybrid Systems

The Best of Both Worlds

Hybrid Architecture Components:
1. BM25 Retrieval: Fast keyword matching
2. Vector Search: Semantic understanding
3. Re-ranking: LLM-based relevance scoring

Benefits:
• Precision of keyword search
• Recall of semantic search
• Flexibility to tune for specific use cases


```mermaid
graph TB
    A[User Query] --> B[BM25 Search]
    A --> C[Vector Search]
    B --> D[Candidate Set 1]
    C --> E[Candidate Set 2]
    D --> F[Merge & Deduplicate]
    E --> F
    F --> G[Re-ranking Model]
    G --> H[Final Ranked Results]
```


**Visual Notes:** Show parallel paths merging into re-ranker

**Speaker Notes:** This is what you'll see in production. Companies like Google, Microsoft use hybrid approaches.

---

## Slide 7: From Search to RAG: The Next Evolution

Retrieval-Augmented Generation (RAG)

Key Innovation: Combine retrieval with generation

RAG Pipeline:
1. Retrieve: Find relevant documents (BM25/Vector/Hybrid)
2. Augment: Add retrieved context to prompt
3. Generate: LLM produces informed response

Why RAG?
• Reduces hallucinations
• Grounds responses in facts
• Enables knowledge updates without retraining


```mermaid
graph LR
    A[User Question] --> B[Retrieval System]
    B --> C[Relevant Documents]
    C --> D[Augmented Prompt]
    A --> D
    D --> E[LLM Generator]
    E --> F[Grounded Response]
```


**Visual Notes:** Highlight the augmentation step - this is what makes RAG different from pure search

**Speaker Notes:** RAG is the foundation of modern AI assistants. ChatGPT with web search, Perplexity, etc.

---

## Slide 8: RAG Architecture Deep Dive

Three-Stage Pipeline:

Stage 1: Retrieval
• Query understanding and expansion
• Similarity search in vector store
• Candidate document selection

Stage 2: Augmentation
• Context assembly and formatting
• Prompt engineering
• Token budget management

Stage 3: Generation
• LLM inference
• Response synthesis
• Citation and source attribution

**Visual Notes:** Three-column layout showing each stage with icons

**Speaker Notes:** Understanding these stages is critical for debugging. Most failures happen in retrieval, not generation.

---

## Slide 9: Enterprise Considerations

Real-World Challenges:

• Legacy Systems: Can't replace existing BM25 overnight
• Hybrid Requirements: Need both keyword and semantic
• Scale: Millions of documents, thousands of queries/sec
• Latency: Sub-second response times
• Cost: Embedding and LLM inference costs
• Compliance: Data privacy, regulatory requirements

Solution: Gradual migration with hybrid approaches

**Visual Notes:** Show enterprise architecture diagram with legacy and modern components

**Speaker Notes:** This is why we focus on hybrid systems. Pure semantic search isn't always the answer.

---

## Slide 10: Hands-On: Notebook 0

Search Paradigm Comparison Exercise

You will:
• Implement BM25 search on sample dataset
• Implement vector search with NVIDIA NIM embeddings
• Build hybrid search with re-ranking
• Compare results on identical queries

Key Learning:
• See strengths and weaknesses of each approach
• Understand when to use which method
• Debug intentional bugs in the implementation

**Visual Notes:** Screenshot of notebook interface

**Speaker Notes:** Give students 20-25 minutes for this exercise. Circulate to help with bugs.

---

## Slide 11: Module 1 Summary

Key Takeaways:

✓ Classic search uses BM25 for keyword matching
✓ Semantic search uses embeddings for meaning
✓ Hybrid systems combine both approaches
✓ RAG adds generation to retrieval
✓ Enterprise systems need gradual migration strategies

Next Module: Embeddings and Vector Stores
• Deep dive into embedding models
• Vector store configuration
• Chunking strategies

**Visual Notes:** Summary slide with checkmarks and forward arrow

**Speaker Notes:** Take questions. Preview next module. 5-minute break before Module 2.

---
