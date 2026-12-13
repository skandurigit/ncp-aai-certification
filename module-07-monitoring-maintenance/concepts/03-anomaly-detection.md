# Anomaly Detection

> Module 07: Monitoring and Maintenance — exam weight 7%.

### 3.1 Statistical Anomaly Detection

```python
import numpy as np
from collections import deque

class AnomalyDetector:
    """Detect anomalies in metrics"""
    
    def __init__(self, window_size: int = 100, threshold: float = 3.0):
        self.window = deque(maxlen=window_size)
        self.threshold = threshold
    
    def is_anomaly(self, value: float) -> bool:
        """Check if value is anomalous"""
        if len(self.window) < 10:
            self.window.append(value)
            return False
        
        mean = np.mean(self.window)
        std = np.std(self.window)
        
        z_score = abs((value - mean) / std) if std > 0 else 0
        
        self.window.append(value)
        
        return z_score > self.threshold

# Usage
latency_detector = AnomalyDetector(threshold=3.0)

for latency in latencies:
    if latency_detector.is_anomaly(latency):
        alert(f"Anomalous latency: {latency}ms")
```

---
