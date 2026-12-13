# Module 5 lecture notes

## LLMAs Judge Methodology

LLM-as-a-Judge: Using Language Models to Evaluate Other Language Models

Core Concept:
Instead of relying on traditional NLP metrics (BLEU, ROUGE, F1) which fail
to capture semantic quality, we use powerful LLMs to evaluate RAG outputs
based on human-like judgment criteria.

Why Traditional Metrics Fail for RAG:
- BLEU/ROUGE: Measure n-gram overlap, miss semantic equivalence
- F1 Score: Requires exact token matching, ignores paraphrasing
- Perplexity: Measures model confidence, not answer quality
- These metrics can't assess faithfulness, relevance, or context usage

### Advantages

- Semantic Understanding: Captures meaning beyond exact word matching
- Scalability: Automated evaluation without human annotators
- Flexibility: Can evaluate diverse criteria (faithfulness, relevance, tone)
- Consistency: More consistent than human raters across large datasets
- Cost-Effective: Cheaper than hiring expert human evaluators
- Customizable: Prompts can be tailored to specific evaluation needs

### Limitations

- Bias Inheritance: LLM judges inherit biases from training data
- Hallucination Risk: Judge LLM may hallucinate facts during evaluation
- Prompt Sensitivity: Results highly dependent on prompt engineering quality
- Cost at Scale: API costs can accumulate with large evaluation sets
- Lack of Explainability: Hard to debug why judge made specific decisions
- Position Bias: May favor certain answer positions or formats
- Length Bias: May prefer longer or shorter responses regardless of quality
- Self-Preference: Some LLMs rate their own outputs higher
- Calibration Issues: Score distributions may not align with human judgment

### Best practices

#### Clear rubrics

Define explicit scoring criteria (0-1 scale, JSON output)

#### Calibration examples

Provide examples for each score level

#### Multi-stage evaluation

Break complex metrics into simpler sub-evaluations

#### Prompt engineering

Use specific, detailed prompts with examples

#### Multiple judges

Use ensemble of different LLMs for robustness

#### Human validation

Periodically validate against human judgments

#### Error handling

Implement fallbacks for API failures or invalid outputs

#### Logging

Log all judge inputs/outputs for debugging and auditing

## Ragas Framework

Ragas: Retrieval-Augmented Generation Assessment Framework

Ragas is an open-source framework specifically designed for evaluating RAG
systems. It provides both component-level and end-to-end metrics using
LLM-as-a-Judge methodology.

Architecture:
```
RAG System Output
       ↓
┌──────────────────────────────────┐
│   Ragas Evaluation Framework     │
│                                  │
│  ┌────────────────────────────┐  │
│  │  Generation Metrics        │  │
│  │  - Faithfulness            │  │
│  │  - Answer Relevancy        │  │
│  │  - Context Utilization     │  │
│  └────────────────────────────┘  │
│                                  │
│  ┌────────────────────────────┐  │
│  │  Retrieval Metrics         │  │
│  │  - Context Precision       │  │
│  │  - Context Recall          │  │
│  │  - Context Relevance       │  │
│  └────────────────────────────┘  │
│                                  │
│  ┌────────────────────────────┐  │
│  │  LLM-as-a-Judge Engine     │  │
│  │  (NVIDIA NIM / OpenAI)     │  │
│  └────────────────────────────┘  │
└──────────────────────────────────┘
       ↓
Evaluation Scores & Insights
```

Key Features:
- Component-level evaluation (retrieval vs generation)
- Customizable metrics with prompt engineering
- Support for custom metrics from scratch
- Integration with popular LLM providers
- Batch evaluation for efficiency

### Architecture components

#### Metrics engine

Computes individual metrics using LLM judges

#### Prompt templates

Pre-defined prompts for each metric

#### Llm interface

Abstraction layer for different LLM providers

#### Dataset handler

Manages test sets with required fields

#### Results aggregator

Combines individual scores into reports

#### Customization layer

Allows metric modification and creation

### Required fields

#### Generation metrics

- question (user_input)
- answer (response)
- contexts (retrieved_context)
- ground_truth (optional for some metrics)

#### Retrieval metrics

- question (user_input)
- contexts (retrieved_context)
- ground_truth (for recall/precision)

#### End-to-end

- question
- answer
- contexts
- ground_truth

## Generation Metrics

Generation Metrics: Evaluate the quality of generated responses

These metrics assess how well the LLM generates responses given the
retrieved context and user question.

### Faithfulness

#### Name

Faithfulness

#### Description

Measures if generated claims are supported by retrieved context

#### Formula

faithfulness = (verified_claims / total_claims)

#### Interpretation

Range: 0.0 to 1.0. Higher is better. 1.0 = all claims supported.

#### Optimization insights

- Low Score (<0.7): LLM is hallucinating. Try:
- - Use stronger instruction prompts: 'Only use provided context'
- - Add system message: 'If information not in context, say I don't know'
- - Use more conservative temperature (0.1-0.3)
- - Try different LLM with better instruction following
- - Improve retrieval to provide more complete context
- 
- High Score (>0.9): Good! But verify:
- - Check if responses are too conservative (refusing to answer)
- - Ensure responses are still helpful and complete

