# Tests for Tool Integration

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from tool_integration import (
    DirectFunctionCalling,
    APIWrapper,
    SecurityBoundary,
    StateTracker,
    integrate_tools,
)


class TestDirectFunctionCalling:
    def test_call_function(self):
        caller = DirectFunctionCalling()
        result = caller.call_function("search", query="NVIDIA")
        assert result == "Calling search with [query=NVIDIA]"

    def test_call_function_multiple_kwargs(self):
        caller = DirectFunctionCalling()
        result = caller.call_function("translate", text="hello", target="fr")
        assert "translate" in result
        assert "text=hello" in result
        assert "target=fr" in result


class TestAPIWrapper:
    def test_request_builds_url(self):
        api = APIWrapper("SearchAPI", "https://api.example.com")
        result = api.request("v1/search", method="GET", query="NVIDIA")
        assert result.startswith("SearchAPI GET https://api.example.com/v1/search")
        assert "query=NVIDIA" in result

    def test_request_default_method(self):
        api = APIWrapper("WeatherAPI", "https://weather.example.com")
        result = api.request("today")
        assert "GET https://weather.example.com/today" in result


class TestSecurityBoundary:
    def test_allowed_tool(self):
        boundary = SecurityBoundary(["search", "calculator"])
        assert boundary.check_access("search") is True

    def test_denied_tool(self):
        boundary = SecurityBoundary(["search"])
        assert boundary.check_access("delete_database") is False


class TestStateTracker:
    def test_record_and_history(self):
        tracker = StateTracker()
        tracker.record_call("search", "results")
        tracker.record_call("calculator", "42")
        history = tracker.get_call_history()
        assert len(history) == 2
        assert history[0]["tool"] == "search"
        assert history[1]["result"] == "42"


class TestIntegrateTools:
    def test_allowed_call(self):
        call = integrate_tools("search", "SearchAPI", "https://api.example.com", ["search"])
        result = call("search", query="agents")
        assert "Calling search" in result
        assert "query=agents" in result

    def test_denied_call(self):
        call = integrate_tools("search", "SearchAPI", "https://api.example.com", ["search"])
        result = call("delete_database", table="users")
        assert result == "Access denied for delete_database"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
