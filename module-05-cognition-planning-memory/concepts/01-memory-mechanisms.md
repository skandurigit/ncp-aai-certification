# Memory Mechanisms

> Module 05: Cognition, Planning, and Memory — exam weight 10%.

### 1.1 Short-Term Memory (Conversation Buffer)

```python
from langchain.memory import ConversationBufferMemory, ConversationBufferWindowMemory

# Full conversation history
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# Last K messages only
window_memory = ConversationBufferWindowMemory(
    k=5,  # Keep last 5 exchanges
    memory_key="chat_history",
    return_messages=True
)

# Usage with agent
from langchain.agents import AgentExecutor

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=window_memory,
    verbose=True
)
```

### 1.2 Long-Term Memory (Vector Store)

```python
from langchain.memory import VectorStoreRetrieverMemory
from langchain.vectorstores import FAISS
from langchain.embeddings import NVIDIAEmbeddings

# Create vector store for memories
embeddings = NVIDIAEmbeddings(model="nvidia/nv-embed-v1")
vectorstore = FAISS.from_texts([], embeddings)

# Create memory with retrieval
long_term_memory = VectorStoreRetrieverMemory(
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
    memory_key="history"
)

# Save context
long_term_memory.save_context(
    {"input": "My name is Alice"},
    {"output": "Nice to meet you, Alice!"}
)

# Retrieve relevant memories
relevant = long_term_memory.load_memory_variables(
    {"input": "What's my name?"}
)
```

### 1.3 Summary Memory

```python
from langchain.memory import ConversationSummaryMemory
from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")

summary_memory = ConversationSummaryMemory(
    llm=llm,
    memory_key="chat_history"
)

# Automatically summarizes old conversations
summary_memory.save_context(
    {"input": "Tell me about RAG"},
    {"output": "RAG combines retrieval with generation..."}
)

# Get summarized history
print(summary_memory.load_memory_variables({}))
```

> 📝 **EXAM TIP**
> 
> Buffer for short conversations, window for medium, summary for long, vector store for personalization across sessions.

---
