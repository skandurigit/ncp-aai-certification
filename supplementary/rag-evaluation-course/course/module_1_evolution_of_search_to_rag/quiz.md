# Module 1 quiz

## Description

This quiz tests your understanding of the evolution from traditional search to RAG systems, including BM25 keyword search, semantic search with embeddings, hybrid search architectures, and the key differences between search and RAG. 

Topics covered:
- Classic search architecture (crawling, indexing, ranking)
- BM25 vs semantic search comparison
- Hybrid search systems with fusion and re-ranking
- RAG architecture and use cases
- Decision frameworks for choosing search approaches


Time limit: 30 minutes
Passing score: 6/8 (75%)
Question types: Multiple choice with detailed explanations

## Rubric

### Rubric id

module_1_quiz_rubric

### Criteria

#### Understanding

##### Points

8

##### Description

Demonstrates understanding of search evolution and RAG concepts

### Total points

8

### Passing score

6

## Time limit minutes

30

## Question 1

What is the primary limitation of BM25 keyword-based search that semantic search addresses?

- BM25 is too slow for large-scale applications
- BM25 cannot handle synonyms and paraphrasing
- BM25 requires expensive GPU hardware
- BM25 cannot rank documents by relevance

## Question 2

In a hybrid search system, what is the purpose of the re-ranking stage?

- To combine results from BM25 and vector search
- To apply a more sophisticated model to refine the top candidates
- To remove duplicate documents from results
- To convert documents into embeddings

## Question 3

What is the key difference between RAG and traditional search systems?

- RAG uses embeddings while search uses keywords
- RAG returns generated answers while search returns documents
- RAG is faster than traditional search
- RAG does not require an index

## Question 4

When would you choose BM25 over semantic search for a production system?

- When users search using natural language questions
- When exact terminology matching is critical and speed is important
- When the domain requires understanding synonyms
- When working with multilingual content

## Question 5

What is Reciprocal Rank Fusion (RRF) used for in hybrid search?

- To embed documents into vector space
- To combine rankings from multiple retrievers into a single ranking
- To re-rank documents using a cross-encoder
- To filter out irrelevant documents

## Question 6

In the classic search architecture, what is the purpose of the inverted index?

- To store documents in reverse chronological order
- To map terms to the documents containing them for fast lookup
- To rank documents by relevance
- To convert documents into embeddings

## Question 7

Why is source attribution important in RAG systems, especially for regulated industries like finance and healthcare?

- To improve the accuracy of generated answers
- To allow verification of claims and ensure compliance with regulations
- To reduce the computational cost of generation
- To enable faster retrieval of documents

## Question 8

What is the main advantage of RAG over fine-tuning an LLM for domain-specific knowledge?

- RAG is always more accurate than fine-tuning
- RAG allows dynamic knowledge updates without retraining the model
- RAG requires less computational resources than fine-tuning
- RAG works better for all types of tasks

<details>
<summary>Answers and explanations</summary>

## Question 1

**Answer**

BM25 cannot handle synonyms and paraphrasing

The primary limitation of BM25 is its inability to understand semantic meaning. BM25 performs exact term matching, so searching for 'car' will not find documents containing 'automobile' even though they are synonyms. Semantic search using embeddings captures meaning in vector space, allowing it to match semantically similar terms even if the exact words differ. This is called the vocabulary mismatch problem.

Why other options are incorrect:
- BM25 is actually very fast (faster than semantic search)
- BM25 does not require GPU hardware
- BM25 does rank documents by relevance using term frequency and IDF

## Question 2

**Answer**

To apply a more sophisticated model to refine the top candidates

Re-ranking is the third stage in a hybrid search pipeline. After parallel retrieval (BM25 + vector search) and fusion, re-ranking applies a more sophisticated model (like a cross-encoder) to the top candidates. This is computationally expensive, so it's only applied to a small set of top results (e.g., top 100 → top 10).

The three stages are:
1. Parallel Retrieval: BM25 and vector search retrieve top-k each
2. Fusion: Combine results using techniques like Reciprocal Rank Fusion
3. Re-ranking: Apply expensive model to refine final ranking

Why other options are incorrect:
- Combining results happens in the fusion stage, not re-ranking
- Deduplication typically happens during fusion
- Embedding conversion happens before retrieval, not during re-ranking

## Question 3

**Answer**

RAG returns generated answers while search returns documents

The fundamental difference is in the output: traditional search systems return documents or passages, while RAG (Retrieval-Augmented Generation) returns generated answers synthesized by an LLM.

RAG pipeline:
1. Retrieval: Find relevant documents (like search)
2. Augmentation: Combine query + retrieved context
3. Generation: LLM generates answer from context

