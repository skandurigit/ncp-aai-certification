# Monitoring Setup Lab

# Represents a single metric measurement
class Metric:
    def __init__(self, name, value, timestamp=None, tags=None):
        self.name = name
        self.value = value
        self.timestamp = timestamp or "now"
        self.tags = tags or {}

    def to_dict(self):
        # TODO: return {"metric": name, "value": value, "tags": tags}
        raise NotImplementedError("Implement Metric.to_dict")


# Collects and aggregates metrics from agentic AI systems
class MonitoringSystem:
    def __init__(self):
        self.metrics = []
    
    def record_metric(self, metric):
        self.metrics.append(metric)
    
    def get_metrics_by_name(self, name):
        return [m for m in self.metrics if m.name == name]
    
    def get_latest(self, name):
        metrics = self.get_metrics_by_name(name)
        return metrics[-1] if metrics else None


# Defines an alert threshold condition
class AlertRule:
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


# Monitoring system with alert capabilities
class MonitoringSystemWithAlerts(MonitoringSystem):
    def __init__(self):
        super().__init__()
        self.alert_rules = []
    
    def add_alert_rule(self, rule):
        self.alert_rules.append(rule)
    
    def check_alerts(self):
        # TODO: return one {"metric": ..., "message": ...} entry for every
        # metric/rule pair where rule.check(metric) is True.
        raise NotImplementedError("Implement MonitoringSystemWithAlerts.check_alerts")


def create_monitoring_system():
    return MonitoringSystemWithAlerts()