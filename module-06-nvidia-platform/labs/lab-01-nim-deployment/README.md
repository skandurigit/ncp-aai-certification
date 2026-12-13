# Lab 01: NVIDIA NIM Deployment

## Objective
Model an NVIDIA NIM microservice configuration and deployment workflow.

## Setup
```bash
cd module-06-nvidia-platform
python -m pytest labs/lab-01-nim-deployment/tests/ -v
```

## Instructions
1. Review `concepts/01-nvidia-nim.md` and the NIM notebook.
2. Implement the configuration and deployment stubs in `starter-code/nim_deployment.py`.
3. Run the tests and verify defaults, custom settings, and deployment output.
4. Compare with `solution/nim_deployment_solution.py`.

## What You'll Learn
- Which parameters define a NIM microservice deployment
- How to expose model configuration as a dictionary
- How a deployer consumes that configuration
- How factory functions simplify service creation

## Expected Behavior
- Defaults are `version="latest"`, `max_tokens=1024`, and `temperature=0.7`.
- Custom values override the defaults.
- Deployment output includes the model name, version, token limit, and temperature.
- Factory helpers create and deploy a service without extra setup.