Both RAG and modern search can use embeddings. The retrieval component of RAG is essentially a search system. The key innovation is adding the generation layer to synthesize answers rather than just returning documents.

Why other options are incorrect:
- Both can use embeddings or keywords
- RAG is typically slower due to LLM generation
- RAG still requires an index for retrieval

## Question 4

**Answer**

When exact terminology matching is critical and speed is important

BM25 is the best choice when:
1. Exact terminology matters (technical terms, product codes, legal citations)
2. Speed is critical (BM25 is much faster than embedding-based search)
3. Simple setup is required (no embedding model needed)
4. Interpretability is important (can see which terms matched)

Example use cases:
- Legal case citation search (exact case numbers)
- Product catalog search by SKU
- Technical documentation with specific terminology
- Regulatory compliance search (exact regulatory terms)

Why other options are incorrect:
- Natural language questions → semantic search is better
- Understanding synonyms → semantic search is better
- Multilingual content → semantic search with multilingual embeddings is better

## Question 5

**Answer**

To combine rankings from multiple retrievers into a single ranking

Reciprocal Rank Fusion (RRF) is a fusion technique that combines rankings from multiple retrievers (e.g., BM25 and vector search) into a single unified ranking.

RRF formula: score(d) = Σ 1/(k + rank(d))
where rank(d) is the rank of document d in each retriever's results, and k is a constant (typically 60).

How it works:
1. BM25 retrieves top 100 documents with rankings
2. Vector search retrieves top 100 documents with rankings
3. RRF assigns scores based on ranks in both lists
4. Documents appearing high in both lists get higher scores
5. Final ranking is by combined RRF score

Benefits:
- Simple and effective
- No training required
- Robust to different score scales from different retrievers

Why other options are incorrect:
- Embedding happens before retrieval
- Re-ranking happens after fusion
- Filtering is a separate step

## Question 6

**Answer**

To map terms to the documents containing them for fast lookup

An inverted index is a data structure that maps terms to the documents containing them. It's called 'inverted' because it inverts the document-to-terms relationship into a term-to-documents relationship.

Structure:
- Term → List of (document_id, term_frequency, positions)
- Example: 'machine' → [(doc1, 3, [5,12,45]), (doc5, 1, [23]), ...]

Benefits:
- Fast lookup: Given a query term, instantly find all documents containing it
- Efficient: Only need to check documents containing query terms
- Supports ranking: Stores term frequencies for BM25 scoring

The four stages of classic search:
1. Crawling: Discover and fetch documents
2. Analysis: Extract text and metadata
3. Indexing: Build inverted index
4. Ranking: Use index to find and rank relevant documents

Why other options are incorrect:
- Not about chronological order
- Ranking uses the index but is a separate step
- Embeddings are for semantic search, not inverted indexes

## Question 7

**Answer**

To allow verification of claims and ensure compliance with regulations

Source attribution is critical in RAG systems for regulated industries because:

1. Verification: Users can verify that generated claims are supported by retrieved sources
2. Compliance: Regulations (GDPR, HIPAA, financial regulations) often require    traceability of information
3. Trust: Users can assess the credibility of sources
4. Accountability: Organizations can demonstrate due diligence
5. Error correction: If a source is wrong, it can be identified and corrected

Example use cases:
- Healthcare: Doctors need to verify medical claims against literature
- Finance: Analysts need to cite regulatory documents
- Legal: Lawyers need to cite case precedents

Implementation:
- Track which retrieved documents contributed to the answer
- Include citations in generated responses
- Provide links to original sources

Why other options are incorrect:
- Source attribution doesn't directly improve accuracy (though it enables verification)
- It doesn't reduce computational cost
- It doesn't affect retrieval speed

## Question 8

**Answer**

RAG allows dynamic knowledge updates without retraining the model

The key advantage of RAG is dynamic knowledge updates. With RAG, you can update the knowledge base by simply adding/modifying documents in the retrieval corpus. No model retraining is required.

RAG vs Fine-tuning comparison:

RAG:
+ Dynamic knowledge: Update corpus anytime
+ Source attribution: Can cite sources
+ Lower training cost: No model retraining
+ Handles rare/new information well
- Retrieval overhead: Slower inference
- Depends on retrieval quality

Fine-tuning:
+ Faster inference: No retrieval needed
+ Better for style/format adaptation
- Static knowledge: Requires retraining for updates
- No source attribution
- Expensive retraining for knowledge updates

Best practice: Use both!
- Fine-tune for task-specific behavior and style
- Use RAG for dynamic knowledge and factual grounding

Why other options are incorrect:
- RAG is not always more accurate (depends on retrieval quality)
- RAG can require more resources at inference time (retrieval + generation)
- Neither is universally better for all tasks

</details>
