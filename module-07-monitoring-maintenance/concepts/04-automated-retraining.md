# Automated Retraining

> Module 07: Monitoring and Maintenance — exam weight 7%.

### 4.1 Continuous Evaluation

```python
class ContinuousEvaluator:
    """Continuously evaluate production agent"""
    
    def __init__(self, agent, test_set, alert_threshold: float = 0.80):
        self.agent = agent
        self.test_set = test_set
        self.alert_threshold = alert_threshold
        self.history = []
    
    def evaluate(self):
        """Run evaluation"""
        correct = 0
        for question, answer in self.test_set:
            result = self.agent.invoke({"input": question})
            if answer.lower() in result["output"].lower():
                correct += 1
        
        accuracy = correct / len(self.test_set)
        self.history.append(accuracy)
        
        if accuracy < self.alert_threshold:
            self.trigger_alert(accuracy)
        
        return accuracy
    
    def trigger_alert(self, accuracy: float):
        """Alert on degradation"""
        print(f"ALERT: Accuracy dropped to {accuracy:.2%}")
        # Trigger retraining pipeline
```

---
