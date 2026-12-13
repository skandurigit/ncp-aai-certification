# Module 3: RAG Architecture and Component Analysis

## Slide 1: Module 3: RAG Architecture and Component Analysis

Mastering the RAG Pipeline

Learning Objectives:
• Understand three-stage RAG architecture
• Diagnose component-level failures
• Evaluate retrieval vs generation independently
• Implement debugging workflows
• Build end-to-end RAG systems

**Visual Notes:** Title slide with RAG pipeline visualization

**Speaker Notes:** 60-90 minute module. Core content for certification. Focus on debugging skills.

---

## Slide 2: RAG Pipeline: Three-Stage Architecture

The Complete RAG Flow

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


```mermaid
graph LR
    A[User Query] --> B[Stage 1: Retrieval]
    B --> C[Retrieved Documents]
    C --> D[Stage 2: Augmentation]
    A --> D
    D --> E[Augmented Prompt]
    E --> F[Stage 3: Generation]
    F --> G[Final Response]
    
    style B fill:#e1f5ff
    style D fill:#fff4e1
    style F fill:#e8f5e9
```


**Visual Notes:** Color-coded stages with data flow arrows

**Speaker Notes:** Most failures happen in Stage 1 (retrieval), but developers often blame Stage 3 (generation).

---

## Slide 3: Stage 1: Retrieval Deep Dive

Finding Relevant Information

Query Processing:
• Query expansion (synonyms, related terms)
• Query rewriting for clarity
• Multi-query generation

Retrieval Methods:
• Dense retrieval (vector similarity)
• Sparse retrieval (BM25)
• Hybrid retrieval (combination)

Ranking:
• Initial scoring
• Re-ranking with cross-encoders
• Diversity filtering

**Visual Notes:** Flowchart showing query processing steps

**Speaker Notes:** Retrieval quality determines RAG quality. Garbage in, garbage out.

---

## Slide 4: Stage 2: Augmentation Deep Dive

Preparing Context for the LLM

Context Assembly:
• Select top-k documents (typically 3-5)
• Order by relevance or chronology
• Format with clear delimiters

Prompt Engineering:
• System instructions
• Context injection
• Task specification
• Output format requirements

Token Management:
• Context window limits (4K, 8K, 32K, 128K)
• Truncation strategies
• Compression techniques

**Visual Notes:** Example prompt template with highlighted sections

**Speaker Notes:** Prompt engineering is critical. Small changes can dramatically affect output quality.

---

## Slide 5: Stage 3: Generation Deep Dive

Synthesizing the Final Response

LLM Configuration:
• Model selection (GPT-4, Llama, Mistral)
• Temperature and sampling parameters
• Max tokens and stop sequences

Response Quality:
• Faithfulness to retrieved context
• Relevance to original query
• Coherence and fluency
• Citation accuracy

Post-Processing:
• Format validation
• Safety filtering
• Source attribution

**Visual Notes:** LLM parameter tuning guide with examples

**Speaker Notes:** Generation is usually not the problem. If output is bad, check retrieval first.

---

## Slide 6: Component-Level Failure Diagnosis

The Critical Debugging Skill

Common Mistake:
❌ 'The LLM is hallucinating!' (blaming generation)

Systematic Approach:
✓ Step 1: Check retrieval quality
✓ Step 2: Verify context relevance
✓ Step 3: Inspect prompt construction
✓ Step 4: Evaluate generation

Key Insight:
80% of RAG failures are retrieval problems,
not generation problems

**Visual Notes:** Decision tree for failure diagnosis

**Speaker Notes:** This is the most important slide. Emphasize: always check retrieval first!

---

## Slide 7: Debugging Retrieval Failures

Identifying Retrieval Problems

Symptoms:
• Irrelevant documents retrieved
• Missing key information
• Low similarity scores

Root Causes:
• Wrong embedding model for domain
• Poor chunking strategy
• Query-document mismatch
• Insufficient index coverage

Solutions:
• Switch to domain-specific embeddings
• Adjust chunk size and overlap
• Implement query expansion
• Add more documents to index


```mermaid
graph TB
    A[Poor RAG Output] --> B{Check Retrieved Docs}
    B -->|Irrelevant| C[Retrieval Failure]
    B -->|Relevant| D[Generation Failure]
    C --> E[Fix: Embeddings]
    C --> F[Fix: Chunking]
    C --> G[Fix: Query Processing]
```


