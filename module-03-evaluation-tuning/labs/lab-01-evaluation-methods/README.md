# Lab 01: Evaluation Methods

## Objective
Build a small evaluation harness that scores agent responses for accuracy, completeness, faithfulness, safety, and efficiency.

## Setup
```bash
cd module-03-evaluation-tuning
python -m pytest labs/lab-01-evaluation-methods/tests/ -v
```

## Instructions
1. Review `concepts/01-evaluation-metrics.md` and the evaluation notebook.
2. Implement the missing logic in `starter-code/evaluation_system.py`.
3. Run the tests and inspect which metric assertions fail.
4. Compare with `solution/evaluation_system_solution.py` when finished.

## What You'll Learn
- How to represent a metric result and aggregate multiple results
- How to compute word-overlap accuracy and completeness
- How to score faithfulness against retrieved context
- How to apply simple safety and efficiency heuristics

## Expected Behavior
- `MetricResult.to_dict` returns a serializable metric record.
- `EvaluationSystem` stores results, filters them by name, and averages scores.
- `evaluate_agent` returns exactly five metrics.
- Empty or missing inputs are handled without raising exceptions.