### Answer relevancy

#### Name

Answer Relevancy

#### Description

Measures if response addresses the user's question

#### Formula

relevancy = cosine_similarity(embed(question), embed(response))

#### Interpretation

Range: 0.0 to 1.0. Higher is better. >0.8 is typically good.

#### Optimization insights

- Low Score (<0.6): Response is off-topic. Try:
- - Improve retrieval to get more relevant context
- - Add question to generation prompt explicitly
- - Use prompt: 'Answer the following question: {question}'
- - Check if LLM is ignoring question and just summarizing context
- 
- Medium Score (0.6-0.8): Partially relevant. Try:
- - Make prompts more specific about answering the question
- - Reduce context length if LLM is getting distracted
- 
- High Score (>0.8): Good relevancy maintained

### Context utilization

#### Name

Context Utilization

#### Description

Measures if response incorporates retrieved context

#### Formula

utilization = overlap(response, context) / length(response)

#### Interpretation

Range: 0.0 to 1.0. Higher means more context usage.

#### Optimization insights

- Low Score (<0.5): LLM ignoring context. Try:
- - Strengthen prompt: 'Use ONLY the provided context'
- - Place context prominently in prompt (before question)
- - Use few-shot examples showing context usage
- - Check if context is actually relevant (may need better retrieval)
- 
- High Score (>0.8): Good context usage. Verify:
- - Response isn't just copying context verbatim
- - Response still answers the question (check relevancy)

## Retrieval Metrics

Retrieval Metrics: Evaluate the quality of document retrieval

These metrics assess how well the retrieval system finds relevant documents
before generation happens.

### Context precision

#### Name

Context Precision

#### Description

Measures ranking quality of retrieved documents

#### Formula

precision@k = (relevant_docs_in_top_k / k)

#### Interpretation

Range: 0.0 to 1.0. Higher is better. Measures ranking quality.

#### Optimization insights

- Low Score (<0.5): Poor ranking. Try:
- - Tune vector store similarity threshold
- - Experiment with different embedding models
- - Add re-ranking stage (cross-encoder)
- - Use hybrid search (BM25 + vector)
- - Adjust number of retrieved documents (k)
- 
- Medium Score (0.5-0.7): Decent but improvable. Try:
- - Fine-tune embedding model on domain data
- - Optimize chunk size and overlap
- - Add metadata filtering
- 
- High Score (>0.7): Good ranking quality

### Context recall

#### Name

Context Recall

#### Description

Measures if retrieved context contains all necessary information

#### Formula

recall = (ground_truth_covered / total_ground_truth)

#### Interpretation

Range: 0.0 to 1.0. Higher is better. 1.0 = complete coverage.

#### Optimization insights

- Low Score (<0.6): Missing information. Try:
- - Increase number of retrieved documents (k)
- - Reduce similarity threshold (retrieve more broadly)
- - Improve chunking strategy (larger chunks or more overlap)
- - Check if information exists in knowledge base
- - Use query expansion or reformulation
- 
- Medium Score (0.6-0.8): Partial coverage. Try:
- - Analyze which facts are consistently missed
- - Add those topics to knowledge base
- - Tune retrieval parameters
- 
- High Score (>0.8): Good coverage. But check:
- - Precision might be low (retrieving too much irrelevant content)
- - Balance recall with precision

### Context relevance

#### Name

Context Relevance

#### Description

Measures percentage of retrieved documents that are relevant

#### Formula

relevance = (relevant_chunks / total_chunks)

#### Interpretation

Range: 0.0 to 1.0. Higher is better. >0.7 is typically good.

#### Optimization insights

- Low Score (<0.5): Too much irrelevant content. Try:
- - Increase similarity threshold (be more selective)
- - Reduce number of retrieved documents (k)
- - Improve embedding model quality
- - Add metadata filtering (date, category, etc.)
- - Check query preprocessing (stopword removal, etc.)
- 
- Medium Score (0.5-0.7): Some noise. Try:
- - Fine-tune retrieval parameters
- - Add re-ranking to filter irrelevant docs
- - Improve chunking to create more focused chunks
- 
- High Score (>0.7): Good relevance. But check:
- - Recall might be low (being too selective)
- - Balance relevance with coverage

## Metric Interpretation Guide

Guide for interpreting RAG evaluation metrics and deriving actionable insights

### Common patterns

#### High faithfulness + low relevancy

##### Diagnosis

LLM is being too conservative or retrieval is poor

##### Action

Check if retrieval is getting relevant context. If yes, adjust generation prompt to be more direct.

#### Low faithfulness + high relevancy

##### Diagnosis

LLM is hallucinating but staying on topic

##### Action

Strengthen faithfulness constraints in prompt. Use lower temperature. Consider different LLM.

#### High precision + low recall

##### Diagnosis

Retrieval is too selective, missing information

##### Action

Increase k (number of docs). Lower similarity threshold. Check chunking strategy.

#### Low precision + high recall

##### Diagnosis

