# Lab 01: Safety Implementation

## Objective
Implement a layered safety check that evaluates agent actions against multiple constraints.

## Setup
```bash
cd module-09-safety-ethics
python -m pytest labs/lab-01-safety-implementation/tests/ -v
```

## Instructions
1. Review `concepts/01-safety-frameworks.md` and the safety notebook.
2. Implement the stubs in `starter-code/safety_lab.py`.
3. Run the tests and extend the violation keywords with a policy of your own.
4. Compare with `solution/safety_lab_solution.py`.

## What You'll Learn
- How to represent a safety constraint with severity and an enforcement action
- How to detect risky actions before execution
- How to aggregate violations across constraints
- How to report the active safety posture

## Expected Behavior
- `SafetyConstraint.check_violation` detects risky keywords.
- `SafetyManager.evaluate_action` returns every matching violation with its severity.
- `get_safety_status` reports the number of constraints and total severity.
- `create_safety_manager` optionally installs an initial set of constraints.
