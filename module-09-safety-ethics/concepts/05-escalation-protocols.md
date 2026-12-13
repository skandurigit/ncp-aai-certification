# Escalation Protocols

> Module 09: Safety, Ethics, and Compliance — exam weight 5%.

### 5.1 Human-in-the-Loop Escalation

```python
class EscalationManager:
    """Manage escalation to human reviewers"""
    
    def __init__(self):
        self.escalation_queue = []
    
    def should_escalate(self, query: str, response: str, confidence: float) -> bool:
        """Determine if escalation needed"""
        
        # Escalate if low confidence
        if confidence < 0.7:
            return True
        
        # Escalate if sensitive topics
        sensitive_keywords = ["legal", "medical", "financial"]
        if any(kw in query.lower() for kw in sensitive_keywords):
            return True
        
        # Escalate if guardrails triggered
        if "[BLOCKED]" in response:
            return True
        
        return False
    
    def escalate(self, query: str, response: str, reason: str):
        """Add to escalation queue"""
        
        self.escalation_queue.append({
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "response": response,
            "reason": reason,
            "status": "pending"
        })
        
        # Notify human reviewers
        self.notify_reviewers()
    
    def notify_reviewers(self):
        """Notify human reviewers"""
        print(f"ESCALATION: {len(self.escalation_queue)} items pending review")
```

---
