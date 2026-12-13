# Logging and Tracing

> Module 07: Monitoring and Maintenance — exam weight 7%.

### 2.1 Structured Logging

```python
import logging
import json
from datetime import datetime

class StructuredLogger:
    """Structured logging for agents"""
    
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(handler)
    
    def log_request(self, query: str, user_id: str):
        """Log incoming request"""
        self.logger.info(json.dumps({
            "timestamp": datetime.now().isoformat(),
            "event": "request",
            "query": query,
            "user_id": user_id
        }))
    
    def log_response(self, query: str, response: str, latency_ms: float):
        """Log response"""
        self.logger.info(json.dumps({
            "timestamp": datetime.now().isoformat(),
            "event": "response",
            "query": query,
            "response": response,
            "latency_ms": latency_ms
        }))
    
    def log_error(self, query: str, error: str, stack_trace: str):
        """Log error"""
        self.logger.error(json.dumps({
            "timestamp": datetime.now().isoformat(),
            "event": "error",
            "query": query,
            "error": error,
            "stack_trace": stack_trace
        }))
```

### 2.2 Distributed Tracing with LangSmith

```python
from langsmith import Client
from langchain.callbacks import LangChainTracer

# Initialize LangSmith
client = Client()
tracer = LangChainTracer(project_name="agent-production")

# Use with agent
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    callbacks=[tracer]
)

# All executions are traced
result = agent_executor.invoke({"input": "What is RAG?"})

# View traces in LangSmith UI
```

> 📝 **EXAM TIP**
> 
> Structured logging enables analysis. Distributed tracing (LangSmith) shows execution flow across components.

---
