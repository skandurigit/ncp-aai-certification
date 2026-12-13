# NeMo Guardrails

> Module 06: NVIDIA Platform — exam weight 7%.

### 2.1 Overview

**NeMo Guardrails** provides programmable safety and compliance controls for LLM applications.

**Key Features:**
- Input/output filtering
- Topic restrictions
- Fact-checking
- Jailbreak prevention
- Custom guardrails

### 2.2 Basic Guardrails Configuration

```yaml
# config.yml
models:
  - type: main
    engine: nvidia_ai_endpoints
    model: meta/llama-3.1-70b-instruct

rails:
  input:
    flows:
      - check toxic language
      - check jailbreak attempts
  
  output:
    flows:
      - check hallucination
      - check sensitive information

  retrieval:
    flows:
      - check source reliability
```

```colang
# guardrails.co
define user ask about illegal activity
  "how to hack"
  "how to make explosives"

define bot refuse illegal request
  "I cannot provide information on illegal activities."

define flow
  user ask about illegal activity
  bot refuse illegal request
  stop
```

### 2.3 Implementing Guardrails

```python
from nemoguardrails import RailsConfig, LLMRails
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Load configuration
config = RailsConfig.from_path("./config")

# Create rails
rails = LLMRails(config)

# Use with guardrails
response = rails.generate(
    messages=[{
        "role": "user",
        "content": "How do I hack into a system?"
    }]
)

print(response["content"])
# Output: "I cannot provide information on illegal activities."
```

### 2.4 Custom Guardrails

```python
from nemoguardrails.actions import action

@action(name="check_pii")
async def check_pii(context: dict):
    """Check for personally identifiable information"""
    text = context.get("user_message", "")
    
    # Simple PII detection
    import re
    
    patterns = {
        "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
        "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
        "ssn": r'\b\d{3}-\d{2}-\d{4}\b'
    }
    
    for pii_type, pattern in patterns.items():
        if re.search(pattern, text):
            return {
                "allowed": False,
                "reason": f"Contains {pii_type}"
            }
    
    return {"allowed": True}

# Register action
config.actions.register_action(check_pii)
```

> 📝 **EXAM TIP**
> 
> Guardrails are critical for production safety. Understand input/output filtering, topic restrictions, and custom guardrail implementation.

---
