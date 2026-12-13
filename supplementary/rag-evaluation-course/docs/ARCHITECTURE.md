# RAG Evaluation Course - Architecture Documentation

## Overview

This document describes the architecture and design decisions for the RAG Evaluation Course system.

## Project Structure

```
rag-evaluation-course/
├── course/                   # Learners: course content, importable as `course.*`
│   ├── __init__.py          # MODULE_FOLDERS + slide aggregation helpers
│   ├── module_<n>_<topic>/  # mind map, notes, slides, notebook(s), quiz, exercises
│   ├── final_assessment/    # Mock certification exam, capstone project
│   └── exam_prep/           # Study guide, pitfalls, further reading, official/ exam docs
├── instructor_materials/     # Instructors: guide, case studies, optimization examples
├── datasets/                 # Generated sample datasets (git-ignored)
├── build/                    # Generated course_structure.json, delivery packages (git-ignored)
├── scripts/                  # Setup, validation, and packaging scripts
│
├── src/                      # Source code
│   ├── models/              # Pydantic data models for type safety
│   │   ├── course.py        # Module, LectureMaterial, Slide models
│   │   ├── notebook.py      # JupyterNotebook, NotebookCell models
│   │   ├── assessment.py    # Assessment, Question, Quiz models
│   │   ├── dataset.py       # Dataset, TestSet, CourseRecord models
│   │   ├── evaluation.py    # EvaluationResults, Metric models
│   │   ├── rag.py          # RAGPipeline, RAGComponent models
│   │   ├── certification.py # ExamDomain, MockExam models
│   │   └── course_integration.py # CourseStructure: dependencies, terminology, paths
│   │
│   ├── evaluation/          # Evaluation framework implementations
│   ├── synthetic_data/      # Synthetic data generation
│   ├── platform_integration/# NVIDIA platform integrations
│   └── utils/               # Utility functions
│
├── tests/                    # Test suite
│   ├── unit/                # Unit tests for individual components
│   └── property/            # Property-based tests using Hypothesis
│
└── docs/                     # Maintainers: this file, CONTRIBUTING, sources/, archive/
```

Course content (`course/`, `instructor_materials/`) is importable from the repository root
and depends on `src/`; `src/` never imports course content. Scripts locate content by path:
`build_course_structure.py` discovers notebooks with `course/module_*/*.ipynb` and takes
the module number from the folder name.

## Core Components

### 1. Data Models (src/models/)

All data structures use Pydantic for:
- Type safety and validation
- Automatic serialization/deserialization
- Clear API contracts
- Runtime validation

**Key Models:**
- **Module**: Course module with time allocation, learning objectives, exam mappings
- **JupyterNotebook**: Notebook structure with cells, bugs, datasets
- **Assessment**: Quizzes, exams, questions with rubrics
- **Dataset**: Dataset management with preprocessing configs
- **EvaluationResults**: Evaluation metrics and analysis
- **RAGPipeline**: RAG component architecture

### 2. Evaluation Framework (src/evaluation/)

- `framework.py`: Ragas integration, custom LLM-as-a-Judge metrics, results analysis
- `semantic_search.py`: evaluating legacy/semantic search systems and comparing with RAG

### 3. Synthetic Data Generation (src/synthetic_data/)

- `generator.py`: Nemotron-based test data generation, prompt customization, quality checks

### 4. Platform Integration (src/platform_integration/)

- `nvidia_api_client.py`: NVIDIA API client with retries, rate limiting, and error handling
- `nvidia_integration.py`: NIM, Nemotron, Triton, and NeMo integration helpers

### 5. Utilities (src/utils/)

- `dataset_manager.py`: loading and preprocessing the USC Catalog and Amnesty Q&A datasets
- `dataset_validator.py`: schema validation with fix suggestions

## Design Principles

### 1. Type Safety First

All data structures use Pydantic models with:
- Explicit field types
- Validation rules
- Clear documentation
- Example schemas

### 2. Modular Architecture

Components are loosely coupled:
- Clear interfaces between modules
- Dependency injection where appropriate
- Easy to test in isolation
- Extensible for new features

### 3. Test-Driven Development

Comprehensive testing strategy:
- **Unit tests**: Individual component functionality
- **Property tests**: Universal properties using Hypothesis

### 4. Progressive Complexity

Course structure follows learning progression:
1. Foundation concepts (Modules 1-2)
2. Core technical skills (Modules 3-5)
3. Advanced topics (Modules 6-7)

### 5. Certification Alignment

Every component maps to NCP-AAI exam domains:
- Explicit domain mappings in modules
- Coverage level indicators (⭐⭐⭐, ⭐⭐, ⭐)
- Practice questions aligned with exam format

## Data Flow

### Course Delivery Flow

```
Module Definition → Lecture Materials → Jupyter Notebooks → Assessments → Certification
```

### Evaluation Flow

```
Dataset → Preprocessing → RAG Pipeline → Evaluation Metrics → Analysis Report
```

### Synthetic Data Flow

```
Source Dataset → Prompt Engineering → LLM Generation → Quality Validation → Test Set
```

## Configuration Management

### Environment Variables (.env)

- NVIDIA API credentials
- Vector store configuration
- Model endpoints
- Testing profiles

### Pytest Configuration (pytest.ini)

- Test discovery patterns
- Markers for test categorization
- Coverage thresholds

### Hypothesis Configuration (tests/conftest.py)

- Selected via the `HYPOTHESIS_PROFILE` env var or `pytest --hypothesis-profile=<name>`
- Property test profiles (default, dev, ci, thorough)
- Example counts per profile
- Deadline settings

## Testing Strategy

### Unit Tests

Focus on:
- Model validation
- Individual function correctness
- Edge cases and error conditions

### Property-Based Tests

Focus on:
- Universal properties (time allocation, question counts)
- Invariants across all inputs
- Comprehensive input coverage

## Dependencies

### Core Dependencies

- **pydantic**: Data validation and settings management
- **pytest**: Testing framework
- **hypothesis**: Property-based testing
- **langchain**: LLM orchestration
- **ragas**: RAG evaluation framework

### NVIDIA Platform

- **langchain-nvidia-ai-endpoints**: NVIDIA NIM integration
- NVIDIA Nemotron models
- NVIDIA embedding models

### Data Processing

- **pandas**: Tabular data handling
- **numpy**: Numerical operations
- **datasets**: Dataset management

### Notebooks

- **jupyter**: Notebook environment
- **jupyterlab**: Enhanced notebook interface
- **ipykernel**: Python kernel

## Development Workflow

1. **Setup**: Create virtual environment, install dependencies
2. **Development**: Write code with type hints and docstrings
3. **Testing**: Write tests before or alongside implementation
4. **Validation**: Run pytest and hypothesis tests
5. **Documentation**: Update docs and examples
6. **Review**: Code review and quality checks

## Quality Standards

- **Code Coverage**: Target 80%+ coverage
- **Type Safety**: All functions have type hints
- **Documentation**: All public APIs documented
- **Testing**: All features have unit and property tests
- **Style**: Follow PEP 8 with Black formatting

## Resources

- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Hypothesis Documentation](https://hypothesis.readthedocs.io/)
- [Ragas Documentation](https://docs.ragas.io/)
- [NVIDIA NIM Documentation](https://docs.nvidia.com/nim/)
- [NCP-AAI Certification Guide](https://www.nvidia.com/en-us/training/certification/)