**Visual Notes:** Troubleshooting flowchart with color-coded paths

**Speaker Notes:** Walk through real example. Show how to inspect retrieved documents.

---

## Slide 8: Debugging Generation Failures

When Generation is Actually the Problem

Symptoms:
• Retrieved context is relevant
• But response is still wrong/irrelevant

Root Causes:
• Poor prompt engineering
• Insufficient context in prompt
• Wrong LLM parameters
• Model limitations

Solutions:
• Improve prompt clarity and specificity
• Add examples (few-shot learning)
• Adjust temperature and top-p
• Try different/larger model

**Visual Notes:** Side-by-side comparison of bad vs good prompts

**Speaker Notes:** Show concrete examples of prompt improvements and their impact.

---

## Slide 9: Context Relevance Assessment

Evaluating Retrieved Context Quality

Manual Assessment:
• Read retrieved documents
• Check if they contain answer
• Verify relevance to query

Automated Metrics:
• Similarity scores (cosine, dot product)
• Overlap with ground truth
• LLM-as-a-Judge relevance scoring

Best Practice:
• Always inspect top-3 retrieved documents
• If they don't contain the answer, retrieval failed
• Don't expect LLM to fix bad retrieval

**Visual Notes:** Example showing query, retrieved docs, and relevance scores

**Speaker Notes:** Emphasize: human inspection is still valuable. Don't rely only on metrics.

---

## Slide 10: Response Accuracy and Faithfulness

Ensuring Grounded Responses

Faithfulness:
• Are claims supported by retrieved context?
• No hallucinated information
• Proper attribution to sources

Accuracy:
• Factually correct information
• Relevant to the query
• Complete answer (not partial)

Evaluation Methods:
• Claim extraction and verification
• Entailment checking
• Human evaluation
• LLM-as-a-Judge scoring

**Visual Notes:** Diagram showing claim verification process

**Speaker Notes:** Faithfulness vs accuracy: faithfulness is about context, accuracy is about ground truth.

---

## Slide 11: Orchestration and Multi-Step Reasoning

Beyond Simple RAG

Advanced Patterns:
• Multi-hop reasoning: Multiple retrieval rounds
• Iterative refinement: Generate → Critique → Refine
• Decomposition: Break complex queries into sub-queries
• Verification: Fact-check generated responses

Orchestration Frameworks:
• LangChain: Python framework for LLM apps
• LlamaIndex: Data framework for LLMs
• Haystack: End-to-end NLP framework
• Custom: Build your own orchestration logic


```mermaid
graph TB
    A[Complex Query] --> B[Decompose]
    B --> C[Sub-Query 1]
    B --> D[Sub-Query 2]
    C --> E[Retrieve 1]
    D --> F[Retrieve 2]
    E --> G[Synthesize]
    F --> G
    G --> H[Final Answer]
```


**Visual Notes:** Multi-step reasoning flow diagram

**Speaker Notes:** Advanced topic. Most students will use simple RAG, but good to know what's possible.

---

## Slide 12: Hands-On: Notebook 2

RAG Debugging Exercise

You will:
• Build complete RAG pipeline from scratch
• Identify failure points in broken pipeline
• Debug retrieval vs generation issues
• Implement component-level evaluation
• Fix intentional bugs in the code

Key Skills:
• Systematic debugging approach
• Component isolation
• Metric-driven optimization

**Visual Notes:** Screenshot of notebook with debugging sections

**Speaker Notes:** This is the most important hands-on. Give 30-35 minutes. Circulate actively.

---

## Slide 13: Module 3 Summary

Key Takeaways:

✓ RAG has three stages: Retrieval, Augmentation, Generation
✓ Most failures are retrieval problems, not generation
✓ Always debug systematically: check retrieval first
✓ Context relevance determines RAG quality
✓ Component-level evaluation is essential

Next Module: Synthetic Test Data Generation
• LLM-based test data creation
• Prompt engineering for data steering
• Quality validation

**Visual Notes:** Summary with debugging workflow diagram

**Speaker Notes:** Reinforce the key message: check retrieval first! Take questions. 5-minute break.

---
