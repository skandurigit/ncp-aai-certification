# Error Handling

> Module 02: Agent Development — exam weight 15%.

### 3.1 Error Handling Patterns

**Pattern 1: Retry Logic with Exponential Backoff**

```python
import time
from typing import Callable, Any, Optional
import logging

logger = logging.getLogger(__name__)

def retry_with_backoff(
    func: Callable,
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0,
    exceptions: tuple = (Exception,)
) -> Callable:
    """Decorator for retry logic with exponential backoff"""
    
    def wrapper(*args, **kwargs) -> Any:
        delay = initial_delay
        last_exception = None
        
        for attempt in range(max_retries):
            try:
                return func(*args, **kwargs)
            except exceptions as e:
                last_exception = e
                if attempt < max_retries - 1:
                    logger.warning(
                        f"Attempt {attempt + 1} failed: {str(e)}. "
                        f"Retrying in {delay}s..."
                    )
                    time.sleep(delay)
                    delay *= backoff_factor
                else:
                    logger.error(f"All {max_retries} attempts failed")
        
        raise last_exception
    
    return wrapper

# Usage example
@retry_with_backoff(max_retries=3, initial_delay=1.0, exceptions=(requests.RequestException,))
def call_external_api(endpoint: str) -> dict:
    """Call external API with automatic retry"""
    response = requests.get(endpoint, timeout=5)
    response.raise_for_status()
    return response.json()

# Use in tool
def search_tool_with_retry(query: str) -> str:
    """Search tool with built-in retry logic"""
    try:
        results = call_external_api(f"https://api.search.com?q={query}")
        return f"Found: {results['summary']}"
    except requests.RequestException as e:
        return f"Search failed after retries: {str(e)}"
```

**Pattern 2: Circuit Breaker**

```python
from datetime import datetime, timedelta
from enum import Enum
from typing import Callable

class CircuitState(Enum):
    CLOSED = "closed"  # Normal operation
    OPEN = "open"      # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if service recovered

class CircuitBreaker:
    """Circuit breaker pattern for failing services"""
    
    def __init__(
        self,
        failure_threshold: int = 5,
        timeout: int = 60,
        expected_exception: type = Exception
    ):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.expected_exception = expected_exception
        
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func: Callable, *args, **kwargs):
        """Execute function with circuit breaker protection"""
        
        if self.state == CircuitState.OPEN:
            # Check if timeout has passed
            if datetime.now() - self.last_failure_time > timedelta(seconds=self.timeout):
                self.state = CircuitState.HALF_OPEN
                logger.info("Circuit breaker entering HALF_OPEN state")
            else:
                raise Exception("Circuit breaker is OPEN - service unavailable")
        
        try:
            result = func(*args, **kwargs)
            
            # Success - reset if in HALF_OPEN
            if self.state == CircuitState.HALF_OPEN:
                self.state = CircuitState.CLOSED
                self.failure_count = 0
                logger.info("Circuit breaker CLOSED - service recovered")
            
            return result
            
        except self.expected_exception as e:
            self.failure_count += 1
            self.last_failure_time = datetime.now()
            
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
                logger.error(f"Circuit breaker OPEN after {self.failure_count} failures")
            
            raise

# Usage example
api_circuit_breaker = CircuitBreaker(
    failure_threshold=5,
    timeout=60,
    expected_exception=requests.RequestException
)

def call_unreliable_api(endpoint: str) -> dict:
    """Call API protected by circuit breaker"""
    def _call():
        response = requests.get(endpoint, timeout=5)
        response.raise_for_status()
        return response.json()
    
    try:
        return api_circuit_breaker.call(_call)
    except Exception as e:
        logger.error(f"API call failed: {str(e)}")
        # Return fallback response
        return {"status": "unavailable", "message": "Service temporarily unavailable"}

# Use in agent tool
def search_with_circuit_breaker(query: str) -> str:
    """Search tool with circuit breaker protection"""
    try:
        results = call_unreliable_api(f"https://api.search.com?q={query}")
        if results["status"] == "unavailable":
            return "Search service is temporarily unavailable. Please try again later."
        return f"Found: {results['summary']}"
    except Exception as e:
        return f"Search failed: {str(e)}"
```

**Pattern 3: Graceful Degradation**

