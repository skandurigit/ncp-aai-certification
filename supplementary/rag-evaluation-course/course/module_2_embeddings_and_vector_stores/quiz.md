# Module 2 quiz

## Description

Test your understanding of embedding fundamentals, domain-specific models, vector store configuration, and chunking strategies. This quiz covers key concepts from Module 2 that are essential for building effective RAG systems.

## Rubric

### Rubric id

module_2_quiz_rubric

### Criteria

#### Embedding fundamentals

##### Points

3

##### Description

Understanding of embedding concepts and semantic similarity

#### Model selection

##### Points

3

##### Description

Ability to select appropriate embedding models for different domains

#### Vector store configuration

##### Points

2

##### Description

Knowledge of vector store configuration and optimization

#### Chunking strategies

##### Points

2

##### Description

Understanding of chunking strategies and trade-offs

### Total points

10

### Passing score

7

## Time limit minutes

30

## Question 1

What is the primary advantage of semantic search using embeddings over traditional keyword-based search (BM25)?

- A) Semantic search is always faster than keyword search
- B) Semantic search can match queries to documents with similar meanings even when exact words differ
- C) Semantic search requires less computational resources
- D) Semantic search works without any training data

## Question 2

You are building a RAG system for a financial services company to search regulatory documents. Which embedding model would be most appropriate?

- A) sentence-transformers/all-MiniLM-L6-v2 (general-purpose, 384 dimensions)
- B) FinBERT (finance-specific, 768 dimensions)
- C) CodeBERT (code-specific, 768 dimensions)
- D) BioBERT (medical-specific, 768 dimensions)

## Question 3

What is cosine similarity and why is it commonly used for comparing embeddings?

- A) It measures the absolute distance between vectors and is fast to compute
- B) It measures the angle between vectors, making it independent of vector magnitude
- C) It measures the sum of element-wise differences between vectors
- D) It measures the maximum difference between any two dimensions

## Question 4

When configuring a vector store for a production RAG system with 10 million documents where accuracy is critical, which index type and configuration would be most appropriate?

- A) FLAT index with exact search
- B) IVF_FLAT index with nlist=100, nprobe=5
- C) HNSW index with M=32, efConstruction=400, efSearch=200
- D) IVF_FLAT index with nlist=10, nprobe=1

## Question 5

You are implementing a RAG system for a university course catalog. The data is in tabular format (CSV) with columns: course_name, units, description, schedule, instructor. What is the recommended approach for transforming this data for embedding?

- A) Embed each column separately and store 5 embeddings per course
- B) Concatenate all columns without labels: 'CSCI 567 4 Machine Learning MW 2-3:20 Prof. Smith'
- C) Create self-descriptive strings with labels: 'Class name: CSCI 567. Topics: Machine Learning. Units: 4...'
- D) Only embed the description column and discard other columns

## Question 6

What is the primary trade-off when choosing chunk size for document splitting in RAG systems?

- A) Larger chunks are always better because they provide more context
- B) Smaller chunks are always better because they are more precise
- C) Larger chunks provide more context but may include irrelevant information; smaller chunks are more precise but may lack context
- D) Chunk size doesn't significantly impact RAG performance

## Question 7

When should you use semantic chunking instead of fixed-size chunking?

- A) When documents have clear structure (headings, sections) and you want to preserve logical units
- B) When you need predictable chunk sizes for consistent processing
- C) When documents are unstructured text without clear boundaries
- D) When you want the fastest chunking implementation

## Question 8

You notice that your RAG system retrieves relevant documents but they are ranked poorly (relevant docs appear at positions 8-10 instead of 1-3). Which vector store parameter should you adjust first?

- A) Increase the embedding dimension
- B) Change from cosine similarity to Euclidean distance
- C) Increase efSearch (for HNSW) or nprobe (for IVF) to search more thoroughly
- D) Decrease the chunk size

## Question 9

What is the purpose of overlap in fixed-size chunking?

- A) To increase the total number of chunks for better coverage
- B) To prevent information loss at chunk boundaries by including context from adjacent chunks
- C) To make chunks larger and provide more context
- D) To improve embedding quality by repeating important information

## Question 10

Your company needs to build a RAG system that searches across documents in English, Spanish, French, and Arabic. What is the best approach for embedding model selection?

- A) Use separate embedding models for each language and maintain separate vector stores
- B) Use a multilingual embedding model like multilingual-e5 that supports all languages in a shared vector space
- C) Translate all documents to English and use an English-only embedding model
- D) Use NVIDIA NV-Embed-v2 which automatically handles all languages

<details>
<summary>Answers and explanations</summary>

## Question 1

**Answer**

B

Correct Answer: B

Semantic search using embeddings captures the meaning of text in high-dimensional vector space, allowing it to match queries to documents based on semantic similarity rather than exact word matching. For example, a query about 'feline' can match documents about 'cat' because they have similar embeddings.

Why other options are incorrect:
A) Semantic search is typically slower than BM25 due to embedding generation and vector similarity computation.
C) Semantic search requires more computational resources (embedding models, vector stores).
D) Semantic search requires pre-trained embedding models trained on large text corpora.

## Question 2

**Answer**

B

Correct Answer: B

FinBERT is specifically trained on financial corpus and understands financial terminology (EBITDA, P/E ratio, regulatory terms, etc.). For a financial services RAG system searching regulatory documents, domain-specific models significantly outperform general-purpose models.

