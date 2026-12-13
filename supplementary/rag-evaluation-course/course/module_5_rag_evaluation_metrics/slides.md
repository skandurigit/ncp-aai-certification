# Module 5: RAG Evaluation Metrics and Frameworks

## Slide 1: Module 5: RAG Evaluation Metrics and Frameworks

Mastering RAG Evaluation

Learning Objectives:
• Understand LLM-as-a-Judge methodology
• Master Ragas framework and metrics
• Implement generation and retrieval metrics
• Customize existing metrics
• Create custom metrics from scratch
• Interpret results for optimization

**Visual Notes:** Title slide with metrics dashboard preview

**Speaker Notes:** 120-150 minutes. Core certification content. Primary focus of this course.

---

## Slide 2: Why Traditional NLP Metrics Fail for RAG

The Limitations of BLEU, ROUGE, F1

Problems:
• BLEU/ROUGE: Measure n-gram overlap, not meaning
• F1: Requires exact token matches
• All: Miss semantic equivalence

Example:
Reference: 'The cat sat on the mat'
Response: 'A feline rested on the rug'
BLEU score: ~0.0 (no word overlap)
Semantic similarity: High (same meaning)

Conclusion: Need semantic evaluation methods

**Visual Notes:** Side-by-side comparison showing metric failures

**Speaker Notes:** This is a critical insight. Traditional metrics are misleading for RAG.

---

## Slide 3: LLM-as-a-Judge: The Paradigm Shift

Using LLMs to Evaluate LLM Outputs

Core Idea:
• Use powerful LLM (GPT-4, Claude) as evaluator
• Provide evaluation criteria and rubrics
• LLM scores other LLM outputs

Advantages:
• Semantic understanding
• Flexible criteria
• Scalable automation
• Nuanced scoring

Limitations:
• Cost (API calls)
• Latency
• Potential biases
• Requires careful prompt engineering


```mermaid
graph LR
    A[RAG Output] --> B[Judge LLM]
    C[Evaluation Criteria] --> B
    D[Scoring Rubric] --> B
    B --> E[Score + Explanation]
```


**Visual Notes:** LLM-as-a-Judge architecture diagram

**Speaker Notes:** This is the foundation of modern RAG evaluation. Emphasize prompt engineering importance.

---

## Slide 4: Ragas Framework Overview

Retrieval-Augmented Generation Assessment

What is Ragas?
• Open-source evaluation framework
• Specialized for RAG systems
• Built-in metrics for retrieval and generation
• LLM-as-a-Judge implementation
• Extensible and customizable

Key Features:
• Pre-built metrics (faithfulness, relevancy, etc.)
• Metric customization
• Batch evaluation
• Integration with popular LLM frameworks

**Visual Notes:** Ragas logo and architecture overview

**Speaker Notes:** Ragas is the industry standard. Students must be proficient for certification.

---

## Slide 5: Generation Metrics: Faithfulness

Are Claims Supported by Context?

Definition:
Measures if generated response is grounded in retrieved context

Multi-Stage Process:
1. Extract claims from response
2. For each claim, check if supported by context
3. Calculate: verified_claims / total_claims

Example:
Context: 'CSCI 567 is a 4-unit course'
Response: 'CSCI 567 is worth 4 units and meets on Mondays'
Claims: [4 units ✓, meets Mondays ✗]
Faithfulness: 0.5

**Visual Notes:** Claim extraction and verification flowchart

**Speaker Notes:** Faithfulness is critical for preventing hallucinations. Walk through example carefully.

---

## Slide 6: Generation Metrics: Answer Relevancy

Is Response Relevant to Question?

Definition:
Measures if generated answer addresses the original question

Method:
• Embed question and response
• Calculate cosine similarity
• Score: similarity(embed(question), embed(response))

Example:
Question: 'What are the prerequisites for CSCI 567?'
Response A: 'Prerequisites are CSCI 270 and MATH 225' → High relevancy
Response B: 'CSCI 567 is a great course' → Low relevancy

**Visual Notes:** Embedding similarity visualization

**Speaker Notes:** Relevancy is different from faithfulness. Can be faithful but not relevant.

---

## Slide 7: Generation Metrics: Context Utilization

Does Response Use Retrieved Context?

Definition:
Measures if response actually uses the provided context

Why It Matters:
• LLM might ignore context and use parametric knowledge
• Want to ensure RAG is actually working
• Detect when retrieval is being bypassed

Evaluation:
• Check overlap between response and context
• Verify citations and references
• Compare with no-context baseline

**Visual Notes:** Context utilization measurement diagram

**Speaker Notes:** This catches cases where LLM ignores retrieved context. Important for debugging.

---

## Slide 8: Retrieval Metrics: Context Precision

Ranking Quality of Retrieved Contexts

Definition:
Measures if relevant contexts appear higher in ranking

Formula:
precision@k = (relevant_in_top_k) / k

Example:
Retrieved docs: [Relevant, Irrelevant, Relevant, Irrelevant, Relevant]
Precision@1: 1/1 = 1.0
Precision@3: 2/3 = 0.67
Precision@5: 3/5 = 0.60

