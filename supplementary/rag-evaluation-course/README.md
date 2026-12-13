# Evaluating RAG and Semantic Search Systems

A hands-on course on evaluating Retrieval-Augmented Generation (RAG) and semantic search
systems, aligned with the **NVIDIA-Certified Professional: Agentic AI (NCP-AAI)** exam.
It covers RAG architecture, synthetic test data generation, Ragas-style evaluation metrics,
search system evaluation, and production monitoring, with half of the course time spent on
hands-on exercises.

## Repository Layout

The repository is organized by who it's for:

```
rag-evaluation-course/
├── README.md                 ← you are here: setup and learning path
├── setup_course.py           ← run this first: guided, approval-gated setup
│
├── course/                   ← LEARNERS: everything, in order
│   ├── README.md             course overview
│   ├── module_1_evolution_of_search_to_rag/
│   │   ├── README.md         what to do in this module, step by step
│   │   └── mind_map.png  slides.md  lecture.md  notebook_0_*.ipynb  quiz.md  concept_summary.md
│   ├── module_2_… … module_7_…/
│   ├── final_assessment/     mock certification exam, capstone project
│   └── exam_prep/            study guide, pitfalls, further reading, official/ exam docs
│
├── instructor_materials/     ← INSTRUCTORS: guide, case studies, dry-run checklist
│
├── docs/                     ← MAINTAINERS
│   ├── ARCHITECTURE.md  CONTRIBUTING.md
│   ├── sources/              material the course was built from
│   └── archive/              old documentation (not maintained)
│
├── src/  scripts/  tests/    supporting code, setup/validation scripts, tests
└── datasets/  build/         generated during setup (git-ignored)
```

## Requirements

