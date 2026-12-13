# Lab 01: Deployment Strategies

## Objective
Implement the strategy pattern for cloud, on-premises, and hybrid deployment of agent systems.

## Setup
```bash
cd module-08-deployment-scaling
python -m pytest labs/lab-01-deployment-strategies/tests/ -v
```

## Instructions
1. Review `concepts/01-deployment-strategies.md` and the deployment notebook.
2. Implement the stubs in `starter-code/deployment_strategies.py`.
3. Run the tests and then add a new strategy of your own.
4. Compare with `solution/deployment_strategies_solution.py`.

## What You'll Learn
- How the strategy pattern isolates deployment logic
- How a manager can switch strategies at runtime
- How a factory maps environment names to strategy objects
- Trade-offs between cloud, on-premises, and hybrid deployments

## Expected Behavior
- The base strategy raises `NotImplementedError`.
- Each concrete strategy returns a description with its key benefit.
- `DeploymentManager` delegates to the active strategy.
- `get_deployment_strategy` is case-insensitive.
