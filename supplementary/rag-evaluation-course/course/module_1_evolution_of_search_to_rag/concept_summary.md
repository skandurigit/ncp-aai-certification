# Module 1 concept review

MODULE 1: Evolution of Search to RAG Systems
## ONE-PAGE CONCEPT SUMMARY

## KEY CONCEPTS

Classic Search Architecture
  Definition: Traditional search systems that crawl, index, and rank documents based on keyword matching and relevance signals.
  Key Points:
    - Four stages: Crawling → Analysis → Indexing → Ranking
    - Relies on keyword matching and statistical relevance
    - Uses inverted indexes for fast lookup
    - Ranking algorithms often proprietary (closed-source)
  Examples:
    - Google Search (web-scale)
    - Enterprise document search
    - E-commerce product search

BM25 (Best Match 25)
  Definition: A keyword-based ranking algorithm that scores documents based on term frequency, inverse document frequency, and document length normalization.
  Key Points:
    - Probabilistic ranking function
    - Considers term frequency (TF) and inverse document frequency (IDF)
    - Normalizes for document length
    - No understanding of semantic meaning
    - Fast and efficient for exact keyword matches
  Examples:
    - Elasticsearch default ranking
    - Academic paper search
    - Legal document retrieval

Semantic Search
  Definition: Search systems that understand the meaning and context of queries and documents using embeddings and vector similarity.
  Key Points:
    - Uses neural embeddings to represent text as vectors
    - Captures semantic meaning, not just keywords
    - Finds conceptually similar content
    - Handles synonyms and paraphrasing naturally
    - Requires vector stores for efficient retrieval
  Examples:
    - "affordable car" matches "inexpensive vehicle"
    - "machine learning" matches "artificial intelligence"
    - Cross-lingual search (query in English, find Spanish docs)

RAG (Retrieval-Augmented Generation)
  Definition: A system that combines information retrieval with language model generation to produce accurate, grounded responses.
  Key Points:
    - Three stages: Retrieval → Augmentation → Generation
    - Retrieves relevant context from knowledge base
    - Augments LLM prompt with retrieved context
    - Generates response grounded in retrieved information
    - Reduces hallucinations by providing factual context
  Examples:
    - Customer support chatbot with company knowledge base
    - Medical Q&A system with clinical guidelines
    - Code assistant with documentation retrieval

Hybrid Search Systems
  Definition: Enterprise systems that combine multiple search approaches (BM25 + Vector + Re-ranking) to leverage strengths of each method.
  Key Points:
    - Combines keyword and semantic search
    - BM25 for exact matches and rare terms
    - Vector search for semantic similarity
    - Re-ranking stage for final optimization
    - Balances precision and recall
  Examples:
    - Enterprise knowledge management systems
    - E-commerce with filters + semantic search
    - Legal research platforms

Vector Stores
  Definition: Specialized databases optimized for storing and retrieving high-dimensional embedding vectors using approximate nearest neighbor search.
  Key Points:
    - Store embeddings (dense vectors)
    - Fast similarity search using ANN algorithms
    - Support filtering and metadata
    - Horizontal scaling for large datasets
    - Examples: Milvus, Pinecone, Chroma, Weaviate
  Examples:
    - Milvus for billion-scale vector search
    - Pinecone for managed vector database
    - Chroma for lightweight local development

## DECISION FRAMEWORK: When to Use Each Approach
  Exact keyword matching required
    → BM25 (keyword search)
  Rare or technical terms
    → BM25 (keyword search)
  Semantic understanding needed
    → Vector search (semantic)
  Synonyms and paraphrasing
    → Vector search (semantic)
  Cross-lingual search
    → Vector search with multilingual embeddings
  Enterprise with legacy systems
    → Hybrid (BM25 + Vector + Re-ranking)
  Need both precision and recall
    → Hybrid (BM25 + Vector + Re-ranking)
  Question answering with context
    → RAG (Retrieval-Augmented Generation)
  Reduce LLM hallucinations
    → RAG (Retrieval-Augmented Generation)
  Grounded, factual responses
    → RAG (Retrieval-Augmented Generation)

## COMPARISON TABLE
| Aspect          | BM25 (Keyword)      | Semantic Search     | RAG                 |
|-----------------|---------------------|---------------------|---------------------|
| Matching        | Exact keywords      | Semantic meaning    | Context + Generation|
| Synonyms        | No                  | Yes                 | Yes                 |
| Speed           | Very fast           | Fast (with ANN)     | Moderate            |
| Rare terms      | Excellent           | Poor                | Good                |
| Understanding   | None                | High                | Very high           |
| Hallucinations  | N/A                 | N/A                 | Reduced             |
| Use case        | Exact match         | Similarity search   | Q&A, generation     |

## KEY FORMULAS
BM25 Score:
  score(D,Q) = Σ IDF(qi) × (f(qi,D) × (k1 + 1)) / (f(qi,D) + k1 × (1 - b + b × |D|/avgdl))
  where:
    - f(qi,D) = term frequency of qi in document D
    - |D| = document length
    - avgdl = average document length
    - k1, b = tuning parameters (typically k1=1.5, b=0.75)

Vector Similarity (Cosine):
  similarity(A,B) = (A · B) / (||A|| × ||B||)
  Range: [-1, 1], where 1 = identical, 0 = orthogonal, -1 = opposite

## VISUAL DIAGRAMS
See course materials for:
  1. Classic Search Flow (Crawling → Analysis → Indexing → Ranking)
  2. RAG Pipeline (Retrieval → Augmentation → Generation)
  3. Hybrid System Architecture (BM25 + Vector + Re-ranking)

## EXAM RELEVANCE
This module covers:
  - Agent Architecture and Design (15% of NCP-AAI exam)
  - Knowledge Integration and Data Handling (10% of NCP-AAI exam)

Key exam topics:
  - Foundational agent structuring and design
  - Search system evolution and architecture
  - RAG architecture patterns
  - Hybrid system design considerations

## STUDY TIPS
  - Understand when to use each search approach (decision framework)
  - Know the trade-offs: BM25 (fast, exact) vs Vector (semantic, flexible)
  - Remember RAG reduces hallucinations by grounding in retrieved context
  - Practice: Run Notebook 0 to compare search paradigms hands-on
  - Memorize: RAG = Retrieval → Augmentation → Generation
