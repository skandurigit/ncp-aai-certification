"""
Course data models.

Models describing course modules and their lecture materials (slides,
diagrams, case studies), plus the 40/50/10 time-allocation rules.
"""

from typing import Dict, List, Optional, Union

from pydantic import BaseModel, Field, field_validator

from src.models.assessment import Assessment
from src.models.notebook import JupyterNotebook


#: Target share of module time (percent) for lecture / hands-on / discussion.
TARGET_TIME_ALLOCATION: Dict[str, float] = {
    "lecture": 40.0,
    "hands_on": 50.0,
    "discussion": 10.0,
}


class Slide(BaseModel):
    """A single lecture slide."""

    slide_number: int = Field(..., ge=1, description="1-based position in the deck")
    title: str = Field(..., description="Slide title")
    content: str = Field(..., description="Slide body content")
    speaker_notes: Optional[str] = Field(default=None, description="Notes for the instructor")


class MermaidDiagram(BaseModel):
    """A Mermaid diagram used in lecture materials."""

    diagram_id: str = Field(..., min_length=1, description="Unique diagram identifier")
    title: str = Field(..., description="Diagram title")
    mermaid_code: str = Field(..., min_length=1, description="Mermaid source")
    description: Optional[str] = Field(default=None, description="What the diagram shows")


class CaseStudy(BaseModel):
    """A real-world case study presented in a lecture."""

    title: str = Field(..., description="Case study title")
    industry: str = Field(..., description="Industry (e.g. finance, healthcare)")
    problem: str = Field(..., description="Problem the organisation faced")
    solution: str = Field(..., description="How it was solved")
    outcomes: List[str] = Field(default_factory=list, description="Measured outcomes")


class LectureMaterial(BaseModel):
    """
    Lecture materials for a module.

    ``diagrams`` accepts either raw diagram source strings (e.g. a fenced
    Mermaid block) or structured :class:`MermaidDiagram` objects; both forms
    are used across the codebase.
    """

    module_number: int = Field(..., ge=1, le=7, description="Module these materials belong to")
    title: str = Field(..., description="Lecture title")
    slides: List[Slide] = Field(default_factory=list, description="Slide deck")
    speaker_notes: Dict[int, str] = Field(
        default_factory=dict, description="Slide number -> extended speaker notes"
    )
    diagrams: List[Union[str, MermaidDiagram]] = Field(
        default_factory=list, description="Architecture / data-flow diagrams"
    )
    case_studies: List[CaseStudy] = Field(default_factory=list, description="Case studies")
    explains_architecture: bool = Field(
        default=False, description="Whether the lecture explains a system architecture"
    )


class Module(BaseModel):
    """
    A course module.

    Time is split between lecture/demo, hands-on practice and discussion,
    with a target of 40/50/10 percent respectively.
    """

    module_number: int = Field(..., ge=1, le=7, description="Module number (1-7)")
    title: str = Field(..., min_length=1, description="Module title")
    duration_minutes: int = Field(..., gt=0, description="Scheduled module duration")
    learning_objectives: List[str] = Field(
        ..., min_length=1, description="Learning objectives (at least one)"
    )
    lecture_materials: Optional[LectureMaterial] = Field(
        default=None, description="Lecture materials, if authored"
    )
    notebooks: List[JupyterNotebook] = Field(default_factory=list, description="Hands-on notebooks")
    assessments: List[Assessment] = Field(default_factory=list, description="Module assessments")
    exam_domain_mapping: Dict[str, float] = Field(
        default_factory=dict, description="NCP-AAI exam domain -> exam weight percentage"
    )
    is_technical: bool = Field(
        default=False, description="Whether the module introduces technical concepts"
    )
    lecture_time_minutes: int = Field(..., ge=0, description="Lecture/demo minutes")
    hands_on_time_minutes: int = Field(..., ge=0, description="Hands-on practice minutes")
    discussion_time_minutes: int = Field(..., ge=0, description="Discussion/Q&A minutes")

    @field_validator("exam_domain_mapping")
    @classmethod
    def _check_domain_weights(cls, mapping: Dict[str, float]) -> Dict[str, float]:
        for domain, weight in mapping.items():
            if not domain:
                raise ValueError("Exam domain names must be non-empty")
            if not 0 < weight <= 100:
                raise ValueError(
                    f"Exam domain weight for '{domain}' must be in (0, 100], got {weight}"
                )
        return mapping

    def calculate_time_allocation(self) -> Dict[str, float]:
        """
        Return the percentage of allocated time spent on each activity.

        Percentages are relative to the sum of lecture, hands-on and
        discussion minutes, so they always total 100 (or all 0 if no time is
        allocated).

        Returns:
            Dict with keys ``lecture``, ``hands_on`` and ``discussion``.
        """
        total = self.lecture_time_minutes + self.hands_on_time_minutes + self.discussion_time_minutes
        if total == 0:
            return {"lecture": 0.0, "hands_on": 0.0, "discussion": 0.0}
        return {
            "lecture": self.lecture_time_minutes / total * 100,
            "hands_on": self.hands_on_time_minutes / total * 100,
            "discussion": self.discussion_time_minutes / total * 100,
        }

    def validate_time_allocation(self, tolerance: float = 5.0) -> bool:
        """
        Check that the time split is within ``tolerance`` percentage points
        of the 40/50/10 target for every activity.
        """
        allocation = self.calculate_time_allocation()
        return all(
            abs(allocation[key] - target) <= tolerance
            for key, target in TARGET_TIME_ALLOCATION.items()
        )
