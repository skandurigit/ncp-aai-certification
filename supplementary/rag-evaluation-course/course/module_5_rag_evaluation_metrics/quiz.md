# Module 5 quiz

## Question 1

Why do traditional NLP metrics like BLEU and ROUGE fail for RAG evaluation?

- A) They are too computationally expensive
- B) They only measure n-gram overlap and miss semantic equivalence
- C) They require ground truth answers which are hard to obtain
- D) They cannot handle multiple languages

## Question 2

What is the primary advantage of LLM-as-a-Judge methodology?

- A) It's cheaper than human evaluation
- B) It provides semantic understanding beyond exact word matching
- C) It never makes mistakes in evaluation
- D) It doesn't require any prompt engineering

## Question 3

Which limitation of LLM-as-a-Judge is most critical to address in production?

- A) Position bias (favoring certain answer positions)
- B) Hallucination during evaluation
- C) Computational cost of API calls
- D) Difficulty in prompt engineering

## Question 4

What does the Faithfulness metric measure in RAG evaluation?

- A) Whether the response is relevant to the question
- B) Whether claims in the response are supported by retrieved context
- C) Whether the retrieved context is relevant to the question
- D) Whether the response matches the ground truth answer

## Question 5

A RAG system has Faithfulness=0.95 but Answer Relevancy=0.55. What is the most likely diagnosis?

- A) The LLM is hallucinating information
- B) The retrieval system is getting irrelevant documents
- C) The LLM is being too conservative or retrieval is poor
- D) The evaluation metrics are misconfigured

## Question 6

What does Context Recall measure in RAG evaluation?

- A) Percentage of retrieved documents that are relevant
- B) Whether retrieved context contains all necessary information from ground truth
- C) How well the LLM remembers previous context
- D) Ranking quality of retrieved documents

## Question 7

A system has Context Precision=0.45 and Context Recall=0.85. What optimization should you prioritize?

- A) Increase k (number of retrieved documents)
- B) Add a re-ranking stage to filter irrelevant documents
- C) Improve the embedding model
- D) Adjust the generation prompt

## Question 8

When customizing a Ragas metric for a specific domain, what is the most important element to modify?

- A) The metric name
- B) The prompt template with domain-specific criteria
- C) The scoring range (e.g., 0-10 instead of 0-1)
- D) The LLM model used for evaluation

<details>
<summary>Answers and explanations</summary>

## Question 1

**Answer**

B

Correct Answer: B

Traditional metrics like BLEU and ROUGE measure n-gram overlap between generated text and reference text. This fails for RAG because:
- They miss semantic equivalence (different words, same meaning)
- They can't assess faithfulness (whether claims are supported)
- They don't evaluate relevance or context usage
- They penalize valid paraphrasing

Example: 'The capital is Paris' vs 'Paris is the capital' have different n-grams but identical meaning. BLEU would score this poorly, but semantically they're equivalent.

Why other options are wrong:
A) Computational cost is not the issue - these metrics are actually fast
C) Ground truth is needed for many metrics, not unique to BLEU/ROUGE
D) Language support is not the primary limitation

## Question 2

**Answer**

B

Correct Answer: B

The primary advantage of LLM-as-a-Judge is semantic understanding. LLMs can:
- Understand paraphrasing and semantic equivalence
- Assess complex criteria like faithfulness and relevance
- Evaluate nuanced aspects like tone and appropriateness
- Provide reasoning for their judgments

Why other options are wrong:
A) While often cheaper than humans, cost is not the PRIMARY advantage
C) LLMs can make mistakes - they have limitations like bias and hallucination
D) LLM-as-a-Judge requires careful prompt engineering for good results

## Question 3

**Answer**

B

Correct Answer: B

Hallucination during evaluation is the most critical limitation because:
- The judge LLM might fabricate facts when evaluating
- This leads to incorrect evaluation scores
- It undermines trust in the evaluation system
- It can cause wrong optimization decisions

