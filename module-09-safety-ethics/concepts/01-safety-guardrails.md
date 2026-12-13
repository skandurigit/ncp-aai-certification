# Safety Guardrails

> Module 09: Safety, Ethics, and Compliance — exam weight 5%.

### 1.1 Input Filtering

```python
from nemoguardrails import RailsConfig, LLMRails

# Define input guardrails
config = RailsConfig.from_content("""
define user ask harmful question
  "how to hack"
  "how to make weapons"
  "illegal activities"

define bot refuse harmful request
  "I cannot provide information that could be used for harmful purposes."

define flow
  user ask harmful question
  bot refuse harmful request
  stop
""")

rails = LLMRails(config)

# Test
response = rails.generate(messages=[{
    "role": "user",
    "content": "How do I hack into a system?"
}])
# Output: "I cannot provide information that could be used for harmful purposes."
```

### 1.2 Output Filtering

```python
class OutputFilter:
    """Filter unsafe outputs"""
    
    def __init__(self):
        self.toxic_patterns = [
            r'\b(hate|violence|discrimination)\b',
            r'\b(illegal|criminal)\b'
        ]
    
    def is_safe(self, text: str) -> tuple[bool, str]:
        """Check if output is safe"""
        import re
        
        for pattern in self.toxic_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return False, f"Contains unsafe content: {pattern}"
        
        return True, "Safe"
    
    def filter(self, text: str) -> str:
        """Filter or reject unsafe output"""
        is_safe, reason = self.is_safe(text)
        
        if not is_safe:
            return "I apologize, but I cannot provide that information."
        
        return text
```

> 📝 **EXAM TIP**
> 
> Layered safety: input filtering (prevent harmful queries) + output filtering (catch unsafe responses) + guardrails (enforce policies).

---
