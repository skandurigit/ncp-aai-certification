# Audit Trails

> Module 09: Safety, Ethics, and Compliance — exam weight 5%.

### 4.1 Comprehensive Logging

```python
class AuditLogger:
    """Comprehensive audit logging"""
    
    def __init__(self, log_file: str):
        self.log_file = log_file
    
    def log_interaction(
        self,
        user_id: str,
        query: str,
        response: str,
        metadata: dict
    ):
        """Log user interaction"""
        
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "user_id": user_id,
            "query": query,
            "response": response,
            "metadata": metadata,
            "guardrails_triggered": metadata.get("guardrails", []),
            "pii_detected": metadata.get("pii", False)
        }
        
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    def get_user_history(self, user_id: str) -> list:
        """Retrieve user's interaction history"""
        
        history = []
        
        with open(self.log_file, 'r') as f:
            for line in f:
                entry = json.loads(line)
                if entry["user_id"] == user_id:
                    history.append(entry)
        
        return history
```

> 📝 **EXAM TIP**
> 
> Audit trails enable compliance verification, incident investigation, and accountability. Log all interactions with timestamps and user IDs.

---
