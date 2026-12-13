# Prompt Engineering

> Module 02: Agent Development — exam weight 15%.

### 1.1 Fundamentals of Prompt Engineering

**Prompt engineering** is the art and science of crafting inputs that elicit desired behaviors from language models.

**Key Principles:**

1. **Clarity** - Be explicit about what you want
2. **Context** - Provide relevant background information
3. **Structure** - Use consistent formatting
4. **Examples** - Show desired output format (few-shot learning)
5. **Constraints** - Specify limitations and requirements

### 1.2 Prompt Templates for Agents

**Basic Agent Prompt Structure:**

```python
AGENT_PROMPT_TEMPLATE = """
You are {agent_role}, an AI assistant designed to {agent_purpose}.

Your capabilities include:
{capabilities_list}

Guidelines:
- {guideline_1}
- {guideline_2}
- {guideline_3}

Current Context:
{context}

User Request: {user_input}

Think step-by-step and use available tools when needed.
"""
```

**Example: Customer Support Agent**

```python
from langchain.prompts import PromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Define prompt template
support_prompt = PromptTemplate(
    input_variables=["user_name", "issue", "history"],
    template="""
You are a helpful customer support agent for TechCorp.

Customer: {user_name}
Previous Interactions: {history}

Current Issue: {issue}

Instructions:
1. Acknowledge the customer's concern empathetically
2. Ask clarifying questions if needed
3. Provide step-by-step solutions
4. Escalate to human if issue is complex or customer is frustrated
5. Always maintain a professional and friendly tone

Response:
"""
)

# Use with NVIDIA NIM
llm = ChatNVIDIA(
    model="meta/llama-3.1-70b-instruct",
    nvidia_api_key="your-api-key",
    temperature=0.7
)

# Generate response
response = llm.invoke(
    support_prompt.format(
        user_name="Alice",
        issue="My order hasn't arrived",
        history="Previous order was delivered successfully"
    )
)
```


### 1.3 Dynamic Prompt Chains

**Dynamic prompt chains** adapt based on intermediate results, enabling complex multi-step reasoning.

**Pattern 1: Sequential Chain**

```python
from langchain.chains import LLMChain, SequentialChain
from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")

# Chain 1: Extract key information
extract_chain = LLMChain(
    llm=llm,
    prompt=PromptTemplate(
        input_variables=["user_query"],
        template="Extract the key entities and intent from: {user_query}\nEntities:"
    ),
    output_key="entities"
)

# Chain 2: Generate search queries
search_chain = LLMChain(
    llm=llm,
    prompt=PromptTemplate(
        input_variables=["entities"],
        template="Based on these entities: {entities}\nGenerate 3 search queries:"
    ),
    output_key="search_queries"
)

# Chain 3: Synthesize response
synthesis_chain = LLMChain(
    llm=llm,
    prompt=PromptTemplate(
        input_variables=["search_queries", "user_query"],
        template="Original query: {user_query}\nSearch queries: {search_queries}\nProvide a comprehensive answer:"
    ),
    output_key="final_answer"
)

# Combine into sequential chain
overall_chain = SequentialChain(
    chains=[extract_chain, search_chain, synthesis_chain],
    input_variables=["user_query"],
    output_variables=["final_answer"],
    verbose=True
)

# Execute
result = overall_chain({"user_query": "What are the latest developments in quantum computing?"})
```

**Pattern 2: Conditional Chain**

```python
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

class ConditionalPromptChain:
    def __init__(self, llm):
        self.llm = llm
        
        # Define different prompt strategies
        self.simple_prompt = PromptTemplate(
            input_variables=["query"],
            template="Answer briefly: {query}"
        )
        
        self.detailed_prompt = PromptTemplate(
            input_variables=["query"],
            template="Provide a comprehensive answer with examples: {query}"
        )
        
        self.technical_prompt = PromptTemplate(
            input_variables=["query"],
            template="Provide a technical explanation with code examples: {query}"
        )
    
    def execute(self, query, complexity="simple"):
        """Execute chain based on complexity level"""
        if complexity == "simple":
            prompt = self.simple_prompt
        elif complexity == "detailed":
            prompt = self.detailed_prompt
        else:
            prompt = self.technical_prompt
        
        chain = LLMChain(llm=self.llm, prompt=prompt)
        return chain.run(query=query)

# Usage
chain = ConditionalPromptChain(llm)

# Adapt based on user preference or query complexity
simple_answer = chain.execute("What is RAG?", complexity="simple")
detailed_answer = chain.execute("What is RAG?", complexity="detailed")
technical_answer = chain.execute("What is RAG?", complexity="technical")
```

### 1.4 Few-Shot Prompting for Agents

**Few-shot learning** provides examples to guide agent behavior.

```python
FEW_SHOT_PROMPT = """
You are a code review agent. Analyze code and provide constructive feedback.

Example 1:
Code: def add(a, b): return a + b
Review: Good: Simple and clear. Improvement: Add type hints and docstring.

Example 2:
Code: def process(data): result = []; [result.append(x*2) for x in data]; return result
Review: Issue: Using list comprehension for side effects. Better: return [x*2 for x in data]

Example 3:
Code: try: file = open('data.txt'); content = file.read(); file.close()
Review: Issue: File not closed if error occurs. Better: Use 'with open()' context manager.

Now review this code:
{code_to_review}

Review:
"""

# Use with agent
from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")

code = """
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total / len(numbers)
"""

review = llm.invoke(FEW_SHOT_PROMPT.format(code_to_review=code))
print(review.content)
```

### 1.5 Chain-of-Thought Prompting

**Chain-of-thought (CoT)** prompting encourages step-by-step reasoning.

```python
COT_PROMPT = """
You are a problem-solving agent. Think through problems step-by-step.

Problem: {problem}

Let's solve this step by step:

Step 1: Understand the problem
[Analyze what is being asked]

Step 2: Identify relevant information
[List key facts and constraints]

Step 3: Develop a solution approach
[Outline the strategy]

Step 4: Execute the solution
[Show the work]

Step 5: Verify the answer
[Check if solution makes sense]

Final Answer:
"""

# Example usage
from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct", temperature=0.3)

problem = """
A company has 3 data centers. Center A processes 1000 requests/sec, 
Center B processes 1500 requests/sec, and Center C processes 2000 requests/sec.
If we need to handle 6000 requests/sec total and want to distribute load 
proportionally to capacity, how many requests should each center handle?
"""

response = llm.invoke(COT_PROMPT.format(problem=problem))
print(response.content)
```

> 📝 **EXAM TIP**
> 
> Chain-of-thought prompting is essential for complex reasoning tasks. Understand when to use CoT vs. direct prompting. CoT adds latency but improves accuracy for multi-step problems.


---
