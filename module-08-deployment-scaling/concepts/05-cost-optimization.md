# Cost Optimization

> Module 08: Deployment and Scaling — exam weight 5%.

### 5.1 Cost Analysis

```python
class CostOptimizer:
    """Analyze and optimize deployment costs"""
    
    def __init__(self, gpu_cost_per_hour: float = 3.0):
        self.gpu_cost_per_hour = gpu_cost_per_hour
    
    def calculate_cost(
        self,
        num_gpus: int,
        hours: float,
        requests_per_hour: int,
        tokens_per_request: int
    ) -> dict:
        """Calculate deployment costs"""
        
        # Infrastructure cost
        infra_cost = num_gpus * self.gpu_cost_per_hour * hours
        
        # Per-request cost
        total_requests = requests_per_hour * hours
        cost_per_request = infra_cost / total_requests if total_requests > 0 else 0
        
        # Per-token cost
        total_tokens = total_requests * tokens_per_request
        cost_per_1k_tokens = (infra_cost / total_tokens * 1000) if total_tokens > 0 else 0
        
        return {
            "total_cost": infra_cost,
            "cost_per_request": cost_per_request,
            "cost_per_1k_tokens": cost_per_1k_tokens,
            "requests_per_dollar": 1 / cost_per_request if cost_per_request > 0 else 0
        }
    
    def optimize(self, target_cost_per_request: float, current_config: dict) -> dict:
        """Suggest optimizations"""
        
        suggestions = []
        
        # Use smaller model
        if current_config["model_size"] == "70b":
            suggestions.append({
                "action": "Use 8B model",
                "savings": "~75%",
                "trade_off": "Slight accuracy reduction"
            })
        
        # Batch requests
        if current_config["batch_size"] < 32:
            suggestions.append({
                "action": "Increase batch size to 32",
                "savings": "~30%",
                "trade_off": "Slightly higher latency"
            })
        
        # Use quantization
        if current_config["precision"] == "fp16":
            suggestions.append({
                "action": "Use INT8 quantization",
                "savings": "~50%",
                "trade_off": "Minimal accuracy impact"
            })
        
        return suggestions
```

> 📝 **EXAM TIP**
> 
> Cost optimization involves model selection, batching, quantization, and right-sizing infrastructure. Balance cost with performance requirements.

---
