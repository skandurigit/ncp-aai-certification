# Lab Solutions Index

Every lab in this repository includes a complete reference solution. Learners
should attempt the starter code first, run the tests, and only then compare
their implementation with the solution.

## How to Work Through a Lab

```bash
cd module-XX-name
python -m pytest labs/lab-01-topic/tests/ -v
```

The tests fail against the starter code until the TODO sections are
implemented. After finishing, compare your code with the solution file listed
below and re-run the tests.

## Solutions by Module

| Module | Lab | Starter Code | Tests | Reference Solution |
|--------|-----|--------------|-------|--------------------|
| 01 | Agent Architecture Patterns | `module-01-agent-architecture/labs/lab-01-agent-architecture/starter-code/agent_patterns.py` | `.../tests/test_architectures.py` | `.../solution/agent_patterns_solution.py` |
| 02 | Tool Integration | `module-02-agent-development/labs/lab-01-tool-integration/starter-code/tool_integration.py` | `.../tests/test_tool_integration.py` | `.../solution/tool_integration_solution.py` |
| 03 | Evaluation Methods | `module-03-evaluation-tuning/labs/lab-01-evaluation-methods/starter-code/evaluation_system.py` | `.../tests/test_evaluation.py` | `.../solution/evaluation_system_solution.py` |
| 04 | RAG Implementation | `module-04-knowledge-integration/labs/lab-01-rag-implementation/starter-code/rag_system.py` | `.../tests/test_rag.py` | `.../solution/rag_system_solution.py` |
| 05 | Planning Algorithms | `module-05-cognition-planning-memory/labs/lab-01-planning-algorithms/starter-code/planning_lab.py` | `.../tests/test_planning.py` | `.../solution/planning_lab_solution.py` |
| 06 | NVIDIA NIM Deployment | `module-06-nvidia-platform/labs/lab-01-nim-deployment/starter-code/nim_deployment.py` | `.../tests/test_nim_deployment.py` | `.../solution/nim_deployment_solution.py` |
| 07 | Monitoring Setup | `module-07-monitoring-maintenance/labs/lab-01-monitoring-setup/starter-code/monitoring_system.py` | `.../tests/test_monitoring.py` | `.../solution/monitoring_solution.py` |
| 08 | Deployment Strategies | `module-08-deployment-scaling/labs/lab-01-deployment-strategies/starter-code/deployment_strategies.py` | `.../tests/test_deployment.py` | `.../solution/deployment_strategies_solution.py` |
| 09 | Safety Implementation | `module-09-safety-ethics/labs/lab-01-safety-implementation/starter-code/safety_lab.py` | `.../tests/test_safety.py` | `.../solution/safety_lab_solution.py` |
| 10 | Human-AI Communication | `module-10-human-ai-interaction/labs/lab-01-communication-lab/starter-code/communication_lab.py` | `.../tests/test_communication.py` | `.../solution/communication_lab_solution.py` |

## Validating All Labs

From the repository root:

```bash
python tests/run_all_validations.py
```

The validation script temporarily swaps each reference solution into the
starter file, runs the lab tests, and restores the learner's starter code. All
ten lab suites pass against their solutions.
