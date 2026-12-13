"""
Certification data models.

Models describing NCP-AAI (NVIDIA-Certified Professional: Agentic AI) exam
domains, how deeply the course covers them, and the mock certification exam.
"""

from enum import Enum
from typing import Dict, List

from pydantic import BaseModel, Field, field_validator

from src.models.assessment import Question


class CoverageLevel(str, Enum):
    """
    How deeply the course covers an exam domain.

    The original design used star strings as values, but PRIMARY and CORE both
    mapped to "⭐⭐⭐", which makes CORE an alias of PRIMARY in a Python Enum.
    Distinct values are used here; the star rendering is available via
    :attr:`stars`.
    """

    PRIMARY = "primary"
    CORE = "core"
    SUPPORTING = "supporting"
    CONTEXTUAL = "contextual"

    @property
    def stars(self) -> str:
        """Star-rating rendering used in course documentation."""
        return {
            CoverageLevel.PRIMARY: "⭐⭐⭐",
            CoverageLevel.CORE: "⭐⭐⭐",
            CoverageLevel.SUPPORTING: "⭐⭐",
            CoverageLevel.CONTEXTUAL: "⭐",
        }[self]


class ExamDomain(BaseModel):
    """An NCP-AAI exam domain and the course's coverage of it."""

    domain_id: str = Field(..., min_length=1, description="Unique domain identifier")
    name: str = Field(..., min_length=1, description="Domain name as listed in the exam blueprint")
    weight_percentage: float = Field(
        ..., gt=0, le=100, description="Share of the exam devoted to this domain"
    )
    topics_covered: List[str] = Field(
        default_factory=list, description="Course topics that address this domain"
    )
    coverage_level: CoverageLevel = Field(..., description="Depth of course coverage")


class MockExam(BaseModel):
    """
    A mock certification exam simulating the NCP-AAI format
    (60-70 questions, 120 minutes).
    """

    exam_id: str = Field(..., min_length=1, description="Unique exam identifier")
    title: str = Field(..., min_length=1, description="Exam title")
    questions: List[Question] = Field(..., description="Exam questions (60-70)")
    time_limit_minutes: int = Field(default=120, gt=0, description="Time limit in minutes")
    passing_percentage: float = Field(
        default=70.0, gt=0, le=100, description="Percentage of questions required to pass"
    )
    exam_domains: List[ExamDomain] = Field(
        default_factory=list, description="Exam domains the questions are drawn from"
    )

    @field_validator("questions")
    @classmethod
    def _check_question_count(cls, questions: List[Question]) -> List[Question]:
        if not 60 <= len(questions) <= 70:
            raise ValueError(
                f"Mock exam must have 60-70 questions, got {len(questions)}"
            )
        return questions

    @property
    def passing_score(self) -> int:
        """Number of correct answers required to pass."""
        return int(len(self.questions) * self.passing_percentage / 100)

    def get_domain_distribution(self) -> Dict[str, int]:
        """Return the number of questions per exam domain."""
        distribution: Dict[str, int] = {}
        for question in self.questions:
            distribution[question.exam_domain] = distribution.get(question.exam_domain, 0) + 1
        return distribution
