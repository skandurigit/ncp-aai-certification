# Evaluation Metrics

> Module 03: Evaluation and Tuning — exam weight 13%.

### 1.1 Why Evaluate Agents?

**Agent evaluation** is critical for:
- **Quality Assurance** - Ensure agents meet performance standards
- **Optimization** - Identify areas for improvement
- **Comparison** - Choose between different architectures or models
- **Monitoring** - Detect degradation in production
- **Trust** - Build confidence in agent reliability

### 1.2 Evaluation Dimensions

| Dimension | What It Measures | Example Metrics |
|-----------|------------------|-----------------|
| **Accuracy** | Correctness of responses | Precision, recall, F1, exact match |
| **Relevance** | Appropriateness to query | Semantic similarity, relevance score |
| **Faithfulness** | Grounding in source data | Hallucination rate, citation accuracy |
| **Latency** | Response time | P50, P95, P99 latency |
| **Cost** | Resource consumption | Tokens used, API costs, compute time |
| **Robustness** | Handling edge cases | Error rate, recovery success |
| **Safety** | Avoiding harmful outputs | Toxicity score, guardrail triggers |
| **User Satisfaction** | Human perception | Ratings, thumbs up/down, NPS |

> 📝 **EXAM TIP**
> 
> Understand the trade-offs between dimensions. Improving accuracy often increases latency and cost. Scenario questions test your ability to balance these trade-offs.


---

---

### 2.1 Retrieval Metrics

**Retrieval quality** determines how well the agent finds relevant information.

**Key Metrics:**

**1. Precision@K**
- Measures: Proportion of retrieved documents that are relevant
- Formula: `Precision@K = (Relevant docs in top K) / K`
- Use when: You want high-quality results, even if incomplete

**2. Recall@K**
- Measures: Proportion of all relevant documents that were retrieved
- Formula: `Recall@K = (Relevant docs in top K) / (Total relevant docs)`
- Use when: Completeness is more important than precision

**3. Mean Reciprocal Rank (MRR)**
- Measures: How quickly the first relevant result appears
- Formula: `MRR = 1 / (Rank of first relevant result)`
- Use when: Users typically look at top results only

**4. Normalized Discounted Cumulative Gain (NDCG)**
- Measures: Quality of ranking with position weighting
- Formula: `NDCG = DCG / IDCG` (where IDCG is ideal DCG)
- Use when: Ranking order matters significantly

```python
from typing import List, Set

def precision_at_k(retrieved: List[str], relevant: Set[str], k: int) -> float:
    """Calculate Precision@K"""
    retrieved_k = retrieved[:k]
    relevant_retrieved = len([doc for doc in retrieved_k if doc in relevant])
    return relevant_retrieved / k if k > 0 else 0.0

def recall_at_k(retrieved: List[str], relevant: Set[str], k: int) -> float:
    """Calculate Recall@K"""
    retrieved_k = retrieved[:k]
    relevant_retrieved = len([doc for doc in retrieved_k if doc in relevant])
    return relevant_retrieved / len(relevant) if len(relevant) > 0 else 0.0

def mean_reciprocal_rank(retrieved: List[str], relevant: Set[str]) -> float:
    """Calculate MRR"""
    for i, doc in enumerate(retrieved, 1):
        if doc in relevant:
            return 1.0 / i
    return 0.0

def f1_score(precision: float, recall: float) -> float:
    """Calculate F1 score from precision and recall"""
    if precision + recall == 0:
        return 0.0
    return 2 * (precision * recall) / (precision + recall)

# Example usage
retrieved_docs = ["doc1", "doc3", "doc5", "doc2", "doc7"]
relevant_docs = {"doc1", "doc2", "doc4", "doc6"}

p_at_3 = precision_at_k(retrieved_docs, relevant_docs, k=3)
r_at_3 = recall_at_k(retrieved_docs, relevant_docs, k=3)
mrr = mean_reciprocal_rank(retrieved_docs, relevant_docs)
f1 = f1_score(p_at_3, r_at_3)

print(f"Precision@3: {p_at_3:.2f}")  # 0.67 (2 out of 3 relevant)
print(f"Recall@3: {r_at_3:.2f}")     # 0.50 (2 out of 4 found)
print(f"MRR: {mrr:.2f}")              # 1.00 (first result relevant)
print(f"F1@3: {f1:.2f}")              # 0.57
```

### 2.2 Generation Metrics

**Generation quality** measures how well the agent produces responses.

**1. BLEU (Bilingual Evaluation Understudy)**
- Measures: N-gram overlap with reference answers
- Range: 0-1 (higher is better)
- Use when: Exact wording matters (translations, code)

