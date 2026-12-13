# Monitoring - SOLUTION

class Metric:
    '''Represents a single metric measurement'''
    def __init__(self, name, value, timestamp=None, tags=None):
        self.name = name
        self.value = value
        self.timestamp = timestamp or "now"
        self.tags = tags or {}
    
    def to_dict(self):
        return {"metric": self.name, "value": self.value, "tags": self.tags}


class MonitoringSystem:
    '''Collects and aggregates metrics from agentic AI systems'''
    def __init__(self):
        self.metrics = []
    
    def record_metric(self, metric):
        self.metrics.append(metric)
    
    def get_metrics_by_name(self, name):
        return [m for m in self.metrics if m.name == name]
    
    def get_latest(self, name):
        metrics = self.get_metrics_by_name(name)
        return metrics[-1] if metrics else None


class AlertRule:
    '''Defines an alert threshold condition'''
    def __init__(self, metric_name, threshold, comparison="gt", alert_message=""):
        self.metric_name = metric_name
        self.threshold = threshold
        self.comparison = comparison
        self.alert_message = alert_message or f"Alert: {metric_name} exceeded {threshold}"
    
    def check(self, metric):
        value = metric.value
        if self.comparison == "gt":
            return value > self.threshold
        elif self.comparison == "lt":
            return value < self.threshold
        return False


class MonitoringSystemWithAlerts(MonitoringSystem):
    '''Monitoring system with alert capabilities'''
    def __init__(self):
        super().__init__()
        self.alert_rules = []
    
    def add_alert_rule(self, rule):
        self.alert_rules.append(rule)
    
    def check_alerts(self):
        alerts = []
        for metric in self.metrics:
            for rule in self.alert_rules:
                if rule.check(metric):
                    alerts.append({"metric": metric.name, "message": rule.alert_message})
        return alerts


def create_monitoring_system():
    return MonitoringSystemWithAlerts()
