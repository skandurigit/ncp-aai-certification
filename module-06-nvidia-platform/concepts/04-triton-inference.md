# Triton Inference

> Module 06: NVIDIA Platform — exam weight 7%.

### 4.1 Overview

**Triton Inference Server** provides production-grade model serving with advanced features.

**Key Features:**
- Multi-model serving
- Dynamic batching
- Model ensembles
- HTTP/gRPC APIs
- Metrics and monitoring

### 4.2 Deploying with Triton

```bash
# Model repository structure
model_repository/
├── llama-70b/
│   ├── config.pbtxt
│   └── 1/
│       └── model.plan  # TensorRT engine

# config.pbtxt
name: "llama-70b"
platform: "tensorrt_llm"
max_batch_size: 128

input [
  {
    name: "input_ids"
    data_type: TYPE_INT32
    dims: [-1]
  }
]

output [
  {
    name: "output_ids"
    data_type: TYPE_INT32
    dims: [-1]
  }
]

dynamic_batching {
  max_queue_delay_microseconds: 100
}

# Run Triton
docker run --gpus all --rm \
  -p 8000:8000 -p 8001:8001 -p 8002:8002 \
  -v $(pwd)/model_repository:/models \
  nvcr.io/nvidia/tritonserver:24.01-trtllm-python-py3 \
  tritonserver --model-repository=/models
```

### 4.3 Client Usage

```python
import tritonclient.http as httpclient
from tritonclient.utils import np_to_triton_dtype
import numpy as np

# Create client
client = httpclient.InferenceServerClient(url="localhost:8000")

# Prepare input
input_ids = np.array([[1, 2, 3, 4, 5]], dtype=np.int32)

inputs = [
    httpclient.InferInput("input_ids", input_ids.shape, 
                          np_to_triton_dtype(input_ids.dtype))
]
inputs[0].set_data_from_numpy(input_ids)

# Inference
response = client.infer(model_name="llama-70b", inputs=inputs)

# Get output
output_ids = response.as_numpy("output_ids")
```

> 📝 **EXAM TIP**
> 
> Triton enables production deployment with dynamic batching, multi-model serving, and monitoring. Understand configuration options and performance tuning.

---
