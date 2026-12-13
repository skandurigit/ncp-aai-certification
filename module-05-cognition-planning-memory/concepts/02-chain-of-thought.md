# Chain-of-Thought

> Module 05: Cognition, Planning, and Memory — exam weight 10%.

### 2.1 Basic Chain-of-Thought

```python
COT_PROMPT = """
Solve this problem step by step:

Problem: {problem}

Step 1: Understand what is being asked
Step 2: Identify the key information
Step 3: Plan the solution approach
Step 4: Execute the solution
Step 5: Verify the answer

Solution:
"""

from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct", temperature=0.3)

response = llm.invoke(COT_PROMPT.format(
    problem="If a store has 15 apples and sells 40% of them, how many remain?"
))
```

### 2.2 Self-Consistency

```python
def self_consistency_cot(problem: str, num_samples: int = 5):
    """Generate multiple reasoning paths and vote"""
    
    responses = []
    for _ in range(num_samples):
        response = llm.invoke(COT_PROMPT.format(problem=problem))
        responses.append(response.content)
    
    # Extract final answers
    answers = [extract_answer(r) for r in responses]
    
    # Vote for most common answer
    from collections import Counter
    most_common = Counter(answers).most_common(1)[0][0]
    
    return most_common, responses
```

> 📝 **EXAM TIP**
> 
> CoT improves accuracy on complex reasoning. Self-consistency (multiple samples + voting) further improves reliability.

---
