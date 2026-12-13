# Module 6: Semantic Search System Evaluation

## Slide 1: Module 6: Semantic Search System Evaluation

Evaluating Legacy and Hybrid Systems

Learning Objectives:
• Evaluate legacy BM25 systems with modern techniques
• Apply Ragas to non-RAG search systems
• Implement hybrid evaluation strategies
• Assess ranking algorithm performance
• Support enterprise migration scenarios

**Visual Notes:** Title slide with legacy-to-modern transition visual

**Speaker Notes:** 90-120 minutes. Enterprise-focused. Addresses real-world migration challenges.

---

## Slide 2: The Enterprise Reality: Legacy Systems

Why Legacy Search Matters

Enterprise Challenges:
• Existing BM25 systems in production
• Can't replace overnight (risk, cost, complexity)
• Need to evaluate current performance
• Gradual migration to semantic search
• Hybrid approaches during transition

Key Insight:
Modern evaluation techniques can assess legacy systems
Don't need to rebuild to measure quality

**Visual Notes:** Enterprise architecture showing legacy and modern components

**Speaker Notes:** This resonates with students working in enterprises. Most have legacy systems.

---

## Slide 3: Applying Ragas to Non-RAG Systems

Adapting RAG Metrics for Search

Key Adaptation:
• RAG = Retrieval + Generation
• Search = Retrieval only
• Solution: Use retrieval metrics, skip generation metrics

Applicable Metrics:
✓ Context Precision (ranking quality)
✓ Context Recall (coverage)
✓ Context Relevance (retrieval quality)

Not Applicable:
✗ Faithfulness (no generation)
✗ Answer Relevancy (no generation)


```mermaid
graph LR
    A[Query] --> B[BM25 Search]
    B --> C[Retrieved Results]
    C --> D[Ragas Retrieval Metrics]
    D --> E[Evaluation Report]
    
    style B fill:#ffe1e1
    style D fill:#e1f5ff
```


**Visual Notes:** Adaptation diagram showing metric mapping

**Speaker Notes:** This is the key insight. Ragas is flexible enough for non-RAG systems.

---

## Slide 4: Evaluating BM25 with LLM-as-a-Judge

Modern Evaluation for Traditional Search

Process:
1. Run BM25 search on test queries
2. Collect top-k results
3. Use LLM to judge relevance of each result
4. Calculate precision, recall, NDCG
5. Compare with ground truth or human judgments

Benefits:
• Semantic relevance assessment (not just keyword match)
• Scalable evaluation
• Consistent scoring
• Identifies specific failure cases

**Visual Notes:** BM25 evaluation pipeline diagram

**Speaker Notes:** This gives enterprises a way to measure current system quality objectively.

---

## Slide 5: Hybrid Evaluation Strategies

Evaluating Combined Systems

Hybrid System Architecture:
• BM25 retrieval (keyword matching)
• Vector search (semantic matching)
• Re-ranking (LLM-based scoring)
• Final merged results

Evaluation Approach:
1. Evaluate each component independently
2. Measure component contribution
3. Assess final merged results
4. Identify bottlenecks
5. Optimize weakest component


```mermaid
graph TB
    A[Query] --> B[BM25]
    A --> C[Vector Search]
    B --> D[Merge]
    C --> D
    D --> E[Re-ranker]
    E --> F[Final Results]
    
    B -.->|Eval| G[BM25 Metrics]
    C -.->|Eval| H[Vector Metrics]
    E -.->|Eval| I[Re-ranking Metrics]
    F -.->|Eval| J[End-to-End Metrics]
```


**Visual Notes:** Multi-stage evaluation architecture

**Speaker Notes:** Component-level evaluation is critical. Can't optimize what you don't measure.

---

## Slide 6: Ranking Algorithm Assessment

Measuring Ranking Quality

Key Metrics:
• Precision@k: Relevance in top-k results
• Recall@k: Coverage in top-k results
• NDCG: Normalized Discounted Cumulative Gain
• MRR: Mean Reciprocal Rank

NDCG Explained:
• Considers position of relevant results
• Higher weight for top positions
• Score: 0 (worst) to 1 (perfect)
• Industry standard for ranking evaluation

Example: NDCG@10 = 0.85 (good ranking)

**Visual Notes:** NDCG calculation example with visualization

**Speaker Notes:** NDCG is the gold standard for ranking. Students should understand the formula.

---

## Slide 7: Comparing RAG vs Traditional Search

Head-to-Head Evaluation

Comparison Dimensions:
• Retrieval quality (precision, recall)
• Response quality (for RAG)
• Latency and throughput
• Cost per query
• User satisfaction

Typical Findings:
• RAG: Better semantic understanding, higher cost
• BM25: Faster, cheaper, good for exact matches
• Hybrid: Best of both, more complex

Decision Framework:
• Use case requirements
• Budget constraints
• Latency requirements
• Accuracy needs

**Visual Notes:** Comparison matrix with scores

**Speaker Notes:** No universal winner. Choice depends on requirements and constraints.

---

## Slide 8: Integration with Enterprise Systems

Real-World Deployment Considerations

Integration Challenges:
• Existing search infrastructure
• Data pipelines and ETL
• Authentication and authorization
• Monitoring and logging
• SLA requirements

Evaluation in Context:
• Test with production data
• Measure end-to-end latency
• Assess scalability
• Validate compliance requirements
• User acceptance testing

**Visual Notes:** Enterprise integration architecture diagram

**Speaker Notes:** Evaluation doesn't stop at accuracy. Must consider operational requirements.

---

## Slide 9: Migration Strategies

From Legacy to Modern Search

Gradual Migration Approach:
1. Baseline: Evaluate current BM25 system
2. Pilot: Deploy semantic search for subset
3. A/B Test: Compare BM25 vs semantic
4. Hybrid: Combine both approaches
5. Optimize: Tune based on metrics
6. Scale: Gradual rollout

Risk Mitigation:
• Maintain BM25 as fallback
• Monitor metrics continuously
• Rollback capability
• Incremental user migration

**Visual Notes:** Migration timeline with milestones

**Speaker Notes:** This is how real enterprises migrate. Not big-bang replacement.

---

## Slide 10: Hands-On: Notebook 6

Semantic Search Evaluation Exercise

You will:
• Evaluate semantic search with LLM-as-a-Judge
• Apply Ragas metrics to BM25 system
• Compare RAG vs traditional search performance
• Implement hybrid evaluation workflow
• Analyze component contributions
• Debug intentional bugs

Key Skills:
• Legacy system evaluation
• Comparative analysis
• Hybrid system assessment

**Visual Notes:** Notebook screenshot with comparison dashboard

**Speaker Notes:** Give 25-30 minutes. Focus on comparative analysis skills.

---

## Slide 11: Module 6 Summary

Key Takeaways:

✓ Legacy BM25 systems can be evaluated with modern techniques
✓ Ragas metrics apply to non-RAG search systems
✓ Hybrid evaluation requires component-level assessment
✓ NDCG is the standard for ranking quality
✓ Migration requires gradual, measured approach

Next Module: Production Deployment and Advanced Topics
• Continuous evaluation in production
• Monitoring and observability
• A/B testing frameworks

**Visual Notes:** Summary with migration roadmap

**Speaker Notes:** This module bridges theory and enterprise reality. Take questions. 5-minute break.

---
