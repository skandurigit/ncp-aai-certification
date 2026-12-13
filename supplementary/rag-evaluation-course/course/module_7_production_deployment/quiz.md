# Module 7 quiz

Time limit is 20 minutes. Passing score is 70%.

## Question 1

You're deploying a RAG system for a news aggregation service. Recent articles should be prioritized over older ones. Which temporal data handling strategy is most appropriate?

- A) Sliding window approach - only consider articles from last 30 days
- B) Exponential decay scoring - apply time-based decay to similarity scores
- C) Version-aware retrieval - track article versions
- D) No temporal handling - treat all articles equally

## Question 2

Your healthcare RAG system must comply with HIPAA. Which of the following is NOT a required HIPAA compliance measure?

- A) Encrypt Protected Health Information (PHI) at rest and in transit
- B) Implement audit trails logging all access to PHI
- C) Require user consent before processing any data
- D) Establish Business Associate Agreements with third-party services

## Question 3

You're implementing continuous evaluation for a production RAG system. Which metric would be LEAST useful for detecting system degradation?

- A) Faithfulness score (from sampled queries)
- B) P95 query latency
- C) Total number of unique users
- D) Error rate (failed queries / total queries)

## Question 4

You're profiling a RAG pipeline and find:
- Embedding: 100ms (7%)
- Retrieval: 50ms (4%)
- Augmentation: 10ms (1%)
- Generation: 1200ms (88%)

Which optimization would have the GREATEST impact on latency?

- A) Use a smaller embedding model to reduce embedding time by 50%
- B) Implement response caching to avoid generation for common queries
- C) Optimize vector search to reduce retrieval time by 50%
- D) Pre-format context templates to reduce augmentation time by 50%

## Question 5

You're running an A/B test comparing two embedding models. After 1000 queries per variant, you find:
- Variant A: context_precision = 0.82
- Variant B: context_precision = 0.84
- P-value = 0.12

What should you conclude?

- A) Variant B is better; promote it to production immediately
- B) The difference is not statistically significant; continue testing or keep variant A
- C) Variant A is better because it has lower variance
- D) The test is invalid because sample size is too small

## Question 6

Your production RAG system costs $0.005 per query. You want to reduce costs to $0.003 per query while maintaining quality above 0.80. Which strategy is LEAST likely to achieve this?

- A) Implement response caching for common queries
- B) Use query routing to send simple queries to smaller models
- C) Increase the number of retrieved documents (top_k) from 5 to 10
- D) Reduce context window size by filtering less relevant chunks

## Question 7

You're deploying a multi-language RAG system supporting English, Spanish, and Arabic. Which approach is most appropriate for handling Arabic queries?

- A) Use the same English embedding model for all languages
- B) Translate Arabic queries to English, process, then translate back
- C) Use a multilingual embedding model or Arabic-specific model
- D) Reject Arabic queries and only support English and Spanish

## Question 8

Your monitoring dashboard shows:
- P95 latency: 2500ms (threshold: 2000ms)
- Error rate: 0.03 (threshold: 0.05)
- Faithfulness: 0.68 (threshold: 0.70)

Which alert should be prioritized FIRST?

- A) P95 latency exceeding threshold
- B) Error rate approaching threshold
- C) Faithfulness below threshold
- D) All alerts have equal priority

## Question 9

You're implementing GDPR 'right to be forgotten' for your RAG system. Which component requires the MOST complex implementation?

- A) Deleting user data from the source database
- B) Removing user data from vector store embeddings
- C) Clearing user data from application logs
- D) Updating user consent records

## Question 10

You're designing a feedback loop for continuous improvement. Which implicit feedback signal is MOST reliable for detecting poor responses?

- A) User spent 30+ seconds reading the response
- B) User asked a follow-up question within 10 seconds
- C) User copied the response to clipboard
- D) User closed the application after receiving response

<details>
<summary>Answers and explanations</summary>

## Question 1

**Answer**

B

Exponential decay scoring is ideal for news aggregation because it:
- Gradually reduces relevance of older articles
- Doesn't completely exclude older articles (unlike sliding window)
- Allows tuning decay rate (λ) based on content type
- Balances semantic similarity with temporal relevance

Formula: score_final = score_semantic * exp(-λ * age_days)

Sliding window (A) would completely exclude older articles, which may still be relevant. Version-aware retrieval (C) is for document versioning, not time-based prioritization. No temporal handling (D) would treat 5-year-old news the same as today's news.

## Question 2

**Answer**

C

User consent (C) is a GDPR requirement, not specifically a HIPAA requirement.

HIPAA focuses on:
- Security: Encryption, access controls (A)
- Accountability: Audit trails, logging (B)
- Business relationships: BAAs with vendors (D)
- Privacy: De-identification, minimum necessary principle

While consent may be required for some healthcare uses, HIPAA primarily focuses on protecting PHI through technical and administrative safeguards rather than consent management. GDPR, on the other hand, makes consent a central requirement for data processing.

## Question 3

**Answer**

C

Total number of unique users (C) is a business metric, not a system health metric.

For detecting system degradation, you need metrics that reflect:
- Quality: Faithfulness, relevancy (A) - detects quality issues
- Performance: Latency percentiles (B) - detects slowdowns
- Reliability: Error rates (D) - detects failures

