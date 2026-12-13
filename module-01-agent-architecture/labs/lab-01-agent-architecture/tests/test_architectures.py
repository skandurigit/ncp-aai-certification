# Tests for Agent Architecture Patterns

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from agent_patterns import (
    ReActPattern,
    ToolUsePattern,
    ReflectionPattern,
    PlanningPattern,
    create_agent_pattern,
)


class TestAgentArchitecturePatterns:
    def test_react_pattern(self):
        pattern = ReActPattern()
        thought = pattern.think("What is the capital of France?")
        action = pattern.act()
        assert "Thought" in thought
        assert "Action" in action

    def test_tool_use_pattern(self):
        pattern = ToolUsePattern()
        result = pattern.use_tool("search", "NVIDIA")
        assert "Using" in result
        assert "search" in result

    def test_reflection_pattern(self):
        pattern = ReflectionPattern()
        reflection = pattern.reflect("took wrong path")
        assert "Reflecting" in reflection

    def test_planning_pattern(self):
        pattern = PlanningPattern()
        plan = pattern.plan("Find the best AI conference")
        assert "Planning" in plan
        assert "conference" in plan.lower()

    def test_create_agent_pattern(self):
        assert isinstance(create_agent_pattern("react"), ReActPattern)
        assert isinstance(create_agent_pattern("tool_use"), ToolUsePattern)
        assert isinstance(create_agent_pattern("reflection"), ReflectionPattern)
        assert isinstance(create_agent_pattern("planning"), PlanningPattern)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
