# NeMo Agent Toolkit

> Module 06: NVIDIA Platform — exam weight 7%.

### 5.1 Overview

**NeMo Agent Toolkit** provides tools for building, evaluating, and optimizing agentic AI systems.

**Components:**
- Agent templates
- Evaluation frameworks
- Optimization tools
- Deployment utilities

### 5.2 Using NeMo Agent Toolkit

```python
from nemo_agent_toolkit import AgentBuilder, AgentEvaluator

# Build agent with template
builder = AgentBuilder(
    model="meta/llama-3.1-70b-instruct",
    tools=["search", "calculator", "database"],
    memory_type="vector_store"
)

agent = builder.build()

# Evaluate agent
evaluator = AgentEvaluator(
    agent=agent,
    metrics=["accuracy", "latency", "cost"]
)

results = evaluator.evaluate(test_dataset)

# Optimize
from nemo_agent_toolkit import AgentOptimizer

optimizer = AgentOptimizer(agent)
optimized_agent = optimizer.optimize(
    target_latency_ms=1000,
    min_accuracy=0.85
)
```

> 📝 **EXAM TIP**
> 
> NeMo Agent Toolkit streamlines agent development with templates, evaluation, and optimization. Know the key components and use cases.

---

---

### 6.1 Vision-Language Models

```python
from langchain_nvidia_ai_endpoints import ChatNVIDIA
import base64

# Initialize vision model
vlm = ChatNVIDIA(model="microsoft/phi-3-vision-128k-instruct")

# Load image
with open("image.jpg", "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

# Create multimodal message
messages = [{
    "role": "user",
    "content": [
        {"type": "text", "text": "What's in this image?"},
        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}
    ]
}]

response = vlm.invoke(messages)
print(response.content)
```

### 6.2 Audio Processing

```python
from nvidia_audio_toolkit import AudioProcessor

# Initialize audio processor
processor = AudioProcessor(
    model="nvidia/parakeet-tdt-1.1b",
    device="cuda"
)

# Transcribe audio
transcription = processor.transcribe("audio.wav")

# Use in agent
agent_input = f"User said: {transcription}"
response = agent.invoke(agent_input)
```

---