**2. ROUGE (Recall-Oriented Understudy for Gisting Evaluation)**
- Measures: Recall of n-grams from reference
- Variants: ROUGE-1 (unigrams), ROUGE-2 (bigrams), ROUGE-L (longest common subsequence)
- Use when: Summarization quality matters

**3. BERTScore**
- Measures: Semantic similarity using embeddings
- Range: 0-1 (higher is better)
- Use when: Meaning matters more than exact words

```python
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from rouge_score import rouge_scorer
from bert_score import score as bert_score

def calculate_bleu(reference: str, candidate: str) -> float:
    """Calculate BLEU score"""
    reference_tokens = [reference.split()]
    candidate_tokens = candidate.split()
    
    smoothing = SmoothingFunction().method1
    return sentence_bleu(reference_tokens, candidate_tokens, smoothing_function=smoothing)

def calculate_rouge(reference: str, candidate: str) -> dict:
    """Calculate ROUGE scores"""
    scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)
    scores = scorer.score(reference, candidate)
    
    return {
        'rouge1': scores['rouge1'].fmeasure,
        'rouge2': scores['rouge2'].fmeasure,
        'rougeL': scores['rougeL'].fmeasure
    }

def calculate_bertscore(references: List[str], candidates: List[str]) -> dict:
    """Calculate BERTScore"""
    P, R, F1 = bert_score(candidates, references, lang='en', verbose=False)
    
    return {
        'precision': P.mean().item(),
        'recall': R.mean().item(),
        'f1': F1.mean().item()
    }

# Example usage
reference = "The capital of France is Paris, known for the Eiffel Tower."
candidate = "Paris is the capital of France and home to the Eiffel Tower."

bleu = calculate_bleu(reference, candidate)
rouge = calculate_rouge(reference, candidate)
bert = calculate_bertscore([reference], [candidate])

print(f"BLEU: {bleu:.3f}")
print(f"ROUGE-1: {rouge['rouge1']:.3f}")
print(f"ROUGE-L: {rouge['rougeL']:.3f}")
print(f"BERTScore F1: {bert['f1']:.3f}")
```

### 2.3 RAG-Specific Metrics

**Faithfulness (Groundedness)**
- Measures: Whether response is supported by retrieved context
- Critical for: Avoiding hallucinations

**Answer Relevance**
- Measures: Whether response addresses the question
- Critical for: User satisfaction

**Context Relevance**
- Measures: Whether retrieved context is useful
- Critical for: Retrieval optimization

```python
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_relevancy,
    context_recall,
    context_precision
)
from datasets import Dataset

# Prepare evaluation data
eval_data = {
    "question": [
        "What is the capital of France?",
        "Who wrote Romeo and Juliet?"
    ],
    "answer": [
        "The capital of France is Paris.",
        "William Shakespeare wrote Romeo and Juliet."
    ],
    "contexts": [
        ["Paris is the capital and largest city of France."],
        ["Romeo and Juliet is a tragedy written by William Shakespeare."]
    ],
    "ground_truth": [
        "Paris",
        "William Shakespeare"
    ]
}

dataset = Dataset.from_dict(eval_data)

# Evaluate with RAGAS
result = evaluate(
    dataset,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_relevancy,
        context_recall,
        context_precision
    ]
)

print(result)
# Output:
# {'faithfulness': 0.95, 'answer_relevancy': 0.92, 'context_relevancy': 0.88, ...}
```

**NVIDIA Agent Intelligence Toolkit Integration:**

```python
from nvidia_agent_toolkit.evaluation import RAGEvaluator
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Initialize evaluator with NVIDIA models
evaluator = RAGEvaluator(
    llm=ChatNVIDIA(model="meta/llama-3.1-70b-instruct"),
    embedding_model="nvidia/nv-embed-v1"
)

# Evaluate RAG pipeline
results = evaluator.evaluate_pipeline(
    questions=["What is RAG?", "How does vector search work?"],
    contexts=[
        ["RAG combines retrieval with generation..."],
        ["Vector search uses embeddings to find similar documents..."]
    ],
    answers=[
        "RAG is Retrieval-Augmented Generation...",
        "Vector search works by comparing embeddings..."
    ],
    ground_truths=["RAG combines retrieval and generation", "Vector search uses embeddings"]
)

print(f"Faithfulness: {results['faithfulness']:.2f}")
print(f"Answer Relevance: {results['answer_relevance']:.2f}")
print(f"Context Precision: {results['context_precision']:.2f}")
```

> 📝 **EXAM TIP**
> 
> Know the difference between retrieval metrics (Precision@K, Recall@K) and generation metrics (BLEU, ROUGE, BERTScore). RAG systems need both. Faithfulness is critical for production RAG systems.


---
