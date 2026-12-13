# Privacy and Data Protection

> Module 09: Safety, Ethics, and Compliance — exam weight 5%.

### 3.1 PII Detection

```python
import re

class PIIDetector:
    """Detect personally identifiable information"""
    
    def __init__(self):
        self.patterns = {
            "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            "ssn": r'\b\d{3}-\d{2}-\d{4}\b',
            "credit_card": r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'
        }
    
    def detect(self, text: str) -> dict:
        """Detect PII in text"""
        
        found_pii = {}
        
        for pii_type, pattern in self.patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                found_pii[pii_type] = matches
        
        return found_pii
    
    def redact(self, text: str) -> str:
        """Redact PII from text"""
        
        for pii_type, pattern in self.patterns.items():
            text = re.sub(pattern, f"[REDACTED_{pii_type.upper()}]", text)
        
        return text

# Usage
detector = PIIDetector()

user_input = "My email is john@example.com and phone is 555-123-4567"
pii = detector.detect(user_input)

if pii:
    print("PII detected:", pii)
    redacted = detector.redact(user_input)
    print("Redacted:", redacted)
```

### 3.2 Data Retention Policies

```python
from datetime import datetime, timedelta

class DataRetentionManager:
    """Manage data retention and deletion"""
    
    def __init__(self, retention_days: int = 90):
        self.retention_days = retention_days
    
    def should_delete(self, timestamp: datetime) -> bool:
        """Check if data should be deleted"""
        age = datetime.now() - timestamp
        return age > timedelta(days=self.retention_days)
    
    def cleanup_old_data(self, data_store):
        """Delete data past retention period"""
        deleted_count = 0
        
        for record in data_store.get_all():
            if self.should_delete(record.timestamp):
                data_store.delete(record.id)
                deleted_count += 1
        
        return deleted_count
```

> 📝 **EXAM TIP**
> 
> Privacy requires PII detection, redaction, data minimization, and retention policies. GDPR/CCPA compliance is critical.

---
