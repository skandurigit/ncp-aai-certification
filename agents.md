# Agent Instructions for NCP-AAI Certification Learning Repository

## Repository Overview
This repository contains a comprehensive, well-organized learning package for the **NVIDIA-Certified Professional: Agentic AI (NCP-AAI)** certification exam.

## Repository Structure
```
ncp-aai-certification/
├── module-01-agent-architecture/      # 15% exam weight
├── module-02-agent-development/       # 15% exam weight
├── module-03-evaluation-tuning/       # 13% exam weight
├── module-04-knowledge-integration/   # 10% exam weight
├── module-05-cognition-planning-memory/ # 10% exam weight
├── module-06-nvidia-platform/         # 7% exam weight
├── module-07-monitoring-maintenance/  # 7% exam weight
├── module-08-deployment-scaling/      # 5% exam weight
├── module-09-safety-ethics/           # 5% exam weight
├── module-10-human-ai-interaction/    # 5% exam weight
├── quick-reference/                   # Exam cheat sheets
├── supplementary/                     # Deep-dive courses
├── scripts/                           # Utility scripts
├── tests/                             # Validation tests
└── assets/                            # Diagrams and images
```

## Module Structure (Each Module)
```
module-XX-name/
├── learning-objectives.md     # Exam objectives and learning goals
├── concepts/                  # Theory and concept documentation
│   ├── concept-1.md
│   ├── concept-2.md
│   └── ...
├── notebooks/                 # Jupyter implementation notebooks
│   ├── notebook-1.ipynb
│   ├── notebook-2.ipynb
│   └── ...
├── labs/                      # Hands-on lab exercises
│   └── lab-01-topic/
│       ├── README.md          # Objective, setup, and instructions
│       ├── starter-code/      # Learner implementation with TODOs
│       ├── tests/             # pytest suite
│       └── solution/          # Complete reference solution
├── key-concepts.md            # Summary of critical concepts
└── mock-questions/            # Practice questions and full practice exam
    ├── concept-1-questions.md
    ├── ...
    └── full-practice-exam.md
```

## Agent Workflow Guidelines

### When Adding Content
1. **Follow the module structure exactly** - each concept gets its own file
2. **Link concepts to exam objectives** - reference the NCP-AAI official study guide
3. **Include practical implementation** - every concept should have a notebook
4. **Add mock questions** - 3-5 scenario-based questions per concept
5. **Maintain consistency** - use the same formatting across modules

### Content Standards
- **Learning Objectives**: Map directly to NCP-AAI exam objectives
- **Concepts**: Theory + diagrams + code examples + NVIDIA integration
- **Notebooks**: Runnable code with explanations, visualizations
- **Labs**: Starter code, solution, test data, rubric
- **Mock Questions**: Scenario-based, 4 options, detailed explanations

### NVIDIA Platform Integration
Every module should reference relevant NVIDIA tools:
- **NIM** - Inference microservices
- **NeMo Guardrails** - Safety/compliance
- **TensorRT-LLM** - Optimization
- **Triton Inference Server** - Model serving
- **NeMo Agent Toolkit** - Agent orchestration

### Quality Checks
Before committing:
- [ ] All notebooks run without errors
- [ ] Mock questions have correct answers with explanations
- [ ] Links to official NVIDIA documentation work
- [ ] Code follows best practices (error handling, type hints)
- [ ] Diagrams use Mermaid syntax for renderability

## Exam Weight Distribution
| Module | Domain | Weight |
|--------|--------|--------|
| 01 | Agent Architecture & Design | 15% |
| 02 | Agent Development | 15% |
| 03 | Evaluation & Tuning | 13% |
| 04 | Knowledge Integration | 10% |
| 05 | Cognition, Planning & Memory | 10% |
| 06 | NVIDIA Platform | 7% |
| 07 | Monitoring & Maintenance | 7% |
| 08 | Deployment & Scaling | 5% |
| 09 | Safety, Ethics & Compliance | 5% |
| 10 | Human-AI Interaction | 5% |

## Useful Commands
```bash
# Run validation tests
python tests/run_all_validations.py

# Start Jupyter Lab
jupyter lab

# Run specific module tests
python -m pytest tests/module-01/ -v
```

## Resources
- [NCP-AAI Official Study Guide](https://www.nvidia.com/en-us/training/certification/)
- [NVIDIA NIM Documentation](https://docs.nvidia.com/nim/)
- [NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)