#!/usr/bin/env python3
"""Validate the NCP-AAI learning repository.

Checks:
- all ten modules exist with the expected structure
- every notebook is valid JSON with a cells list
- every concept and mock-question file is non-empty
- every lab has starter code, tests, a solution, and a README
- every starter and solution file compiles
- every lab test suite passes against its reference solution

Run from the repository root:
    python tests/run_all_validations.py
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_MODULE_ENTRIES = [
    "concepts",
    "notebooks",
    "labs",
    "mock-questions",
    "key-concepts.md",
    "learning-objectives.md",
]


def module_dirs() -> list[Path]:
    return sorted(p for p in ROOT.glob("module-*") if p.is_dir())


def check_structure() -> list[str]:
    errors: list[str] = []
    modules = module_dirs()
    if len(modules) != 10:
        errors.append(f"Expected 10 modules, found {len(modules)}")
    for module in modules:
        for entry in REQUIRED_MODULE_ENTRIES:
            if not (module / entry).exists():
                errors.append(f"{module.name}: missing {entry}")
        concepts = list((module / "concepts").glob("*.md"))
        questions = list((module / "mock-questions").glob("*.md"))
        notebooks = list((module / "notebooks").glob("*.ipynb"))
        if not concepts:
            errors.append(f"{module.name}: no concept files")
        if not questions:
            errors.append(f"{module.name}: no mock-question files")
        if not notebooks:
            errors.append(f"{module.name}: no notebooks")
        for folder in ("concepts", "mock-questions"):
            for path in (module / folder).glob("*.md"):
                if path.stat().st_size < 100:
                    errors.append(f"{path.relative_to(ROOT)}: file is suspiciously small")
    return errors


def check_notebooks() -> list[str]:
    errors: list[str] = []
    for path in sorted(ROOT.glob("module-*/notebooks/*.ipynb")):
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue
        if not isinstance(data.get("cells"), list) or not data["cells"]:
            errors.append(f"{path.relative_to(ROOT)}: missing or empty cells")
        if data.get("nbformat") != 4:
            errors.append(f"{path.relative_to(ROOT)}: expected nbformat 4")
    return errors


def check_labs() -> tuple[list[str], int, int]:
    errors: list[str] = []
    passed = 0
    total = 0

    for lab in sorted(ROOT.glob("module-*/labs/lab-*")):
        if not lab.is_dir():
            continue
        total += 1
        label = str(lab.relative_to(ROOT))
        if not (lab / "README.md").is_file():
            errors.append(f"{label}: missing README.md")

        starter_dir = lab / "starter-code"
        solution_dir = lab / "solution"
        tests_dir = lab / "tests"

        starter_files = sorted(
            p for p in starter_dir.glob("*.py") if p.name != "__init__.py"
        ) if starter_dir.is_dir() else []
        solution_files = sorted(
            p for p in solution_dir.glob("*.py") if p.name != "__init__.py"
        ) if solution_dir.is_dir() else []
        test_files = sorted(tests_dir.glob("test_*.py")) if tests_dir.is_dir() else []

        if len(starter_files) != 1:
            errors.append(f"{label}: expected one starter module, found {len(starter_files)}")
            continue
        if len(solution_files) != 1:
            errors.append(f"{label}: expected one solution module, found {len(solution_files)}")
            continue
        if not test_files:
            errors.append(f"{label}: no test_*.py files")
            continue

        starter = starter_files[0]
        solution = solution_files[0]

        for path in [starter, solution, *test_files]:
            try:
                compile(path.read_text(), str(path), "exec")
            except SyntaxError as exc:
                errors.append(f"{path.relative_to(ROOT)}: syntax error ({exc})")

        # Run the lab tests against the reference solution without permanently
        # changing the learner's starter file.
        original = starter.read_text()
        pycache = starter.parent / "__pycache__"
        try:
            if pycache.exists():
                shutil.rmtree(pycache)
            starter.write_text(solution.read_text())
            env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
            proc = subprocess.run(
                [sys.executable, "-m", "pytest", str(tests_dir), "-q",
                 "--no-header", "-p", "no:cacheprovider"],
                cwd=ROOT,
                env=env,
                capture_output=True,
                text=True,
                timeout=180,
            )
            if proc.returncode == 0:
                passed += 1
            else:
                errors.append(
                    f"{label}: tests failed against solution\n"
                    + (proc.stdout + proc.stderr)[-2000:]
                )
        except Exception as exc:  # pragma: no cover - defensive
            errors.append(f"{label}: could not run tests ({exc})")
        finally:
            starter.write_text(original)
            if pycache.exists():
                shutil.rmtree(pycache)

    return errors, passed, total


def main() -> int:
    print("NCP-AAI repository validation")
    print("=" * 64)

    errors: list[str] = []
    errors.extend(check_structure())
    errors.extend(check_notebooks())
    lab_errors, passed, total = check_labs()
    errors.extend(lab_errors)

    modules = module_dirs()
    notebooks = list(ROOT.glob("module-*/notebooks/*.ipynb"))
    concepts = list(ROOT.glob("module-*/concepts/*.md"))
    questions = list(ROOT.glob("module-*/mock-questions/*.md"))

    print(f"Modules:        {len(modules)}")
    print(f"Concept files:  {len(concepts)}")
    print(f"Notebooks:      {len(notebooks)}")
    print(f"Mock questions: {len(questions)}")
    print(f"Lab suites:     {passed}/{total} passing against reference solutions")
    print("=" * 64)

    if errors:
        print(f"FAILED with {len(errors)} issue(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
