# Lab 01: Monitoring Setup

## Objective
Implement metric collection, lookup, threshold alerting, and a monitoring system with active alert rules.

## Setup
```bash
cd module-07-monitoring-maintenance
python -m pytest labs/lab-01-monitoring-setup/tests/ -v
```

## Instructions
1. Review `concepts/01-monitoring-metrics.md` and the monitoring notebook.
2. Implement the stubs in `starter-code/monitoring_system.py`.
3. Run the tests to verify metric storage, latest-value lookup, and alert evaluation.
4. Compare with `solution/monitoring_solution.py`.

## What You'll Learn
- How to model a metric with tags and a timestamp
- How to store, filter, and retrieve the latest measurement
- How greater-than and less-than alert rules work
- How to evaluate all metrics against all active rules

## Expected Behavior
- `Metric` supplies a default timestamp and tags and can serialize itself.
- `MonitoringSystem` filters metrics by name and returns the latest one.
- `AlertRule` supports `gt` and `lt` comparisons.
- `MonitoringSystemWithAlerts.check_alerts` returns one alert per triggered rule.
