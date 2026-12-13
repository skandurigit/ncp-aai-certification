# Tests for Monitoring Setup

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from monitoring_system import (
    Metric,
    MonitoringSystem,
    AlertRule,
    MonitoringSystemWithAlerts,
    create_monitoring_system,
)


class TestMetric:
    def test_defaults(self):
        metric = Metric("latency", 120.0)
        assert metric.timestamp == "now"
        assert metric.tags == {}

    def test_to_dict(self):
        metric = Metric("latency", 120.0, tags={"service": "agent"})
        data = metric.to_dict()
        assert data["metric"] == "latency"
        assert data["value"] == 120.0
        assert data["tags"]["service"] == "agent"


class TestMonitoringSystem:
    def test_record_and_filter(self):
        system = MonitoringSystem()
        system.record_metric(Metric("latency", 100))
        system.record_metric(Metric("latency", 120))
        system.record_metric(Metric("errors", 2))
        assert len(system.get_metrics_by_name("latency")) == 2

    def test_get_latest(self):
        system = MonitoringSystem()
        system.record_metric(Metric("latency", 100))
        system.record_metric(Metric("latency", 120))
        assert system.get_latest("latency").value == 120

    def test_get_latest_missing(self):
        assert MonitoringSystem().get_latest("missing") is None


class TestAlertRule:
    def test_greater_than_triggered(self):
        rule = AlertRule("latency", 100, comparison="gt")
        assert rule.check(Metric("latency", 150)) is True

    def test_greater_than_not_triggered(self):
        rule = AlertRule("latency", 100, comparison="gt")
        assert rule.check(Metric("latency", 50)) is False

    def test_less_than_triggered(self):
        rule = AlertRule("success_rate", 0.9, comparison="lt")
        assert rule.check(Metric("success_rate", 0.8)) is True

    def test_default_message(self):
        rule = AlertRule("latency", 100)
        assert "latency" in rule.alert_message
        assert "100" in rule.alert_message


class TestMonitoringSystemWithAlerts:
    def test_check_alerts_returns_violations(self):
        system = MonitoringSystemWithAlerts()
        system.add_alert_rule(AlertRule("latency", 100, comparison="gt"))
        system.record_metric(Metric("latency", 150))
        alerts = system.check_alerts()
        assert len(alerts) == 1
        assert alerts[0]["metric"] == "latency"

    def test_factory(self):
        assert isinstance(create_monitoring_system(), MonitoringSystemWithAlerts)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