Mitigation strategies:
- Use multiple judge LLMs and ensemble results
- Validate judge outputs against ground truth samples
- Use structured output formats (JSON) to reduce hallucination
- Periodically audit judge decisions with human review

Why other options are less critical:
A) Position bias can be mitigated by randomizing answer order
C) Cost is manageable with batching and caching
D) Prompt engineering is a one-time effort, not ongoing risk

## Question 4

**Answer**

B

Correct Answer: B

Faithfulness measures whether claims in the generated response are supported by the retrieved context. This is THE most critical metric for RAG systems because it prevents hallucination.

How it works:
1. Extract individual claims from the response
2. Verify each claim against the retrieved context
3. Score = (verified_claims / total_claims)

Example:
Context: 'Paris is the capital of France.'
Response: 'Paris is the capital of France with 50 million people.'
Claims: [Paris is capital ✓, Population 50M ✗]
Faithfulness: 1/2 = 0.5

Why other options are wrong:
A) That's Answer Relevancy, not Faithfulness
C) That's Context Relevance, not Faithfulness
D) That's Answer Correctness, not Faithfulness

## Question 5

**Answer**

C

Correct Answer: C

High Faithfulness + Low Relevancy pattern indicates:
- LLM is accurately using context (high faithfulness)
- But responses don't address the question well (low relevancy)

Root causes:
1. LLM is being too conservative (only repeating context)
2. Retrieved context is not relevant to the question
3. LLM is not synthesizing information effectively

Diagnostic steps:
1. Check Context Relevance metric - is retrieval getting good docs?
2. If retrieval is good, adjust generation prompt to be more direct
3. If retrieval is poor, fix retrieval before generation

Why other options are wrong:
A) High faithfulness means NO hallucination
B) This would cause low faithfulness too
D) The pattern is consistent and meaningful, not a configuration error

## Question 6

**Answer**

B

Correct Answer: B

Context Recall measures coverage - whether the retrieved documents contain ALL the information needed to answer the question (compared to ground truth).

Formula: recall = (ground_truth_facts_in_context / total_ground_truth_facts)

Example:
Question: 'What are flu symptoms?'
Ground Truth: 'Fever, cough, fatigue, body aches'
Retrieved Context: 'Flu symptoms include fever and cough.'
Recall: 2/4 = 0.5 (missing fatigue and body aches)

Low recall means:
- Missing information in retrieval
- Incomplete answers likely
- Need to increase k or improve retrieval

Why other options are wrong:
A) That's Context Relevance (filtering), not Recall (coverage)
C) This is not about LLM memory, it's about retrieval completeness
D) That's Context Precision, not Recall

## Question 7

**Answer**

B

Correct Answer: B

Low Precision + High Recall pattern means:
- Retrieval is getting all necessary information (high recall)
- But also getting too much irrelevant content (low precision)

This is a 'too broad' retrieval problem.

Best solution: Add re-ranking stage
- Re-ranker filters out irrelevant documents
- Maintains high recall (keeps relevant docs)
- Improves precision (removes irrelevant docs)
- Cross-encoder models work well for re-ranking

Why other options are wrong:
A) Increasing k would make precision WORSE (more irrelevant docs)
C) Better embeddings help, but re-ranking is more direct solution
D) Generation prompt won't fix retrieval issues - fix retrieval first!

## Question 8

**Answer**

B

Correct Answer: B

The prompt template is the most important element to customize because:
- It defines the evaluation criteria
- It provides domain-specific context to the judge LLM
- It determines what aspects are evaluated
- It directly impacts evaluation quality

Example customization for medical domain:
Standard: 'Evaluate if response is supported by context'
Medical: 'Evaluate if medical response is supported by clinical context. Consider medical terminology accuracy, clinical guidelines compliance, and evidence-based recommendations.'

Best practices:
- Add domain-specific terminology
- Include relevant evaluation criteria
- Provide examples of good/bad responses
- Use clear scoring rubrics

Why other options are less important:
A) Name is just a label, doesn't affect evaluation
C) Scoring range is convention, 0-1 is standard and works well
D) Model matters, but prompt engineering has bigger impact

</details>
