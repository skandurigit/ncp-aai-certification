# Lab 01: Tool Integration

## Objective
Implement the core building blocks of agent tool use: direct function calling, API wrappers, security boundaries, call tracking, and a combined integration factory.

## Setup
```bash
cd module-02-agent-development
python -m pytest labs/lab-01-tool-integration/tests/ -v
```

## Instructions
1. Review `concepts/02-tool-integration.md` and `notebooks/02-tool-integration.ipynb`.
2. Open `starter-code/tool_integration.py` and complete each class or function marked as a stub.
3. Run the tests. They fail until the expected behavior is implemented.
4. Compare your work with `solution/tool_integration_solution.py` after attempting the exercise.

## What You'll Learn
- How agents invoke functions directly and through a standardized API wrapper
- How to enforce an allow-list security boundary around tools
- How to record tool calls for observability and debugging
- How to compose the pieces into a reusable integration function

## Expected Behavior
- `DirectFunctionCalling.call_function` returns a readable call description.
- `APIWrapper.request` builds a URL from the base URL, endpoint, and query parameters.
- `SecurityBoundary.check_access` allows only configured tools.
- `StateTracker` keeps an ordered history of tool calls.
- `integrate_tools` returns a callable that blocks non-allowed tools and records allowed calls.