```python
class GracefulAgent:
    """Agent with graceful degradation capabilities"""
    
    def __init__(self, primary_llm, fallback_llm, tools):
        self.primary_llm = primary_llm
        self.fallback_llm = fallback_llm
        self.tools = tools
        self.primary_failures = 0
        self.max_failures = 3
    
    def invoke(self, query: str) -> str:
        """Invoke agent with graceful degradation"""
        
        # Try primary LLM
        if self.primary_failures < self.max_failures:
            try:
                response = self._invoke_with_llm(self.primary_llm, query)
                self.primary_failures = 0  # Reset on success
                return response
            except Exception as e:
                logger.warning(f"Primary LLM failed: {str(e)}")
                self.primary_failures += 1
        
        # Fallback to secondary LLM
        try:
            logger.info("Using fallback LLM")
            return self._invoke_with_llm(self.fallback_llm, query)
        except Exception as e:
            logger.error(f"Fallback LLM also failed: {str(e)}")
            
            # Last resort: rule-based response
            return self._rule_based_response(query)
    
    def _invoke_with_llm(self, llm, query: str) -> str:
        """Invoke LLM with tools"""
        agent = create_react_agent(llm, self.tools, react_prompt)
        executor = AgentExecutor(agent=agent, tools=self.tools)
        result = executor.invoke({"input": query})
        return result["output"]
    
    def _rule_based_response(self, query: str) -> str:
        """Simple rule-based fallback"""
        query_lower = query.lower()
        
        if "help" in query_lower or "support" in query_lower:
            return "I'm experiencing technical difficulties. Please contact support at support@company.com"
        elif "status" in query_lower:
            return "System status: Degraded mode. Some features may be unavailable."
        else:
            return "I'm currently unable to process your request. Please try again later or contact support."

# Usage
from langchain_nvidia_ai_endpoints import ChatNVIDIA

primary = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")  # Larger, better model
fallback = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")  # Smaller, faster model

agent = GracefulAgent(primary, fallback, tools)
response = agent.invoke("What's the weather in Tokyo?")
```

> 📝 **EXAM TIP**
> 
> Error handling is critical for production agents. Understand the three patterns: Retry (transient failures), Circuit Breaker (cascading failures), Graceful Degradation (service unavailability). Know when to use each.


### 3.2 Timeout Management

**Implementing Timeouts:**

```python
import signal
from contextlib import contextmanager
from typing import Callable, Any

class TimeoutError(Exception):
    """Raised when operation times out"""
    pass

@contextmanager
def timeout(seconds: int):
    """Context manager for timeout"""
    def timeout_handler(signum, frame):
        raise TimeoutError(f"Operation timed out after {seconds} seconds")
    
    # Set the signal handler
    old_handler = signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(seconds)
    
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)

# Usage in agent
def agent_with_timeout(query: str, max_time: int = 30) -> str:
    """Execute agent with timeout"""
    try:
        with timeout(max_time):
            result = agent_executor.invoke({"input": query})
            return result["output"]
    except TimeoutError:
        logger.error(f"Agent execution timed out after {max_time}s")
        return "I'm taking too long to process this request. Let me try a simpler approach."
    except Exception as e:
        logger.error(f"Agent execution failed: {str(e)}")
        return "I encountered an error processing your request."

# Alternative: Using concurrent.futures
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError

def agent_with_thread_timeout(query: str, max_time: int = 30) -> str:
    """Execute agent with thread-based timeout"""
    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(agent_executor.invoke, {"input": query})
        try:
            result = future.result(timeout=max_time)
            return result["output"]
        except FuturesTimeoutError:
            logger.error(f"Agent timed out after {max_time}s")
            return "Request timed out. Please try a simpler query."
        except Exception as e:
            logger.error(f"Agent failed: {str(e)}")
            return "An error occurred processing your request."
```

### 3.3 Error Recovery Strategies

**Strategy 1: Fallback Responses**

```python
class ErrorRecoveryAgent:
    """Agent with multiple error recovery strategies"""
    
    def __init__(self, agent_executor):
        self.agent_executor = agent_executor
        self.error_count = 0
    
    def invoke_with_recovery(self, query: str) -> str:
        """Invoke agent with error recovery"""
        
        # Strategy 1: Try normal execution
        try:
            result = self.agent_executor.invoke({"input": query})
            self.error_count = 0
            return result["output"]
        except Exception as e:
            logger.warning(f"Normal execution failed: {str(e)}")
            self.error_count += 1
        
        # Strategy 2: Simplify query and retry
        try:
            simplified_query = self._simplify_query(query)
            logger.info(f"Retrying with simplified query: {simplified_query}")
            result = self.agent_executor.invoke({"input": simplified_query})
            return result["output"]
        except Exception as e:
            logger.warning(f"Simplified execution failed: {str(e)}")
        
        # Strategy 3: Use cached response if available
        cached = self._get_cached_response(query)
        if cached:
            logger.info("Using cached response")
            return f"{cached} (Note: This is a cached response)"
        
        # Strategy 4: Return helpful error message
        return self._generate_error_response(query)
    
    def _simplify_query(self, query: str) -> str:
        """Simplify complex query"""
        # Remove complex clauses, focus on main question
        if "?" in query:
            return query.split("?")[0] + "?"
        return query[:100]  # Truncate long queries
    
    def _get_cached_response(self, query: str) -> Optional[str]:
        """Check cache for similar queries"""
        # Implementation would check vector store for similar queries
        return None
    
    def _generate_error_response(self, query: str) -> str:
        """Generate helpful error message"""
        return f"""I'm having trouble processing your request right now. Here's what you can try:

1. Rephrase your question more simply
2. Break your question into smaller parts
3. Try again in a moment
4. Contact support if the issue persists

Your query: {query[:100]}..."""
```

---