Retrieval is too broad, getting irrelevant content

##### Action

Decrease k. Raise similarity threshold. Add re-ranking. Improve embedding model.

#### Low context utilization + high faithfulness

##### Diagnosis

LLM using parametric knowledge instead of context

##### Action

Strengthen prompt to use context. May indicate context isn't adding value.

#### All metrics low

##### Diagnosis

Fundamental system issues

##### Action

Start with retrieval evaluation. Check embedding model, chunking, and knowledge base quality.

### Optimization workflow

- 1. BASELINE: Run evaluation on test set, record all metrics
- 
- 2. DIAGNOSE RETRIEVAL FIRST:
- - Check Context Precision, Recall, Relevance
- - If retrieval metrics are low, fix retrieval before generation
- - Common fixes: embedding model, chunking, k value, similarity threshold
- 
- 3. DIAGNOSE GENERATION SECOND:
- - Check Faithfulness, Answer Relevancy, Context Utilization
- - Only after retrieval is good (precision >0.7, recall >0.7)
- - Common fixes: prompt engineering, temperature, LLM selection
- 
- 4. ITERATE:
- - Make ONE change at a time
- - Re-run evaluation after each change
- - Track metrics in spreadsheet or dashboard
- - Look for trade-offs (e.g., improving recall may hurt precision)
- 
- 5. VALIDATE:
- - Test on held-out dataset
- - Get human feedback on sample outputs
- - Monitor metrics in production
- 
- 6. CONTINUOUS IMPROVEMENT:
- - Collect user feedback
- - Add failed cases to test set
- - Re-evaluate periodically
- - Update knowledge base as information changes

### Metric targets

#### High-stakes (healthcare, legal, finance)

##### Faithfulness

0.95

##### Answer relevancy

0.85

##### Context precision

0.8

##### Context recall

0.85

##### Context relevance

0.8

#### General enterprise (customer support, internal kb)

##### Faithfulness

0.85

##### Answer relevancy

0.8

##### Context precision

0.7

##### Context recall

0.75

##### Context relevance

0.7

#### Exploratory (research, discovery)

##### Faithfulness

0.75

##### Answer relevancy

0.75

##### Context precision

0.6

##### Context recall

0.8

##### Context relevance

0.65

## Lecture outline

Module 5: RAG Evaluation Metrics and Frameworks
Duration: 120-150 minutes (2-2.5 hours)

Part 1: Introduction and Motivation (20 min)
- Why traditional NLP metrics fail for RAG
- The need for semantic evaluation
- Overview of LLM-as-a-Judge methodology

Part 2: LLM-as-a-Judge Deep Dive (30 min)
- How it works: Using LLMs to evaluate LLMs
- Advantages: Scalability, semantic understanding, flexibility
- Limitations: Bias, hallucination, prompt sensitivity, cost
- Best practices: Clear rubrics, calibration, multi-stage evaluation

Part 3: Ragas Framework (30 min)
- Architecture and components
- Integration with LLM providers (NVIDIA NIM, OpenAI)
- Required data format
- Installation and setup

Part 4: Generation Metrics (40 min)
- Faithfulness: Preventing hallucination
  * Multi-stage evaluation process
  * Examples and interpretation
  * Optimization strategies
- Answer Relevancy: Staying on topic
  * Embedding-based measurement
  * Common failure modes
- Context Utilization: Using retrieved information
  * Detecting when LLM ignores context

Part 5: Retrieval Metrics (40 min)
- Context Precision: Ranking quality
  * Why ranking matters for LLMs
  * Precision@k calculation
- Context Recall: Information coverage
  * Detecting missing information
  * Balancing with precision
- Context Relevance: Document relevance
  * Binary classification approach
  * Filtering irrelevant content

Part 6: Metric Interpretation and Optimization (30 min)
- Common metric patterns and diagnoses
- Optimization workflow
- Target scores for different use cases
- Trade-offs and balancing metrics

Part 7: Hands-On Preview (10 min)
- Overview of Notebook 3
- Amnesty Q&A dataset introduction
- Metric customization preview

## Summary

Module 5: RAG Evaluation Metrics and Frameworks

Key Takeaways:
1. Traditional NLP metrics (BLEU, ROUGE, F1) fail for RAG - use LLM-as-a-Judge
2. Ragas provides comprehensive RAG evaluation with generation + retrieval metrics
3. Generation Metrics: Faithfulness (no hallucination), Answer Relevancy (on-topic), Context Utilization
4. Retrieval Metrics: Context Precision (ranking), Context Recall (coverage), Context Relevance (filtering)
5. Diagnose retrieval BEFORE generation - fix retrieval issues first
6. Interpret metrics in combination - look for patterns and trade-offs
7. Set targets based on use case (high-stakes vs exploratory)
8. Iterate: baseline → diagnose → fix → re-evaluate → validate

Critical Skills:
- Implement Ragas evaluation pipelines
- Customize metrics with prompt engineering
- Create custom metrics from scratch
- Interpret results and derive actionable insights
- Balance competing metrics (precision vs recall, faithfulness vs relevancy)
