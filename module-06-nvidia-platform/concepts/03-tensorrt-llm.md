# TensorRT-LLM

> Module 06: NVIDIA Platform — exam weight 7%.

### 3.1 Overview

**TensorRT-LLM** optimizes LLM inference for NVIDIA GPUs, reducing latency and increasing throughput.

**Optimizations:**
- Kernel fusion
- Quantization (INT8, FP8)
- In-flight batching
- Paged attention (PagedKV)

### 3.2 Building TensorRT-LLM Engine

```bash
# Convert model to TensorRT-LLM
python convert_checkpoint.py \
  --model_dir ./llama-3.1-70b \
  --output_dir ./trt_engines/llama-70b \
  --dtype float16 \
  --tp_size 4  # Tensor parallelism

# Build engine
trtllm-build \
  --checkpoint_dir ./trt_engines/llama-70b \
  --output_dir ./engines/llama-70b \
  --gemm_plugin float16 \
  --max_batch_size 128 \
  --max_input_len 2048 \
  --max_output_len 1024
```

### 3.3 Performance Comparison

| Configuration | Latency (ms) | Throughput (tok/s) | Memory (GB) |
|---------------|--------------|---------------------|-------------|
| **PyTorch FP16** | 45 | 2,200 | 140 |
| **TensorRT-LLM FP16** | 18 | 5,500 | 140 |
| **TensorRT-LLM INT8** | 12 | 8,300 | 70 |
| **TensorRT-LLM FP8** | 10 | 10,000 | 70 |

> 📝 **EXAM TIP**
> 
> TensorRT-LLM provides 2-4x speedup over PyTorch. Quantization (INT8/FP8) further improves performance with minimal accuracy loss.

---
