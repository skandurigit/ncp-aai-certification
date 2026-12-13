# NCP-AAI Certification Learning Package

**NVIDIA-Certified Professional: Agentic AI (NCP-AAI)** - Complete Learning Package

A comprehensive, well-organized learning repository for the NVIDIA NCP-AAI certification exam, structured by module with learning objectives, concepts, implementation notebooks, labs, key concepts, and mock questions.

## 🎯 Exam Overview

| Metric | Details |
|--------|---------|
| **Certification** | NVIDIA-Certified Professional: Agentic AI |
| **Total Domains** | 10 |
| **Domains Covered** | 10 |
| **Level** | Intermediate |
| **Prerequisites** | 2-3 years AI/ML experience |
| **Target Score** | 85%+ practice questions, 70%+ lab rubrics |

## 📚 Module Structure

Each module follows a consistent structure:

```
module-XX-name/
├── learning-objectives.md     # Exam objectives and learning goals
├── concepts/                  # Theory and concept documentation
├── notebooks/                 # Jupyter implementation notebooks
├── labs/                      # Hands-on labs with starter code, tests, and solutions
├── key-concepts.md            # Summary of critical concepts
└── mock-questions/            # Practice questions per concept
```

## 📊 Modules (Ordered by Exam Weight)

| # | Module | Domain | Weight | Status |
|---|--------|--------|--------|--------|
| 01 | [Agent Architecture](./module-01-agent-architecture/) | Architecture & Design | 15% | ✅ Complete |
| 02 | [Agent Development](./module-02-agent-development/) | Agent Development | 15% | ✅ Complete |
| 03 | [Evaluation & Tuning](./module-03-evaluation-tuning/) | Evaluation & Tuning | 13% | ✅ Complete |
| 04 | [Knowledge Integration](./module-04-knowledge-integration/) | Knowledge Integration | 10% | ✅ Complete |
| 05 | [Cognition, Planning & Memory](./module-05-cognition-planning-memory/) | Cognition, Planning & Memory | 10% | ✅ Complete |
| 06 | [NVIDIA Platform](./module-06-nvidia-platform/) | NVIDIA Platform | 7% | ✅ Complete |
| 07 | [Monitoring & Maintenance](./module-07-monitoring-maintenance/) | Run, Monitor, Maintain | 7% | ✅ Complete |
| 08 | [Deployment & Scaling](./module-08-deployment-scaling/) | Deployment & Scaling | 5% | ✅ Complete |
| 09 | [Safety & Ethics](./module-09-safety-ethics/) | Safety, Ethics & Compliance | 5% | ✅ Complete |
| 10 | [Human-AI Interaction](./module-10-human-ai-interaction/) | Human-AI Interaction | 5% | ✅ Complete |

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Git
- 8GB+ RAM recommended
- NVIDIA API key (for NIM/Guardrails)

### Setup Environment
```bash
# Clone repository
git clone <repository-url>
cd ncp-aai-certification

# Run automated setup
python scripts/setup_env.py

# Or manual setup
python -m venv nvidia-rag-cert
source nvidia-rag-cert/bin/activate  # Linux/Mac
# nvidia-rag-cert\Scripts\activate   # Windows
pip install --upgrade pip
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Register Jupyter kernel
python -m ipykernel install --user --name=nvidia-rag-cert --display-name="Python (NVIDIA RAG)"

# Start Jupyter
jupyter lab
```

### Learning Path
1. **Start with Module 01** - Foundation concepts
2. **Follow module order** - Each builds on previous
3. **Complete notebooks** - Hands-on practice
4. **Do the labs** - Apply concepts end-to-end
5. **Practice mock questions** - Exam preparation
6. **Review key concepts** - Before exam

## 📁 Repository Structure

```
ncp-aai-certification/
├── module-01-agent-architecture/      # 15% - Architecture & Design
├── module-02-agent-development/       # 15% - Agent Development
├── module-03-evaluation-tuning/       # 13% - Evaluation & Tuning
├── module-04-knowledge-integration/   # 10% - Knowledge Integration
├── module-05-cognition-planning-memory/ # 10% - Cognition & Memory
├── module-06-nvidia-platform/         # 7% - NVIDIA Platform
├── module-07-monitoring-maintenance/  # 7% - Run, Monitor, Maintain
├── module-08-deployment-scaling/      # 5% - Deployment & Scaling
├── module-09-safety-ethics/           # 5% - Safety, Ethics & Compliance
├── module-10-human-ai-interaction/    # 5% - Human-AI Interaction
├── quick-reference/                   # Exam cheat sheets
├── supplementary/                     # Deep-dive courses
│   └── rag-evaluation-course/         # 7-module RAG evaluation
├── scripts/                           # Setup & utility scripts
├── tests/                             # Repository validation suite
├── assets/                            # Diagrams & images
├── agents.md                          # Agent instructions
├── requirements.txt                   # Dependencies
├── .env.example                       # Environment template
└── README.md                          # This file
```