Why other options are incorrect:
A) While MiniLM is fast and general-purpose, it lacks understanding of specialized financial terminology and would miss important semantic relationships in regulatory text.
C) CodeBERT is optimized for programming code, not financial documents.
D) BioBERT is optimized for medical/biomedical text, not financial documents.

## Question 3

**Answer**

B

Correct Answer: B

Cosine similarity measures the cosine of the angle between two vectors, ranging from -1 to 1. It's calculated as: cos(θ) = (A·B) / (||A|| × ||B||). This makes it independent of vector magnitude, focusing on direction/orientation. For text embeddings, this is ideal because we care about semantic similarity (direction) rather than absolute magnitude.

Why other options are incorrect:
A) This describes Euclidean distance, which is affected by vector magnitude.
C) This describes Manhattan distance (L1 norm).
D) This describes Chebyshev distance (L∞ norm).

## Question 4

**Answer**

C

Correct Answer: C

For a production system with 10M documents where accuracy is critical, HNSW (Hierarchical Navigable Small World) with high parameters provides the best balance. M=32 creates more connections per layer (better recall), efConstruction=400 ensures high-quality index building, and efSearch=200 provides thorough search at query time. This configuration prioritizes accuracy over speed and memory.

Why other options are incorrect:
A) FLAT index provides exact search but is too slow for 10M documents (O(n) complexity).
B) IVF with low nprobe=5 will have poor recall, missing relevant documents.
D) IVF with nlist=10 and nprobe=1 is severely under-configured, resulting in very poor recall.

## Question 5

**Answer**

C

Correct Answer: C

For tabular data in RAG systems, the recommended approach is to transform each row into a self-descriptive string with labels. This makes the text understandable without the table structure and helps the embedding model capture semantic relationships. Labels like 'Class name:', 'Topics:', 'Units:' provide context that improves embedding quality.

Why other options are incorrect:
A) Embedding columns separately loses relationships between fields and requires complex retrieval logic to combine results.
B) Concatenation without labels creates ambiguous text that's hard for embedding models to interpret correctly.
D) Discarding columns loses valuable information (course name, schedule, instructor) that may be relevant for queries.

## Question 6

**Answer**

C

Correct Answer: C

Chunk size involves a fundamental trade-off: larger chunks (e.g., 1500-2000 tokens) provide more context and reduce the risk of splitting related information, but may include irrelevant content that dilutes retrieval precision. Smaller chunks (e.g., 300-500 tokens) are more precise and focused, but may lack sufficient context for the LLM to generate accurate responses. The optimal size depends on document structure and use case.

Why other options are incorrect:
A) Larger chunks can include too much irrelevant information, reducing precision.
B) Smaller chunks may lack context needed for accurate generation.
D) Chunk size significantly impacts both retrieval quality and generation accuracy.

## Question 7

**Answer**

A

Correct Answer: A

Semantic chunking is ideal when documents have clear structure (headings, sections, paragraphs) because it preserves logical units of information. This maintains semantic coherence and prevents splitting concepts mid-thought. For example, keeping an entire section about 'RAG Architecture' together rather than splitting it arbitrarily.

Why other options are incorrect:
B) Semantic chunking produces variable-sized chunks based on content structure, not predictable sizes. Use fixed-size for predictable sizes.
C) For unstructured text without clear boundaries, fixed-size chunking is more appropriate.
D) Fixed-size chunking is typically faster and simpler to implement than semantic chunking.

## Question 8

**Answer**

C

Correct Answer: C

Poor ranking of relevant documents (low precision at top-k) indicates the search is not thorough enough. For HNSW indexes, increasing efSearch makes the search explore more candidates at query time. For IVF indexes, increasing nprobe searches more clusters. Both improve ranking quality at the cost of slightly slower queries.

Why other options are incorrect:
A) Embedding dimension is determined by the model and cannot be changed without retraining or switching models.
B) Changing distance metrics requires re-indexing and may not improve ranking. Cosine similarity is generally preferred for text embeddings.
D) Chunk size affects what content is retrieved, not how well it's ranked. This is a retrieval configuration issue, not a chunking issue.

## Question 9

**Answer**

B

Correct Answer: B

Overlap (typically 10-20% of chunk size) ensures that information at chunk boundaries is not lost. For example, if a sentence is split across two chunks, the overlap ensures both chunks contain the complete sentence. This prevents context loss and improves retrieval quality. Without overlap, important information at boundaries might be incomplete in both chunks.

Why other options are incorrect:
A) While overlap does increase chunk count, that's a side effect, not the purpose.
C) Overlap doesn't make individual chunks larger; it creates redundancy between chunks.
D) Overlap is about preserving boundary context, not improving embedding quality through repetition.

## Question 10

**Answer**

B

Correct Answer: B

Multilingual embedding models like multilingual-e5 are specifically designed to handle multiple languages in a shared vector space. This means a query in English can retrieve relevant documents in Spanish, French, or Arabic without translation. The model understands cross-lingual semantic similarity, making it ideal for multilingual RAG systems.

Why other options are incorrect:
A) Separate models and vector stores add complexity and prevent cross-lingual search (English query can't find Spanish documents).
C) Translation adds latency, cost, and potential errors. It also loses language-specific nuances and requires translation at both indexing and query time.
D) While NV-Embed-v2 is excellent for general-purpose use, it's primarily optimized for English. For true multilingual support including Arabic, a specialized multilingual model is better.

</details>
