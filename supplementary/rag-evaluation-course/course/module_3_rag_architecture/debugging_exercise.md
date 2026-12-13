# Debugging Exercise: Broken RAG Pipeline

## Description

You are given a RAG pipeline with multiple bugs. Your task is to systematically diagnose and fix each issue using the component-level debugging techniques learned in Module 3.

## Instructions

- For each scenario, read the description and symptoms carefully
- Inspect the broken code to identify the bug
- Apply the systematic debugging workflow: retrieval → augmentation → generation
- Implement the fix and verify it resolves the issue
- Document your diagnosis process and reasoning

## Evaluation criteria

### Diagnosis

#### Points

10

#### Description

Correctly identifies failure type (retrieval/augmentation/generation)

### Fix implementation

#### Points

10

#### Description

Implements working fix that resolves the issue

### Reasoning

#### Points

5

#### Description

Explains diagnostic process and reasoning clearly

## Total points

25

## Time limit minutes

60

## Retrieval Returns Wrong Documents

### Description

A RAG system for course prerequisites is returning incorrect answers. When asked about CSCI 567 prerequisites, it returns information about CSCI 270 instead. The vector store search is not working correctly.

### Broken code

```python
class BrokenVectorStore:
    def search(self, query: str, top_k: int = 3):
        # BUG: Always returns first k documents regardless of query
        return self.documents[:top_k]
```

### Symptoms

- Same documents returned for different queries
- Answers are incorrect but plausible
- Retrieved documents don't match query semantically

### Hints

- Inspect what documents are being retrieved for different queries
- Check if the search method is using the query parameter
- Consider how semantic similarity should work

### Learning objectives

- Diagnose retrieval failures through inspection
- Understand importance of query-dependent search
- Implement basic relevance matching

<details>
<summary>Expected fix</summary>

Implement actual search logic that matches query to documents. Use keyword matching, embeddings, or semantic similarity to find relevant documents based on the query content.

</details>

## LLM Ignores Retrieved Context

### Description

The RAG system retrieves correct documents, but the LLM generates generic responses like 'I don't have that information' even when the answer is clearly in the retrieved context.

### Broken code

```python
class BrokenLLM:
    def generate(self, prompt: str):
        # BUG: Ignores prompt and returns generic response
        return "I don't have specific information about that."
```

### Symptoms

- LLM says 'I don't know' when answer is in context
- Responses are generic and don't use retrieved information
- Retrieved documents are correct but unused

### Hints

- Check if the LLM is actually processing the prompt
- Inspect the augmented prompt being sent to the LLM
- Consider whether the LLM is using the context or ignoring it

### Learning objectives

- Diagnose generation failures vs retrieval failures
- Understand context utilization in LLMs
- Implement context-grounded response generation

<details>
<summary>Expected fix</summary>

Implement LLM logic that actually processes the prompt and uses the context. Extract information from the prompt and generate responses based on the provided context, not generic fallbacks.

</details>

## Context Lost in Augmentation

### Description

The retrieval stage finds correct documents, but the augmentation stage truncates the context due to token limits, causing the LLM to miss critical information.

### Broken code

```python
class BrokenAugmenter:
    def augment(self, query: str, contexts: List[str]):
        # BUG: Truncates context too aggressively
        context_str = contexts[0][:100]  # Only first 100 chars!
        return f"Context: {context_str}\nQuestion: {query}\nAnswer:"
```

### Symptoms

- Partial or incomplete answers
- LLM says information is missing when it was retrieved
- Answers are correct for short contexts but fail for longer ones

### Hints

- Check the augmented prompt length
- Verify all retrieved context is included in the prompt
- Consider token limits and context window sizes

### Learning objectives

- Diagnose augmentation failures
- Understand information loss in prompt formatting
- Implement proper context management

<details>
<summary>Expected fix</summary>

Implement proper context formatting that includes all relevant information without aggressive truncation. Use appropriate token limits and consider summarization if needed.

</details>

## Poor Ranking Quality

### Description

The vector store retrieves relevant documents, but they're ranked poorly with the most relevant information appearing last instead of first. This causes the LLM to miss key information.

### Broken code

```python
class BrokenRanker:
    def rank_results(self, results: List[Tuple[str, float]]):
        # BUG: Sorts in ascending order instead of descending
        return sorted(results, key=lambda x: x[1])  # Wrong direction!
```

### Symptoms

- Relevant documents retrieved but answers still wrong
- LLM uses less relevant information
- Context precision is low despite good recall

### Hints

- Check the order of retrieved documents
- Verify relevance scores are sorted correctly
- Consider which documents the LLM sees first

### Learning objectives

- Understand importance of ranking quality
- Diagnose context precision issues
- Implement proper result ranking

<details>
<summary>Expected fix</summary>

Fix the ranking to sort in descending order (highest scores first). Ensure the most relevant documents appear at the top of the results where the LLM is most likely to use them.

</details>