User count may increase or decrease for business reasons unrelated to system health. A degraded system might still have many users (they just get poor results). Conversely, a healthy system might have fewer users due to seasonality or marketing changes.

The key is to monitor metrics that directly reflect system behavior, not business outcomes.

## Question 4

**Answer**

B

Response caching (B) has the greatest impact because:
- Generation is 88% of total latency (1200ms)
- Caching can eliminate generation entirely for cached queries
- Even 20% cache hit rate saves 240ms average (20% * 1200ms)

Other optimizations have limited impact:
- (A) 50% embedding reduction = 50ms savings (only 4% improvement)
- (C) 50% retrieval reduction = 25ms savings (only 2% improvement)
- (D) 50% augmentation reduction = 5ms savings (only 0.4% improvement)

This demonstrates the importance of profiling: optimize the bottleneck first. Amdahl's Law: speedup is limited by the fraction of time spent in the optimized component.

## Question 5

**Answer**

B

The difference is not statistically significant (B) because p-value = 0.12 > 0.05.

Statistical significance interpretation:
- P-value < 0.05: Significant difference (reject null hypothesis)
- P-value ≥ 0.05: Not significant (fail to reject null hypothesis)

With p = 0.12, there's a 12% chance the observed difference is due to random variation. This is too high to confidently conclude variant B is better.

Options:
1. Continue testing to increase sample size and statistical power
2. Keep variant A (baseline) since improvement isn't proven
3. Consider practical significance: is 2.4% improvement worth the risk?

(A) is wrong: don't promote without statistical significance
(C) is wrong: we're not comparing variance
(D) is wrong: 1000 samples per variant is typically sufficient

## Question 6

**Answer**

C

Increasing top_k from 5 to 10 (C) would INCREASE costs, not reduce them:
- More documents = more tokens in context
- More tokens = higher LLM generation cost
- Typical cost increase: 40-50%

Cost-reducing strategies:
- (A) Caching: Eliminates generation cost for cached queries (20-40% savings)
- (B) Query routing: Uses cheaper models for simple queries (15-30% savings)
- (D) Smaller context: Fewer tokens = lower cost (10-20% savings)

Cost optimization principles:
1. Reduce LLM token usage (biggest cost driver)
2. Cache when possible
3. Use smaller models when appropriate
4. Batch requests
5. Monitor quality to ensure optimizations don't degrade performance

## Question 7

**Answer**

C

Use multilingual or Arabic-specific embedding models (C) because:
- Arabic has different script (right-to-left, non-Latin)
- English models perform poorly on Arabic text
- Multilingual models (e.g., LaBSE, multilingual-e5) support 100+ languages
- Arabic-specific models (e.g., arabic-bert) optimize for Arabic nuances

Why other options fail:
(A) English models: Poor performance on non-Latin scripts
(B) Translation: Loses nuance, adds latency and cost, translation errors compound
(D) Rejecting queries: Unacceptable for multi-language requirements

Best practices for multi-language RAG:
1. Detect language early
2. Route to language-appropriate pipeline
3. Use multilingual models for cross-lingual retrieval
4. Evaluate per-language performance separately
5. Consider cultural context, not just language

## Question 8

**Answer**

C

Faithfulness below threshold (C) should be prioritized because:
- Quality issues directly impact user trust and safety
- Low faithfulness means hallucinations (incorrect information)
- In domains like healthcare or finance, this is critical
- Users may not notice quality issues immediately (unlike latency)

Alert priority framework:
1. Quality/Safety: Faithfulness, accuracy (highest priority)
2. Reliability: Error rates, availability
3. Performance: Latency, throughput
4. Cost: Budget overruns

Reasoning:
- (A) Latency: Users notice, but system still works
- (B) Error rate: Still below threshold (3% < 5%)
- (C) Faithfulness: Below threshold, users getting wrong information

In production, a slow correct answer is better than a fast incorrect answer.

## Question 9

**Answer**

B

Removing data from vector store embeddings (B) is most complex because:

Challenges:
1. Embeddings are high-dimensional vectors, not searchable by content
2. Need to maintain metadata linking embeddings to source data
3. Vector stores may not support efficient deletion
4. May need to re-index entire collection
5. Embeddings may be cached or replicated

Implementation approaches:
- Maintain document_id → embedding_id mapping
- Implement soft deletion with filtering
- Periodic re-indexing to remove deleted documents
- Use vector stores with deletion support (e.g., Pinecone, Milvus)

Other components are simpler:
(A) Database deletion: Standard SQL DELETE
(C) Log clearing: Log rotation or filtering
(D) Consent updates: Database update

This is why GDPR compliance requires careful architecture planning from the start.

## Question 10

**Answer**

B

Quick follow-up questions (B) are the most reliable negative signal because:
- Indicates user didn't get satisfactory answer
- User needs clarification or different information
- Strong correlation with dissatisfaction
- Actionable: can analyze what was missing

Other signals are ambiguous:
(A) Long reading time: Could indicate interest OR confusion
(C) Copying response: Usually positive (user found it useful)
(D) Closing app: Could be satisfaction OR frustration

Feedback signal reliability:
1. Explicit feedback (thumbs up/down): Most reliable but low volume
2. Quick follow-ups: Reliable negative signal
3. Session abandonment: Moderate reliability
4. Time on page: Low reliability (ambiguous)

Best practice: Combine multiple signals with explicit feedback for training data.

</details>
