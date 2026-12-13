# Module 6 quiz

## Question 1

What is the primary advantage of BM25 over semantic search for certain use cases?

- A) Better semantic understanding
- B) Exact keyword matching for technical terms
- C) Lower computational cost
- D) Both B and C

## Question 2

When adapting Ragas for legacy BM25 systems, which metrics should you focus on?

- A) Faithfulness and Answer Relevancy
- B) Context Precision, Context Recall, and Context Relevance
- C) All Ragas metrics equally
- D) Only Context Precision

## Question 3

What does Reciprocal Rank Fusion (RRF) do in hybrid search systems?

- A) Replaces BM25 with vector search
- B) Combines rankings from multiple search systems
- C) Improves embedding quality
- D) Generates synthetic queries

## Question 4

A search system has high precision (0.85) but low recall (0.55). What does this indicate?

- A) The system retrieves too many irrelevant documents
- B) The system is too selective and misses relevant documents
- C) The system has perfect performance
- D) The ranking algorithm needs improvement

## Question 5

When should you choose traditional search over RAG?

- A) When you need synthesized, natural language responses
- B) When you need to return raw documents without modification
- C) When semantic understanding is critical
- D) Never - RAG is always better

## Question 6

What is the main limitation of using LLM-as-a-Judge for search evaluation at scale?

- A) It's less accurate than traditional metrics
- B) It can be expensive and slow for large datasets
- C) It cannot evaluate semantic relevance
- D) It only works for RAG systems

## Question 7

In a hybrid search system, BM25 returns 'machine learning' documents highly ranked, while vector search ranks 'AI that learns from data' documents higher. What does this suggest?

- A) BM25 is broken and should be removed
- B) Vector search is broken and should be removed
- C) Both systems are working correctly - they capture different aspects
- D) The fusion algorithm needs adjustment

## Question 8

What is the primary benefit of evaluating legacy systems with modern LLM-based techniques?

- A) It makes legacy systems faster
- B) It provides semantic relevance assessment beyond keyword matching
- C) It eliminates the need for ground truth data
- D) It automatically fixes ranking issues

## Question 9

A company has a 10-year-old Elasticsearch (BM25) system with millions of documents. What's the best approach to improve it with modern techniques?

- A) Replace it entirely with a RAG system immediately
- B) Evaluate current performance, identify gaps, then augment with semantic search
- C) Keep it unchanged - old systems can't be improved
- D) Add more keywords to documents

## Question 10

What metric would best identify if a search system is retrieving irrelevant documents?

- A) Context Recall
- B) Context Precision
- C) Context Relevance
- D) Faithfulness

<details>
<summary>Answers and explanations</summary>

## Question 1

**Answer**

D

BM25 excels at exact keyword matching, which is crucial for technical terms, product codes, and legal documents. It's also computationally cheaper than semantic search since it doesn't require embeddings or neural networks. However, BM25 lacks semantic understanding (option A is incorrect).

## Question 2

**Answer**

B

When evaluating search-only systems (no generation), focus on retrieval metrics: Context Precision (ranking quality), Context Recall (coverage), and Context Relevance (semantic match). Generation metrics like Faithfulness and Answer Relevancy (option A) only apply when an LLM generates responses. Option D is too narrow - you need multiple metrics for comprehensive evaluation.

## Question 3

**Answer**

B

Reciprocal Rank Fusion (RRF) is a method for combining rankings from multiple search systems (e.g., BM25 + vector search). It uses the formula: score(doc) = Σ 1/(k + rank(doc)) to merge results. This allows hybrid systems to leverage strengths of both keyword and semantic search. Options A, C, and D describe different techniques not related to result fusion.

## Question 4

**Answer**

B

High precision with low recall means the system is too selective - the documents it retrieves are highly relevant (high precision), but it's missing many other relevant documents (low recall). This typically happens when similarity thresholds are too strict or k (number of results) is too small. Option A describes low precision. Option D might help but doesn't directly address the recall issue.

## Question 5

**Answer**

B

Traditional search is appropriate when you need to return raw documents without synthesis or modification. Use cases include document libraries, legal databases, and research repositories where users want to see original sources. RAG (option A) is better for question-answering where synthesis is needed. Option D is incorrect - each approach has appropriate use cases. Option C favors semantic search but doesn't necessarily require RAG.

## Question 6

**Answer**

B

LLM-as-a-Judge provides excellent semantic evaluation but can be expensive and slow when evaluating thousands of queries. Each evaluation requires an LLM API call, which adds cost and latency. Solutions include sampling, caching, or using cheaper models for initial filtering. Option A is incorrect - LLM-as-a-Judge is often more accurate for semantic relevance. Options C and D are false - it works for any search system.

## Question 7

**Answer**

C

This is expected behavior! BM25 excels at exact keyword matching ('machine learning'), while vector search captures semantic relationships ('AI that learns from data' is semantically similar to 'machine learning'). Both are valuable - BM25 for exact matches, vector search for conceptual queries. A good fusion algorithm (option D) would combine these strengths, but neither system is 'broken' (options A and B are incorrect).

## Question 8

**Answer**

B

Modern LLM-based evaluation (LLM-as-a-Judge) can assess semantic relevance even for keyword-based systems like BM25. This reveals cases where BM25 misses semantically relevant documents due to vocabulary mismatch. Option A is incorrect - evaluation doesn't change system speed. Option C is false - ground truth is still valuable. Option D is incorrect - evaluation identifies issues but doesn't automatically fix them.

## Question 9

**Answer**

B

The best approach is systematic: (1) Evaluate current BM25 performance with modern metrics, (2) Identify specific query types where it fails, (3) Augment with semantic search for those cases, (4) Build a hybrid system. Option A is risky and expensive - BM25 may work well for many queries. Option C is defeatist. Option D doesn't address semantic understanding issues. Gradual, data-driven improvement is the professional approach.

## Question 10

**Answer**

C

Context Relevance measures what percentage of retrieved documents are actually relevant to the query. Low context relevance indicates many irrelevant documents are being retrieved. Context Precision (option B) measures ranking quality, not relevance. Context Recall (option A) measures coverage of relevant documents. Faithfulness (option D) only applies to generated responses, not search results.

</details>