## 🧪 Labs and Reference Solutions

Each module includes a hands-on lab with starter code, a pytest suite, and a
complete reference solution. See [LAB_SOLUTIONS.md](./LAB_SOLUTIONS.md) for
the solution index and recommended workflow.

## 🎯 Study Time Allocation

| Domain | Weight | Hours | Priority |
|--------|--------|-------|----------|
| Architecture & Design | 15% | 8-10 | 🔴 Critical |
| Agent Development | 15% | 8-10 | 🔴 Critical |
| Evaluation & Tuning | 13% | 6-8 | 🔴 Critical |
| Knowledge Integration | 10% | 5-6 | 🟡 High |
| Cognition & Memory | 10% | 5-6 | 🟡 High |
| NVIDIA Platform | 7% | 4-5 | 🟡 High |
| Run, Monitor, Maintain | 7% | 4-5 | 🟡 High |
| Deployment & Scaling | 5% | 3-4 | 🟢 Medium |
| Safety & Ethics | 5% | 3-4 | 🟢 Medium |
| Human-AI Interaction | 5% | 3-4 | 🟢 Medium |

**Total: ~55-72 hours**

## ✅ Readiness Checklist

Before scheduling the exam, verify **ALL**:

- [ ] 85%+ on all module practice exams (150+ questions)
- [ ] All 10 lab test suites passing after implementing the starter code
- [ ] Can explain reactive vs. deliberative vs. hybrid architectures
- [ ] Can implement ReAct pattern with tools and iteration limits
- [ ] Can design multi-agent systems (supervisor-worker, pipeline, peer-to-peer)
- [ ] Can implement short-term and long-term memory strategies
- [ ] Can build RAG pipelines (chunking, embeddings, vector stores, retrieval)
- [ ] Can implement evaluation metrics (precision, recall, MRR, faithfulness)
- [ ] Can deploy with Docker, Kubernetes, Helm, NIM
- [ ] Can configure NeMo Guardrails for safety and compliance
- [ ] Can optimize with TensorRT-LLM and Triton
- [ ] Can implement monitoring, logging, tracing, alerting
- [ ] Can design human-in-the-loop interfaces and feedback loops
- [ ] Can analyze scenario-based questions in ~2 minutes

## 📚 Additional Resources

### Quick Reference
- [Formulas & Metrics](./quick-reference/formulas-metrics.md)
- [Command Cheatsheet](./quick-reference/command-cheatsheet.md)
- [Patterns & Anti-Patterns](./quick-reference/patterns-antipatterns.md)
- [Decision Trees](./quick-reference/decision-trees.md)
- [Troubleshooting Flowcharts](./quick-reference/troubleshooting-flowcharts.md)
- [Exam Tips](./quick-reference/exam-tips.md)

### Supplementary Courses
- [RAG Evaluation Course](./supplementary/rag-evaluation-course/) - 7-module deep-dive

### Official NVIDIA Resources
- [NCP-AAI Official Study Guide](https://www.nvidia.com/en-us/training/certification/)
- [NVIDIA NIM Documentation](https://docs.nvidia.com/nim/)
- [NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
- [Triton Inference Server](https://docs.nvidia.com/deeplearning/triton-inference-server/)

## 🧪 Validation

Current status (validated locally):

| Check | Result |
|---|---|
| Module structure | 10/10 modules complete |
| Learning notebooks | 37/37 execute end-to-end |
| Concept files | 52 |
| Mock-question files | 32 |
| Lab suites | 10/10 passing against reference solutions |

Run the repository validation suite:
```bash
python tests/run_all_validations.py
```

This checks module structure, notebook JSON, concept and question files, lab
files, Python syntax, and all ten lab test suites against their reference
solutions.

## 🤝 Contributing

1. Follow the module structure exactly
2. Add mock questions for new concepts
3. Ensure notebooks run without errors
4. Update tests for new functionality
4. Follow NVIDIA best practices

## 📄 License

This learning package is for educational purposes. Please respect NVIDIA's certification policies.

---

**Good luck with your NCP-AAI certification journey! 🎓**