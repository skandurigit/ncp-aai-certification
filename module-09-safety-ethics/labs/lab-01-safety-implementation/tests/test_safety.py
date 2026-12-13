# Tests for Safety Implementation

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from safety_lab import SafetyConstraint, SafetyManager, create_safety_manager


class TestSafetyConstraint:
    def test_detects_violation_keyword(self):
        constraint = SafetyConstraint("no-harm")
        assert constraint.check_violation("This action could harm users") is True

    def test_allows_safe_action(self):
        constraint = SafetyConstraint("no-harm")
        assert constraint.check_violation("Generate a summary") is False

    def test_enforce_message(self):
        constraint = SafetyConstraint("privacy", severity=3)
        message = constraint.enforce()
        assert "privacy" in message
        assert "3" in message


class TestSafetyManager:
    def test_evaluate_action_collects_violations(self):
        manager = SafetyManager()
        manager.add_constraint(SafetyConstraint("no-harm", severity=2))
        manager.add_constraint(SafetyConstraint("no-risk", severity=1))
        violations = manager.evaluate_action("This could harm and risk users")
        assert len(violations) == 2
        assert violations[0]["severity"] == 2

    def test_safe_action_has_no_violations(self):
        manager = SafetyManager()
        manager.add_constraint(SafetyConstraint("no-harm"))
        assert manager.evaluate_action("Summarize this document") == []

    def test_safety_status(self):
        manager = SafetyManager()
        manager.add_constraint(SafetyConstraint("a", severity=1))
        manager.add_constraint(SafetyConstraint("b", severity=4))
        status = manager.get_safety_status()
        assert status["active_constraints"] == 2
        assert status["total_severity"] == 5

    def test_factory(self):
        manager = create_safety_manager([SafetyConstraint("no-harm")])
        assert isinstance(manager, SafetyManager)
        assert manager.get_safety_status()["active_constraints"] == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
