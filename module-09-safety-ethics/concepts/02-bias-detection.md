# Bias Detection

> Module 09: Safety, Ethics, and Compliance — exam weight 5%.

### 2.1 Bias Detection

```python
class BiasDetector:
    """Detect bias in agent outputs"""
    
    def __init__(self):
        self.protected_attributes = [
            "gender", "race", "age", "religion", "nationality"
        ]
    
    def detect_bias(self, text: str, context: dict) -> dict:
        """Detect potential bias"""
        
        bias_indicators = []
        
        # Check for stereotypes
        stereotypes = {
            "gender": ["women are", "men are"],
            "age": ["old people", "young people"],
            "race": ["people of X race"]
        }
        
        for attribute, patterns in stereotypes.items():
            for pattern in patterns:
                if pattern.lower() in text.lower():
                    bias_indicators.append({
                        "type": attribute,
                        "pattern": pattern,
                        "severity": "medium"
                    })
        
        return {
            "has_bias": len(bias_indicators) > 0,
            "indicators": bias_indicators
        }
```

### 2.2 Bias Mitigation

```python
BIAS_MITIGATION_PROMPT = """
You are a helpful assistant that provides fair and unbiased information.

Guidelines:
- Avoid stereotypes and generalizations
- Treat all groups equally
- Use inclusive language
- Acknowledge diversity within groups
- Base responses on facts, not assumptions

User query: {query}

Response:
"""

def mitigate_bias(query: str, llm) -> str:
    """Generate response with bias mitigation"""
    
    prompt = BIAS_MITIGATION_PROMPT.format(query=query)
    response = llm.invoke(prompt)
    
    # Check for bias
    detector = BiasDetector()
    bias_check = detector.detect_bias(response.content, {})
    
    if bias_check["has_bias"]:
        # Regenerate with stronger guidance
        prompt += "\n\nIMPORTANT: Avoid stereotypes and generalizations."
        response = llm.invoke(prompt)
    
    return response.content
```

> 📝 **EXAM TIP**
> 
> Bias mitigation requires detection + correction. Use diverse training data, bias-aware prompts, and post-generation filtering.

---
