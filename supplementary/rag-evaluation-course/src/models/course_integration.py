"""
Course integration models.

Ties the seven modules together: prerequisites, cross-references between
modules, shared terminology, and recommended learning paths. The
``create_default_*`` factories hold the canonical course wiring used by
``scripts/build_course_structure.py``.
"""

from typing import Dict, List, Set

from pydantic import BaseModel, Field, model_validator

from src.models.course import Module


class ModuleDependency(BaseModel):
    """Prerequisite relationship: ``module_number`` requires ``depends_on``."""

    module_number: int = Field(..., ge=1, le=7)
    depends_on: List[int] = Field(default_factory=list, description="Prerequisite module numbers")
    reason: str = Field(default="", description="Why the prerequisite is needed")


class CrossReference(BaseModel):
    """A reference from one module's content to another module."""

    source_module: int = Field(..., ge=1, le=7)
    target_module: int = Field(..., ge=1, le=7)
    description: str = Field(..., min_length=1)


class TerminologyEntry(BaseModel):
    """A key term, the module that introduces it, and its aliases."""

    term: str = Field(..., min_length=1)
    definition: str = Field(..., min_length=1)
    introduced_in_module: int = Field(..., ge=1, le=7)
    aliases: List[str] = Field(default_factory=list)


class NavigationPath(BaseModel):
    """A recommended order through (a subset of) the modules."""

    path_name: str = Field(..., min_length=1)
    description: str = Field(default="")
    target_audience: str = Field(default="")
    module_sequence: List[int] = Field(..., min_length=1)
    estimated_hours: float = Field(..., gt=0)


class CourseStructure(BaseModel):
    """The complete, integrated course."""

    course_title: str = Field(..., min_length=1)
    course_version: str = Field(default="1.0.0")
    modules: List[Module] = Field(..., min_length=1)
    dependencies: List[ModuleDependency] = Field(default_factory=list)
    cross_references: List[CrossReference] = Field(default_factory=list)
    terminology: List[TerminologyEntry] = Field(default_factory=list)
    navigation_paths: List[NavigationPath] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_unique_modules(self) -> "CourseStructure":
        numbers = [m.module_number for m in self.modules]
        if len(numbers) != len(set(numbers)):
            raise ValueError(f"Duplicate module numbers: {numbers}")
        return self

    def calculate_total_duration(self) -> int:
        """Total scheduled minutes across all modules."""
        return sum(m.duration_minutes for m in self.modules)

    def get_prerequisites(self, module_number: int) -> List[Module]:
        """Modules that must be completed before ``module_number``."""
        prereq_numbers = {
            n for d in self.dependencies if d.module_number == module_number for n in d.depends_on
        }
        return [m for m in self.modules if m.module_number in prereq_numbers]

    def validate_dependencies(self) -> bool:
        """True if every dependency references existing modules and there are no cycles."""
        known = {m.module_number for m in self.modules}
        graph: Dict[int, Set[int]] = {n: set() for n in known}
        for dep in self.dependencies:
            if dep.module_number not in known or not set(dep.depends_on) <= known:
                return False
            graph[dep.module_number] |= set(dep.depends_on)
        try:
            self._topological_order(graph)
        except ValueError:
            return False
        return True

    def get_learning_sequence(self) -> List[int]:
        """Module numbers in an order that respects all prerequisites."""
        graph: Dict[int, Set[int]] = {m.module_number: set() for m in self.modules}
        for dep in self.dependencies:
            graph.setdefault(dep.module_number, set()).update(dep.depends_on)
        return self._topological_order(graph)

    @staticmethod
    def _topological_order(graph: Dict[int, Set[int]]) -> List[int]:
        order: List[int] = []
        remaining = {node: set(deps) for node, deps in graph.items()}
        while remaining:
            ready = sorted(n for n, deps in remaining.items() if not deps - set(order))
            if not ready:
                raise ValueError("Circular module dependency")
            order.append(ready[0])
            del remaining[ready[0]]
        return order

    def get_exam_domain_coverage(self) -> Dict[str, List[int]]:
        """Exam domain -> module numbers that map to it."""
        coverage: Dict[str, List[int]] = {}
        for module in self.modules:
            for domain in module.exam_domain_mapping:
                coverage.setdefault(domain, []).append(module.module_number)
        return coverage

    def get_cross_references_from(self, module_number: int) -> List[CrossReference]:
        return [r for r in self.cross_references if r.source_module == module_number]

    def get_cross_references_to(self, module_number: int) -> List[CrossReference]:
        return [r for r in self.cross_references if r.target_module == module_number]

    def get_terminology_by_module(self, module_number: int) -> List[TerminologyEntry]:
        return [t for t in self.terminology if t.introduced_in_module == module_number]


