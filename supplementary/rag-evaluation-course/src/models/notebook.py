"""
Notebook data models.

Models describing the hands-on Jupyter notebooks that accompany each course
module, including the intentional bugs planted for debugging practice.
"""

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class CellType(str, Enum):
    """Jupyter notebook cell types (mirrors nbformat)."""

    CODE = "code"
    MARKDOWN = "markdown"
    RAW = "raw"


class NotebookCell(BaseModel):
    """A single cell in a Jupyter notebook."""

    cell_type: CellType = Field(..., description="Type of the cell")
    source: str = Field(..., description="Cell source text")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Cell metadata")
    execution_count: Optional[int] = Field(
        default=None, ge=0, description="Execution counter (code cells only)"
    )


class IntentionalBug(BaseModel):
    """
    A bug deliberately planted in a notebook for students to find and fix.

    Corresponds to ``BugLocation`` in the original design document.
    """

    bug_id: str = Field(..., min_length=1, description="Unique bug identifier")
    location: str = Field(..., description="Where the bug lives (e.g. cell or function)")
    description: str = Field(..., min_length=1, description="What is wrong")
    hint: Optional[str] = Field(default=None, description="Hint offered to students")


class JupyterNotebook(BaseModel):
    """A hands-on Jupyter notebook belonging to a course module."""

    notebook_id: str = Field(..., min_length=1, description="Unique notebook identifier")
    module_number: int = Field(..., ge=1, le=7, description="Module this notebook belongs to")
    title: str = Field(..., min_length=1, description="Notebook title")
    learning_objectives: List[str] = Field(
        ..., min_length=1, description="What students will learn (at least one)"
    )
    cells: List[NotebookCell] = Field(default_factory=list, description="Notebook cells")
    intentional_bugs: List[IntentionalBug] = Field(
        default_factory=list, description="Bugs planted for debugging exercises"
    )
    datasets: List[str] = Field(
        default_factory=list, description="Identifiers of datasets used by the notebook"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Notebook metadata")
