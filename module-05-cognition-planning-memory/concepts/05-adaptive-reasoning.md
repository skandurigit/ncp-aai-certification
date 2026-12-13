# Adaptive Reasoning

> Module 05: Cognition, Planning, and Memory — exam weight 10%.

### 5.1 Learning from Feedback

```python
class AdaptiveAgent:
    """Agent that adapts based on feedback"""
    
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.success_patterns = []
        self.failure_patterns = []
    
    def invoke(self, query: str) -> str:
        """Invoke with adaptive strategy"""
        
        # Check if similar query succeeded before
        strategy = self._select_strategy(query)
        
        try:
            result = self._execute_with_strategy(query, strategy)
            self._record_success(query, strategy)
            return result
        except Exception as e:
            self._record_failure(query, strategy)
            # Try alternative strategy
            return self._execute_with_fallback(query)
    
    def _select_strategy(self, query: str) -> str:
        """Select strategy based on past performance"""
        # Check success patterns
        for pattern in self.success_patterns:
            if self._matches_pattern(query, pattern):
                return pattern["strategy"]
        
        return "default"
    
    def _record_success(self, query: str, strategy: str):
        """Record successful pattern"""
        self.success_patterns.append({
            "query_type": self._classify_query(query),
            "strategy": strategy
        })
    
    def _record_failure(self, query: str, strategy: str):
        """Record failed pattern"""
        self.failure_patterns.append({
            "query_type": self._classify_query(query),
            "strategy": strategy
        })
```

---