def create_default_dependencies() -> List[ModuleDependency]:
    """Canonical prerequisite graph for the seven modules."""
    return [
        ModuleDependency(module_number=2, depends_on=[1], reason="Embeddings build on semantic search concepts"),
        ModuleDependency(module_number=3, depends_on=[2], reason="RAG architecture uses embeddings and vector stores"),
        ModuleDependency(module_number=4, depends_on=[3], reason="Test data targets specific RAG components"),
        ModuleDependency(module_number=5, depends_on=[3, 4], reason="Metrics evaluate components using synthetic test sets"),
        ModuleDependency(module_number=6, depends_on=[2, 5], reason="Search evaluation reuses retrieval metrics"),
        ModuleDependency(module_number=7, depends_on=[5, 6], reason="Production monitoring applies all evaluation techniques"),
    ]


def create_default_cross_references() -> List[CrossReference]:
    """Canonical links between module content."""
    return [
        CrossReference(source_module=1, target_module=6, description="BM25 vs semantic search comparison revisited for enterprise search evaluation"),
        CrossReference(source_module=2, target_module=3, description="Chunking and embedding choices determine retrieval quality"),
        CrossReference(source_module=3, target_module=5, description="Component-level failures map to retrieval vs generation metrics"),
        CrossReference(source_module=4, target_module=5, description="Synthetic test sets feed Ragas evaluation"),
        CrossReference(source_module=5, target_module=6, description="Context precision/recall applied to search-only systems"),
        CrossReference(source_module=5, target_module=7, description="Offline metrics become production monitoring signals"),
    ]


def create_default_terminology() -> List[TerminologyEntry]:
    """Key terms students should master, by introducing module."""
    return [
        TerminologyEntry(term="RAG", definition="Retrieval-Augmented Generation: grounding LLM output in retrieved documents", introduced_in_module=1, aliases=["Retrieval-Augmented Generation"]),
        TerminologyEntry(term="BM25", definition="Lexical ranking function based on term frequency and document length", introduced_in_module=1),
        TerminologyEntry(term="Embedding", definition="Dense vector representation capturing semantic meaning", introduced_in_module=2, aliases=["Vector embedding"]),
        TerminologyEntry(term="Chunking", definition="Splitting documents into retrievable units", introduced_in_module=2),
        TerminologyEntry(term="Retriever", definition="Component that selects relevant context for a query", introduced_in_module=3),
        TerminologyEntry(term="Synthetic test data", definition="LLM-generated question/answer pairs used to evaluate a RAG system", introduced_in_module=4),
        TerminologyEntry(term="Faithfulness", definition="Degree to which response claims are supported by retrieved context", introduced_in_module=5, aliases=["Groundedness"]),
        TerminologyEntry(term="Context precision", definition="Share of retrieved context that is relevant, weighted by rank", introduced_in_module=5),
        TerminologyEntry(term="LLM-as-a-Judge", definition="Using an LLM to score outputs against criteria", introduced_in_module=5),
        TerminologyEntry(term="NDCG", definition="Normalized Discounted Cumulative Gain: rank-aware retrieval quality", introduced_in_module=6),
        TerminologyEntry(term="Drift", definition="Change in query or data distribution that degrades quality over time", introduced_in_module=7),
    ]


def create_default_navigation_paths() -> List[NavigationPath]:
    """Recommended learning paths."""
    return [
        NavigationPath(
            path_name="Complete Course",
            description="All modules in order.",
            target_audience="Students preparing for the NCP-AAI certification",
            module_sequence=[1, 2, 3, 4, 5, 6, 7],
            estimated_hours=7.8,
        ),
        NavigationPath(
            path_name="Evaluation Fast Track",
            description="Focus on evaluation for learners who already build RAG systems.",
            target_audience="Practitioners familiar with RAG and vector stores",
            module_sequence=[3, 4, 5, 6],
            estimated_hours=5.3,
        ),
        NavigationPath(
            path_name="Production Focus",
            description="Evaluation metrics and production monitoring.",
            target_audience="ML/platform engineers operating RAG in production",
            module_sequence=[3, 5, 7],
            estimated_hours=3.8,
        ),
    ]
