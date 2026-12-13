# Monitoring Dashboards

> Module 07: Monitoring and Maintenance — exam weight 7%.

### 1.1 Key Metrics

| Category | Metrics | Target |
|----------|---------|--------|
| **Performance** | Latency (P50, P95, P99), Throughput | P95 < 2s |
| **Quality** | Accuracy, Faithfulness, User satisfaction | > 85% |
| **Reliability** | Uptime, Error rate, Success rate | 99.9% uptime |
| **Cost** | Tokens/query, Cost/query, GPU utilization | < $0.01/query |

### 1.2 Implementing Monitoring

```python
from prometheus_client import Counter, Histogram, Gauge, start_http_server
import time

# Define metrics
request_count = Counter('agent_requests_total', 'Total requests')
request_duration = Histogram('agent_request_duration_seconds', 'Request duration')
error_count = Counter('agent_errors_total', 'Total errors', ['error_type'])
active_users = Gauge('agent_active_users', 'Active users')

class MonitoredAgent:
    """Agent with monitoring"""
    
    def __init__(self, agent):
        self.agent = agent
    
    def invoke(self, query: str):
        """Invoke with monitoring"""
        request_count.inc()
        
        start_time = time.time()
        try:
            result = self.agent.invoke({"input": query})
            duration = time.time() - start_time
            request_duration.observe(duration)
            return result
        except Exception as e:
            error_count.labels(error_type=type(e).__name__).inc()
            raise

# Start metrics server
start_http_server(8000)
```

### 1.3 Grafana Dashboard

```yaml
# grafana-dashboard.json
{
  "dashboard": {
    "title": "Agent Monitoring",
    "panels": [
      {
        "title": "Request Rate",
        "targets": [{"expr": "rate(agent_requests_total[5m])"}]
      },
      {
        "title": "P95 Latency",
        "targets": [{"expr": "histogram_quantile(0.95, agent_request_duration_seconds)"}]
      },
      {
        "title": "Error Rate",
        "targets": [{"expr": "rate(agent_errors_total[5m])"}]
      }
    ]
  }
}
```

> 📝 **EXAM TIP**
> 
> Monitor performance (latency), quality (accuracy), reliability (uptime), and cost. Use P95/P99 for latency, not just average.

---
