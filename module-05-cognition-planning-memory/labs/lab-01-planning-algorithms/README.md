# Lab 01: Planning Algorithms

## Objective
Implement a classical forward-chaining planner that selects actions by preconditions and effects.

## Setup
```bash
cd module-05-cognition-planning-memory
python -m pytest labs/lab-01-planning-algorithms/tests/ -v
```

## Instructions
1. Review `concepts/03-planning-strategies.md` and the planning notebook.
2. Implement `ClassicalPlanner.plan` in `starter-code/planning_lab.py`.
3. Run the tests, including the unreachable-goal and already-satisfied cases.
4. Compare with `solution/planning_lab_solution.py`.

## What You'll Learn
- How to model actions with preconditions and effects
- How forward chaining builds a plan step by step
- How to detect unreachable goals and avoid repeating actions
- Why planning is a foundation for agentic task decomposition

## Expected Behavior
- Actions whose preconditions hold are applied in order.
- Each action is used at most once.
- An already-satisfied goal produces an empty plan.
- An unreachable goal returns `None`.