- Python 3.10+ (3.11 or 3.12 recommended)
- 8 GB RAM (16 GB recommended), ~5 GB free disk space
- An NVIDIA API key from [build.nvidia.com](https://build.nvidia.com) (free tier is fine)
- Internet access for package installation and the API connectivity check

## Setup

### Guided setup (recommended)

Works on Linux, macOS, Windows, and WSL. It only needs a Python 3.8+ interpreter to run;
no virtual environment or packages are required beforehand.

```bash
git clone https://github.com/FilledVaccum/rag-evaluation-course.git
cd rag-evaluation-course
python setup_course.py            # Windows: py setup_course.py
```

The script works in three phases and changes nothing until you approve:

1. **System check:** OS and architecture (including WSL), Python version, venv/pip support,
   CPU cores, RAM, free disk, GPU (optional), git, access to PyPI and the NVIDIA API,
   an existing `.venv`, and the API key in `.env`. Each item is marked ✓ ok, ! warning, or
   ✗ blocking, with a suggested fix.
2. **Plan:** lists every action it will take.
3. **Configure, after you answer `y`:** creates `.venv`, upgrades pip, installs
   `requirements.txt` plus the course package, creates `.env` (asks for your API key with
   hidden input and keeps an existing key), generates the datasets, registers the `rag-course`
   Jupyter kernel, and runs the environment validation.

| Option | Effect |
|---|---|
| `--check` | Run the system check only; change nothing |
| `--python PATH` | Build `.venv` with a specific interpreter (e.g. if the default is older than 3.10) |
| `--yes` | Approve without prompting, for CI or scripts; reads the key from the `NVIDIA_API_KEY` env var |

Exit codes: `0` success, `1` a check or step failed, `2` you declined the plan. Re-running is
safe: an existing `.venv` and `.env` key are reused.

### Manual setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e .
cp .env.example .env               # then set NVIDIA_API_KEY in .env
python scripts/preload_datasets.py # generate the sample datasets into datasets/
```

Optional extras:

```bash
pip install -e ".[full]"   # Milvus/Pinecone clients, sentence-transformers, BM25, extra viz
pip install -e ".[dev]"    # black, isort, flake8, mypy
```

### Verify the installation

```bash
python scripts/validate_environment.py
```

This checks Python, the virtual environment, dependencies, the API key (with one small
live embedding request), datasets, JupyterLab, and the test suite. You should see
`Passed: 8/8 checks`. Use `--skip-api-check` to work offline or `--skip-tests` for a faster run.

## Configuration

All settings live in `.env` (template: `.env.example`). Only `NVIDIA_API_KEY` is required.

| Variable | Default | Purpose |
|---|---|---|
| `NVIDIA_API_KEY` | — | Your NVIDIA API key (required) |
| `NVIDIA_NIM_ENDPOINT` | `https://integrate.api.nvidia.com/v1` | NIM endpoint |
| `NVIDIA_NEMOTRON_ENDPOINT` | `https://integrate.api.nvidia.com/v1` | Nemotron endpoint |
| `VECTOR_STORE_TYPE` / `VECTOR_STORE_PATH` | `chromadb` / `./data/vector_store` | Vector store |
| `RAGAS_LLM_ENDPOINT` / `RAGAS_EMBEDDING_ENDPOINT` | NIM endpoint | Evaluation endpoints |
| `DATASET_PATH` | `./datasets` | Where datasets are written/read |
| `USC_CATALOG_PATH` / `AMNESTY_QA_PATH` | under `DATASET_PATH` | Individual dataset files |
| `LOG_LEVEL` / `LOG_FILE` | `INFO` / `./logs/course.log` | Logging |
| `HYPOTHESIS_PROFILE` | `default` | Property-test depth: `dev`, `default`, `ci`, `thorough` |

`.env` is git-ignored; never commit it.

## Learning Path

Run all commands from the repository root with the virtual environment active.

| # | Module | Duration | Hands-on |
|---|---|---|---|
| 1 | [Evolution of Search to RAG Systems](course/module_1_evolution_of_search_to_rag/README.md) | 40 min | Notebook 0 |
| 2 | [Embeddings and Vector Stores](course/module_2_embeddings_and_vector_stores/README.md) | 50 min | Notebook 1 |
| 3 | [RAG Architecture and Component Analysis](course/module_3_rag_architecture/README.md) | 70 min | Notebook 2, debugging exercise |
| 4 | [Synthetic Test Data Generation](course/module_4_synthetic_data_generation/README.md) | 80 min | Notebooks 3-4, hands-on challenge |
| 5 | [RAG Evaluation Metrics and Frameworks](course/module_5_rag_evaluation_metrics/README.md) | 100 min | Notebook 5, hands-on + design challenges |
| 6 | [Semantic Search System Evaluation](course/module_6_semantic_search_evaluation/README.md) | 70 min | Notebook 6, hands-on challenge |
| 7 | [Production Deployment and Advanced Topics](course/module_7_production_deployment/README.md) | 60 min | Notebook 7, design challenge |
| | [Final assessment](course/final_assessment/README.md) | | Mock exam (65 questions, 120 min), capstone |

**Total:** 7.8 hours, split 40% lecture/demo, 50% hands-on, 10% discussion in every module.

### Inside each module

Open the module's `README.md` and follow its steps. Every module follows the same pattern:

1. **Mind map** gives you a visual overview of the module.
2. **Slides and lecture notes** cover the concepts, examples, and diagrams in detail.
3. **Notebooks** open in JupyterLab or VS Code. Select the **RAG Evaluation Course**
   kernel and run one cell at a time with **Shift+Enter**.
4. **Exercises** in selected modules let you apply the concepts.
5. **Quiz and concept review** help you check your understanding before moving on.

Start with the [Module 1 mind map](course/module_1_evolution_of_search_to_rag/mind_map.png)
and the [Search Paradigm Comparison notebook](course/module_1_evolution_of_search_to_rag/notebook_0_search_paradigm_comparison.ipynb).
With the course virtual environment active, launch JupyterLab from the repository root:

```bash
python -m jupyterlab
```

In JupyterLab, open **File → New → Terminal** if you want a shell alongside the notebook.

**Intentional bugs:** some notebooks contain planted bugs marked `INTENTIONAL BUG` for
debugging practice (for example, synthesizer ratios that sum to 110% in notebook 4 and a
`scoring_method` typo in notebook 5). Errors from these are expected; fixing them is the
exercise.

**Offline by design:** the notebooks score with local heuristics and simulate model
outputs, so no API credits are spent. Model names in the code and lectures (e.g.
`nvidia/nv-embed-v2`, Nemotron-4-340B) are teaching examples; several have since been
retired from NVIDIA's hosted API. If you wire up real calls, pick current models from
[build.nvidia.com](https://build.nvidia.com); `nvidia/nemotron-3.5-embed-1b` is what the
environment check uses.

### After the modules

- **[Final assessment](course/final_assessment/README.md)**:
  65-question mock exam and capstone project brief
- **[Exam prep](course/exam_prep/README.md)**: certification topic map, common pitfalls,
  prompt engineering guidelines, further reading, and the official NCP-AAI exam documents

### For instructors

See **[instructor_materials/](instructor_materials/README.md)** for the instructor guide, case
studies, optimization examples, the dry-run checklist, and how to export all 88 slides to
Markdown. The course build and validation scripts:

```bash
python scripts/build_course_structure.py            # assemble + validate the 7-module course
python scripts/validate_time_allocations.py         # 40/50/10 split, 6-8 hour total
python scripts/validate_certification_alignment.py  # NCP-AAI domain coverage, mock exam size
python scripts/create_delivery_package.py           # bundle the course into build/delivery_packages/
```

`build_course_structure.py` writes `build/course_structure.json`, which the other three scripts
read, so run it first.

## Datasets

`scripts/preload_datasets.py` writes small sample datasets to `datasets/` (git-ignored). Replace them with
the full datasets for real course runs, keeping the same file names and fields.

| Dataset | File | Format | Used for |
|---|---|---|---|
| USC Course Catalog | `usc_course_catalog.csv` | CSV: `course_name`, `units`, `catalog_description`, `schedule_time`, `instructor` | Chunking, tabular-to-text preprocessing |
| Amnesty Q&A | `amnesty_qa.json` | JSON records: `user_input`, `retrieved_contexts`, `response`, `ground_truth` | Ragas metric computation |

Use `--force` to regenerate or `--validate-only` to check existing files.

## Testing

```bash
pytest                                   # full suite (125 tests)
pytest tests/unit/                       # unit tests
pytest -m property                       # property-based tests (Hypothesis)
pytest --hypothesis-profile=dev          # quicker property tests
pytest --cov=src --cov-report=html       # coverage report in htmlcov/
```

## Code Layout

Course content (`course/`, `instructor_materials/`) imports supporting code as `src.<package>` (e.g.
`from src.models.dataset import Dataset`), which works after `pip install -e .` when you run
from the repository root. See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

| Folder | Contents |
|---|---|
| `src/models/` | Pydantic data models (course, assessment, dataset, evaluation, ...) |
| `src/evaluation/` | Evaluation framework and semantic search evaluation |
| `src/synthetic_data/` | Synthetic test data generation |
| `src/platform_integration/` | NVIDIA API client and integrations |
| `src/utils/` | Dataset loading and validation |

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'src'` or `'course'` | Run from the repo root after `pip install -e .`, with `.venv` active |
| `API key not configured` | Set `NVIDIA_API_KEY` in `.env` (not the `your_api_key_here` placeholder) |
| `API key rejected (HTTP 401/403)` | Regenerate the key at build.nvidia.com |
| `Unexpected response: HTTP 404/410` from the API check | The model was retired or isn't enabled for your account; pick a current embedding model and update `scripts/validate_environment.py` |
| Dataset `FileNotFoundError` | Run `python scripts/preload_datasets.py`; check `DATASET_PATH` in `.env` |
| `course_structure.json not found` | Run `python scripts/build_course_structure.py` first |
| Jupyter kernel missing | `python -m ipykernel install --user --name=rag-course` |
| Python version errors | Run `python setup_course.py --check`; pass a 3.10+ interpreter with `--python` |

## Certification Alignment

- **Primary focus:** Evaluation and Tuning (13% of the NCP-AAI exam)
- **Core content:** Knowledge Integration and Data Handling (10%)
- **Supporting:** Agent Development (15%), Agent Architecture and Design (15%)
- **Referenced:** Deployment and Scaling, NVIDIA Platform Implementation, Run/Monitor/Maintain

Cognition/Planning/Memory, Safety/Ethics/Compliance, and Human-AI Interaction are outside this
course's scope. Run `python scripts/validate_certification_alignment.py` for the full report.

## Contributing

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## License

MIT License.