Goal: High precision at low k (relevant docs ranked first)

**Visual Notes:** Ranking visualization with precision scores

**Speaker Notes:** Precision measures ranking quality. Important for systems that use top-k retrieval.

---

## Slide 9: Retrieval Metrics: Context Recall

Coverage of Ground Truth

Definition:
Measures if all necessary information was retrieved

Formula:
recall = (ground_truth_covered) / (total_ground_truth)

Example:
Ground truth: 'Prerequisites: CSCI 270, MATH 225, CSCI 360'
Retrieved: 'Prerequisites: CSCI 270, MATH 225'
Recall: 2/3 = 0.67 (missing CSCI 360)

Trade-off: Recall vs Precision (retrieve more vs retrieve better)

**Visual Notes:** Venn diagram showing coverage

**Speaker Notes:** Recall measures completeness. Can have high precision but low recall.

---

## Slide 10: Retrieval Metrics: Context Relevance

Is Retrieved Context Relevant?

Definition:
Measures if retrieved chunks are relevant to query

Method:
• Binary classification for each chunk
• LLM judges: relevant or not relevant
• Score: relevant_chunks / total_chunks

Example:
Query: 'CSCI 567 prerequisites'
Chunk 1: 'Prerequisites are CSCI 270...' → Relevant
Chunk 2: 'The course covers ML topics...' → Not relevant
Chunk 3: 'Required: MATH 225...' → Relevant
Relevance: 2/3 = 0.67

**Visual Notes:** Relevance scoring interface

**Speaker Notes:** This is the most direct measure of retrieval quality. Use for debugging.

---

## Slide 11: Metric Interpretation and Insights

Turning Scores into Actions

Low Faithfulness:
→ LLM is hallucinating, improve prompt or use better model

Low Answer Relevancy:
→ LLM not addressing question, improve prompt specificity

Low Context Precision:
→ Ranking is poor, improve re-ranking or embedding model

Low Context Recall:
→ Missing information, retrieve more docs or improve chunking

Low Context Relevance:
→ Retrieval is broken, fix embeddings or query processing

**Visual Notes:** Decision tree for metric interpretation

**Speaker Notes:** This is the payoff. Metrics guide optimization. Walk through each scenario.

---

## Slide 12: Customizing Ragas Metrics

Adapting Metrics to Your Needs

Why Customize?
• Domain-specific evaluation criteria
• Different scoring rubrics
• Custom prompt templates
• Specialized use cases

How to Customize:
1. Modify existing metric prompts
2. Adjust scoring thresholds
3. Add domain-specific examples
4. Change evaluation criteria

Example: Customize faithfulness for medical domain
• Add medical terminology
• Stricter verification requirements
• Citation format requirements

**Visual Notes:** Before/after customization examples

**Speaker Notes:** Customization is powerful. Show concrete example of prompt modification.

---

## Slide 13: Creating Custom Metrics from Scratch

Building New Evaluation Dimensions

When to Create Custom Metrics:
• Unique evaluation requirements
• Domain-specific quality criteria
• Regulatory compliance needs
• Novel RAG architectures

Steps:
1. Define evaluation criteria clearly
2. Create scoring rubric (0-1 scale)
3. Write LLM-as-a-Judge prompt
4. Add calibration examples
5. Test and validate

Example: Citation accuracy metric
• Check if citations are properly formatted
• Verify citations match retrieved sources
• Score based on accuracy percentage

**Visual Notes:** Custom metric development workflow

**Speaker Notes:** Advanced topic. Most students will customize, not create from scratch.

---

## Slide 14: Hands-On: Notebook 5

Ragas Evaluation Implementation

You will:
• Implement Ragas on Amnesty Q&A dataset
• Compute faithfulness and context recall
• Analyze metric outputs and patterns
• Customize existing metrics with new prompts
• Create custom metric from scratch
• Compare metric performance
• Debug intentional bugs in metric prompts

Key Skills:
• Metric selection and interpretation
• Prompt engineering for evaluation
• Custom metric development

**Visual Notes:** Notebook screenshot with metrics dashboard

**Speaker Notes:** This is the most important hands-on. Give 35-40 minutes. This is core certification content.

---

## Slide 15: Module 5 Summary

Key Takeaways:

✓ Traditional NLP metrics fail for RAG evaluation
✓ LLM-as-a-Judge enables semantic evaluation
✓ Ragas provides comprehensive RAG metrics
✓ Generation metrics: Faithfulness, Relevancy, Utilization
✓ Retrieval metrics: Precision, Recall, Relevance
✓ Metrics guide optimization decisions
✓ Customization enables domain-specific evaluation

Next Module: Semantic Search System Evaluation
• Evaluating legacy BM25 systems
• Hybrid evaluation strategies

**Visual Notes:** Comprehensive metrics summary table

**Speaker Notes:** This is the heart of the course. Ensure solid understanding. Take questions. 10-minute break.

---
