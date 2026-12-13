# NVIDIA NIM

> Module 06: NVIDIA Platform — exam weight 7%.

### 1.1 Overview

**NVIDIA NIM** provides optimized, production-ready microservices for LLM inference.

**Key Benefits:**
- Pre-optimized for NVIDIA GPUs
- Containerized deployment
- High throughput and low latency
- Support for multiple models
- Enterprise-grade reliability

### 1.2 Deploying NIM

```bash
# Pull NIM container
docker pull nvcr.io/nim/meta/llama-3.1-70b-instruct:latest

# Run NIM microservice
docker run -d \
  --gpus all \
  --name llama-nim \
  -p 8000:8000 \
  -e NGC_API_KEY=$NGC_API_KEY \
  nvcr.io/nim/meta/llama-3.1-70b-instruct:latest

# Check status
curl http://localhost:8000/v1/health
```

### 1.3 Using NIM with LangChain

```python
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Connect to local NIM instance
llm = ChatNVIDIA(
    base_url="http://localhost:8000/v1",
    model="meta/llama-3.1-70b-instruct"
)

# Use like any LangChain LLM
response = llm.invoke("What is NVIDIA NIM?")
print(response.content)

# Streaming
for chunk in llm.stream("Explain RAG"):
    print(chunk.content, end="", flush=True)
```

### 1.4 NIM Configuration Best Practices

```yaml
# nim-config.yaml
model:
  name: "meta/llama-3.1-70b-instruct"
  max_batch_size: 128
  max_sequence_length: 4096

inference:
  tensor_parallel_size: 4  # Multi-GPU
  pipeline_parallel_size: 1
  max_num_seqs: 256

optimization:
  enable_chunked_prefill: true
  enable_prefix_caching: true
  gpu_memory_utilization: 0.9
```

> 📝 **EXAM TIP**
> 
> NIM provides production-ready inference with minimal setup. Understand deployment options (Docker, Kubernetes) and configuration parameters (batch size, parallelism).

---
