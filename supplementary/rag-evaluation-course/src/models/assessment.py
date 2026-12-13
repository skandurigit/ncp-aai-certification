"""
Assessment data models.

Models for quizzes, hands-on challenges, debugging and design exercises,
the capstone project, and the mock certification exam.
"""

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, model_validator


class AssessmentType(str, Enum):
    """Kinds of assessment used in the course."""

    QUIZ = "quiz"
    HANDS_ON = "hands_on"
    DEBUG = "debug"
    DESIGN = "design"
    CAPSTONE = "capstone"
    MOCK_EXAM = "mock_exam"


class QuestionType(str, Enum):
    """Kinds of question that can appear in an assessment."""

    MULTIPLE_CHOICE = "multiple_choice"
    SCENARIO = "scenario"
    OPEN_ENDED = "open_ended"


class Difficulty(str, Enum):
    """Question difficulty levels."""

    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Question(BaseModel):
    """
    A single assessment question.

    Multiple-choice questions must provide a non-empty list of options.
    Open-ended questions (e.g. capstone deliverables) may omit both options
    and a correct answer.
    """

    question_id: str = Field(..., min_length=1, description="Unique question identifier")
    question_text: str = Field(..., min_length=1, description="The question prompt")
    question_type: QuestionType = Field(..., description="Kind of question")
    options: Optional[List[str]] = Field(
        default=None, description="Answer options (required for multiple choice)"
    )
    correct_answer: Optional[str] = Field(
        default=None, description="Correct answer (option text or letter)"
    )
    explanation: str = Field(..., description="Explanation of the correct answer")
    exam_domain: str = Field(..., description="NCP-AAI exam domain the question targets")
    difficulty: Difficulty = Field(..., description="Difficulty level")
    points: int = Field(default=1, ge=0, description="Points awarded for a correct answer")

    @model_validator(mode="after")
    def _check_options(self) -> "Question":
        if self.question_type == QuestionType.MULTIPLE_CHOICE and not self.options:
            raise ValueError("Multiple choice questions must have options")
        return self


class EvaluationRubric(BaseModel):
    """Scoring rubric for an assessment."""

    rubric_id: str = Field(..., min_length=1, description="Unique rubric identifier")
    criteria: Dict[str, Dict[str, Any]] = Field(
        default_factory=dict,
        description="Criterion name -> details (e.g. points, description, performance levels)",
    )
    total_points: int = Field(..., gt=0, description="Maximum achievable points")
    passing_score: int = Field(..., ge=0, description="Minimum points required to pass")

    @model_validator(mode="after")
    def _check_passing_score(self) -> "EvaluationRubric":
        if self.passing_score > self.total_points:
            raise ValueError(
                f"passing_score ({self.passing_score}) cannot exceed "
                f"total_points ({self.total_points})"
            )
        return self


class Assessment(BaseModel):
    """An assessment (quiz, challenge, capstone, mock exam, ...)."""

    assessment_id: str = Field(..., min_length=1, description="Unique assessment identifier")
    assessment_type: AssessmentType = Field(..., description="Kind of assessment")
    module_number: Optional[int] = Field(
        default=None, ge=1, le=7, description="Owning module; None for course-wide assessments"
    )
    title: str = Field(..., min_length=1, description="Assessment title")
    description: str = Field(default="", description="Assessment description")
    questions: List[Question] = Field(default_factory=list, description="Questions/deliverables")
    rubric: EvaluationRubric = Field(..., description="Scoring rubric")
    time_limit_minutes: Optional[int] = Field(
        default=None, gt=0, description="Time limit in minutes; None for untimed"
    )
