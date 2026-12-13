# Hybrid Search System Evaluation Challenge

## Description

You are a search engineer at a company with a legacy BM25-based search system.
Users are complaining that the search doesn't understand their intent and misses
relevant documents when they use different terminology.

Your task is to:
1. Evaluate the current BM25 system to quantify the problems
2. Implement a semantic search alternative using embeddings
3. Build a hybrid system combining both approaches
4. Evaluate all three systems and recommend the best approach
5. Optimize the chosen system based on evaluation results

You'll work with a real dataset and use LLM-as-a-Judge for evaluation.

## Objectives

- Evaluate legacy BM25 system with modern metrics
- Implement semantic search using NVIDIA NIM embeddings
- Build hybrid search with Reciprocal Rank Fusion
- Compare all three approaches quantitatively
- Generate optimization recommendations based on data

## Requirements

- Implement BM25 search (can use existing library like rank_bm25)
- Implement vector search using NVIDIA NV-Embed-v2
- Implement hybrid fusion using RRF or weighted combination
- Evaluate using Context Precision, Recall, and Relevance
- Create comparison report with visualizations
- Provide optimization suggestions with expected impact
- Document your methodology and findings

## Deliverables

- Python notebook or script with all implementations
- Evaluation results for all three systems (BM25, Vector, Hybrid)
- Comparison report with metric tables and charts
- Optimization recommendations document
- README explaining your approach and findings

## Evaluation rubric

### Implementation (40 points)

#### Bm25 search

10 points - Correctly implements BM25 ranking

#### Vector search

10 points - Uses embeddings and similarity search

#### Hybrid fusion

10 points - Properly combines results from both systems

#### Code quality

10 points - Clean, documented, well-structured code

### Evaluation (30 points)

#### Metric computation

10 points - Correctly computes precision, recall, relevance

#### Llm-as-a-judge

10 points - Uses LLM for semantic relevance assessment

#### Comparative analysis

10 points - Fair comparison across all systems

### Analysis (20 points)

#### Insights

10 points - Identifies strengths/weaknesses of each approach

#### Recommendations

10 points - Data-driven optimization suggestions

### Documentation (10 points)

#### Clarity

5 points - Clear explanation of methodology

#### Completeness

5 points - All findings documented

## Bonus tasks

- +5 points: Implement query classification to route queries intelligently
- +5 points: Add re-ranking stage with cross-encoder
- +5 points: Implement A/B testing simulation
- +10 points: Deploy as API and create simple UI

## Estimated time

4-6 hours

## Implementation template

```python
# Hybrid Search System Evaluation Challenge
# Your Name
# Date

## Part 1: BM25 Implementation

```python
from rank_bm25 import BM25Okapi
import numpy as np

def implement_bm25_search(query: str, documents: List[Dict]) -> List[Dict]:
    '''
    Implement BM25 search.
    
    TODO:
    1. Tokenize documents
    2. Create BM25 index
    3. Search and rank results
    4. Return top 10 results with scores
    '''
    pass
```

## Part 2: Vector Search Implementation

```python
from sentence_transformers import SentenceTransformer

def implement_vector_search(query: str, documents: List[Dict]) -> List[Dict]:
    '''
    Implement semantic search using embeddings.
    
    TODO:
    1. Load NVIDIA NV-Embed-v2 or similar model
    2. Embed query and documents
    3. Compute cosine similarity
    4. Return top 10 results with scores
    '''
    pass
```

## Part 3: Hybrid Fusion

```python
def reciprocal_rank_fusion(
    bm25_results: List[Dict],
    vector_results: List[Dict],
    k: int = 60
) -> List[Dict]:
    '''
    Combine results using RRF.
    
    TODO:
    1. Implement RRF formula: score = Σ 1/(k + rank)
    2. Combine scores from both systems
    3. Re-rank by combined score
    4. Return top 10 results
    '''
    pass
```

## Part 4: Evaluation

```python
from src.evaluation.semantic_search import SemanticSearchEvaluator

def evaluate_all_systems():
    '''
    Evaluate BM25, Vector, and Hybrid systems.
    
    TODO:
    1. Run all systems on test queries
    2. Compute precision, recall, relevance
    3. Use LLM-as-a-Judge for semantic assessment
    4. Create comparison table
    '''
    pass
```

## Part 5: Analysis and Recommendations

'''
TODO:
1. Analyze which system performs best overall
2. Identify query types where each system excels
3. Provide optimization recommendations
4. Estimate expected impact of improvements
'''
```

[Interactive challenge notebook](hands_on_challenge.ipynb)
