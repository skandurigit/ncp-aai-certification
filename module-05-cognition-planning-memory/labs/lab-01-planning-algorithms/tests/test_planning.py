# Tests for Planning Algorithms

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from planning_lab import Action, PlanningProblem, ClassicalPlanner, create_planner


class TestAction:
    def test_defaults(self):
        action = Action("wait")
        assert action.preconditions == []
        assert action.effects == []

    def test_custom_values(self):
        action = Action("open", ["has_key"], ["door_open"])
        assert action.preconditions == ["has_key"]
        assert action.effects == ["door_open"]


class TestClassicalPlanner:
    def test_simple_sequence(self):
        actions = [
            Action("get_key", [], ["has_key"]),
            Action("open_door", ["has_key"], ["door_open"]),
        ]
        problem = PlanningProblem([], ["door_open"], actions)
        planner = ClassicalPlanner(problem)
        assert planner.plan() == ["get_key", "open_door"]

    def test_goal_already_satisfied(self):
        actions = [Action("noop", [], [])]
        problem = PlanningProblem(["done"], ["done"], actions)
        planner = ClassicalPlanner(problem)
        assert planner.plan() == []

    def test_unreachable_goal_returns_none(self):
        actions = [Action("open_door", ["missing_key"], ["door_open"])]
        problem = PlanningProblem([], ["door_open"], actions)
        planner = ClassicalPlanner(problem)
        assert planner.plan() is None

    def test_factory(self):
        problem = PlanningProblem([], ["goal"], [Action("step", [], ["goal"])])
        planner = create_planner(problem)
        assert isinstance(planner, ClassicalPlanner)
        assert planner.plan() == ["step"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
