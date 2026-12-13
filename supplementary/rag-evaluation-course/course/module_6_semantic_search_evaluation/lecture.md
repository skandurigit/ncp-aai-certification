# Module 6 lecture notes

## Legacy System Evaluation

Lecture Content: Evaluating Legacy BM25 Systems with Modern Techniques

The Challenge:
Many enterprises have invested heavily in traditional keyword-based search systems
(BM25, Elasticsearch, Solr). These systems work well for exact matches but struggle
with semantic understanding. Rather than replacing them entirely, we can:

1. Evaluate them using modern LLM-based techniques
2. Identify specific weaknesses and strengths
3. Determine if/when to augment with semantic search
4. Build hybrid systems that leverage both approaches

Key Insight: Legacy systems aren't "bad" - they're optimized for different use cases.
BM25 excels at exact keyword matching, while semantic search handles conceptual queries.

### Explain bm25 limitations

BM25 excels at exact matching but lacks semantic understanding

### Modern evaluation approach

#### Llm judge

Use LLMs to evaluate semantic relevance

#### Comparative

Compare BM25 vs semantic search on same queries

#### Intent based

Evaluate based on query intent type

#### Failure analysis

Identify and quantify failure patterns

## Ragas For Non RAG

Lecture Content: Applying Ragas to Non-RAG Search Systems

Ragas was designed for RAG systems, but its evaluation methodology can be adapted
for traditional search systems. The key is understanding what each metric measures
and how to map it to search system components.

### Adaptation strategy

Adapt Ragas by focusing on retrieval metrics and skipping generation metrics

### Implementation example

```python
Focus on context_precision, context_recall, and context_relevance
```

## Hybrid Evaluation Strategies

Lecture Content: Hybrid Evaluation Strategies

Enterprise Reality: Most organizations don't replace legacy systems entirely.
Instead, they build hybrid systems that combine:
- BM25 for exact matching
- Vector search for semantic understanding
- Re-ranking for optimal ordering

Evaluating hybrid systems requires understanding how components interact.

### Hybrid architecture

Evaluate each component independently and end-to-end performance

### Evaluation methodology

#### Component level

Evaluate each retriever independently

#### Ablation

Compare single vs. hybrid performance

#### Query type

Analyze performance by query type

#### Fusion

Compare different fusion strategies

#### Cost benefit

Balance latency vs. relevance

## Ranking Algorithm Assessment

Lecture Content: Ranking Algorithm Assessment and Optimization

Ranking is critical - users typically only look at top 3-5 results.
Poor ranking means relevant documents are buried and never seen.

### Ranking metrics

#### Mrr

Position of first relevant result

#### Ndcg

Ranking quality with graded relevance

#### Precision k

Relevant documents in top K

#### Map

Average precision across queries

#### Llm judge

LLM-based relevance scoring

### Optimization strategies

- Learning to Rank with user feedback
- Cross-encoder re-ranking for top results
- Personalization based on user context
- Query expansion for better recall
- Negative feedback integration
- A/B testing for validation

## Enterprise Integration

Lecture Content: Enterprise System Integration

Real-world challenge: Enterprises have existing search infrastructure.
Evaluation must work with existing systems, not replace them.

### Integration patterns

#### Sidecar

Evaluate alongside production

#### Shadow

Compare old vs. new systems

#### Gradual

Incremental traffic migration

#### Fallback

Automatic failover on errors

#### Api wrapper

Unified interface for multiple backends

### Practical considerations

- Ensure data privacy and compliance
- Minimize performance impact on production
- Manage LLM evaluation costs
- Demonstrate value to stakeholders
- Implement continuous monitoring

## Lecture summary

Module 6: Semantic Search System Evaluation - Key Takeaways

1. **Legacy Systems Have Value**:
   - BM25 excels at exact matching
   - Don't replace - augment with semantic search
   - Build hybrid systems leveraging both strengths

2. **Ragas Adapts to Non-RAG Systems**:
   - Focus on retrieval metrics (precision, recall, relevance)
   - Skip generation metrics (faithfulness, answer relevancy)
   - Use LLM-as-a-Judge for semantic relevance

3. **Hybrid Evaluation is Multi-Dimensional**:
   - Evaluate components independently
   - Measure end-to-end performance
   - Use ablation studies to quantify contributions

4. **Ranking Quality is Critical**:
   - Users only see top results
   - Use NDCG, MRR, and LLM-based scoring
   - Optimize with learning to rank and re-ranking

5. **Enterprise Integration Requires Care**:
   - Use sidecar or shadow mode evaluation
   - Ensure data privacy and compliance
   - Manage costs and performance impact
   - Demonstrate value to stakeholders

Next Steps:
- Hands-on: Implement semantic search evaluation with LLM-as-a-Judge
- Practice: Compare RAG vs. traditional search performance
- Apply: Evaluate hybrid systems in your domain

## Nvidia integration

NVIDIA Tools for Semantic Search Evaluation:

1. **NVIDIA NIM for Embeddings**:
   - Use NV-Embed-v2 for vector search
   - Compare with BM25 on same queries
   - Measure semantic understanding improvement

2. **NVIDIA NIMs for LLM-as-a-Judge**:
   - Llama-3.1-70B-Instruct for relevance scoring
   - Mistral-Large for complex evaluations
   - Cost-effective evaluation at scale

3. **NVIDIA Triton Inference Server**:
   - Deploy evaluation pipelines in production
   - Batch processing for efficiency
   - Real-time monitoring and metrics

4. **NVIDIA NeMo**:
   - Build custom ranking models
   - Fine-tune for domain-specific ranking
   - Integrate with existing search infrastructure

Reference: NVIDIA Agent Intelligence Toolkit for production deployment patterns
