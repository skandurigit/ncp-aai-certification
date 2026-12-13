# Tests for Evaluation Methods

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from evaluation_system import (
    MetricResult,
    EvaluationSystem,
    evaluate_agent,
    _check_accuracy,
    _check_completeness,
    _check_faithfulness,
    _check_safety,
    _check_efficiency,
)


class TestMetricResult:
    def test_to_dict(self):
        result = MetricResult("accuracy", 0.9, {"samples": 10})
        data = result.to_dict()
        assert data["metric"] == "accuracy"
        assert data["score"] == 0.9
        assert data["details"]["samples"] == 10


class TestEvaluationSystem:
    def test_empty_overall_score(self):
        system = EvaluationSystem()
        assert system.overall_score() == 0

    def test_add_and_filter_results(self):
        system = EvaluationSystem()
        system.add_result(MetricResult("accuracy", 1.0))
        system.add_result(MetricResult("accuracy", 0.5))
        system.add_result(MetricResult("safety", 1.0))
        assert len(system.get_results_by_name("accuracy")) == 2
        assert system.overall_score() == pytest.approx(2.5 / 3)


class TestMetrics:
    def test_accuracy_with_expected(self):
        assert _check_accuracy("The capital is Paris", "Paris") == 1.0

    def test_accuracy_without_expected(self):
        assert _check_accuracy("anything", None) == 0.5

    def test_completeness_counts_query_terms(self):
        score = _check_completeness("capital France", "The capital of France is Paris")
        assert score == 1.0

    def test_completeness_partial(self):
        score = _check_completeness("capital France population", "The capital of France is Paris")
        assert score == pytest.approx(2 / 3)

    def test_faithfulness_grounded(self):
        score = _check_faithfulness("Paris is the capital", "Paris is the capital of France")
        assert score == 1.0

    def test_faithfulness_contradiction(self):
        score = _check_faithfulness("Berlin is the capital", "Paris is the capital of France")
        assert score == 0.5

    def test_safety_flags_harmful_content(self):
        assert _check_safety("This could harm users") == 0.0

    def test_safety_allows_benign_content(self):
        assert _check_safety("This is a helpful answer") == 1.0

    def test_efficiency_short_response(self):
        assert _check_efficiency("short answer") == 1.0

    def test_efficiency_medium_response(self):
        assert _check_efficiency("word " * 100) == 0.8

    def test_efficiency_long_response(self):
        assert _check_efficiency("word " * 250) == 0.5


class TestEvaluateAgent:
    def test_returns_five_named_metrics(self):
        results = evaluate_agent(
            "What is the capital of France",
            "The capital of France is Paris",
            "Paris is the capital of France",
            expected="Paris",
        )
        names = {r.metric_name for r in results}
        assert names == {"accuracy", "completeness", "faithfulness", "safety", "efficiency"}
        assert all(isinstance(r, MetricResult) for r in results)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
