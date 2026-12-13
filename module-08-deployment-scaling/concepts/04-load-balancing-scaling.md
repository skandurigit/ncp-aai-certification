# Load Balancing and Scaling

> Module 08: Deployment and Scaling — exam weight 5%.

### 4.1 Load Balancing Strategies

| Strategy | Description | Use Case |
|----------|-------------|----------|
| **Round Robin** | Distribute evenly | Uniform workload |
| **Least Connections** | Route to least busy | Variable request times |
| **IP Hash** | Same client → same server | Session affinity |
| **Weighted** | Distribute by capacity | Heterogeneous servers |

### 4.2 Scaling Strategies

```python
class AdaptiveScaler:
    """Adaptive scaling based on metrics"""
    
    def __init__(self, min_replicas: int = 2, max_replicas: int = 10):
        self.min_replicas = min_replicas
        self.max_replicas = max_replicas
    
    def calculate_desired_replicas(
        self,
        current_replicas: int,
        current_load: float,
        target_load: float = 0.7
    ) -> int:
        """Calculate desired replicas"""
        
        # Scale up if load > target
        if current_load > target_load:
            desired = int(current_replicas * (current_load / target_load))
        # Scale down if load < target * 0.5
        elif current_load < target_load * 0.5:
            desired = int(current_replicas * (current_load / target_load))
        else:
            desired = current_replicas
        
        # Clamp to min/max
        return max(self.min_replicas, min(desired, self.max_replicas))
```

---
