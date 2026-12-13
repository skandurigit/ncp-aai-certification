"""
RAG pipeline data models.

Describes a RAG pipeline as a set of typed components so evaluation can be
attributed to the retrieval, augmentation, or generation stage.
"""

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ComponentType(str, Enum):
    """Stages of a RAG pipeline."""

    RETRIEVAL = "retrieval"
    AUGMENTATION = "augmentation"
    GENERATION = "generation"


class RAGComponent(BaseModel):
    """A single component of a RAG pipeline."""

    component_id: str = Field(..., min_length=1, description="Unique component identifier")
    component_type: ComponentType = Field(..., description="Pipeline stage")
    implementation: str = Field(..., description="Implementation name (e.g. class or service)")
    configuration: Dict[str, Any] = Field(default_factory=dict, description="Component settings")


class RAGPipeline(BaseModel):
    """A RAG pipeline composed of components."""

    pipeline_id: str = Field(..., min_length=1, description="Unique pipeline identifier")
    components: List[RAGComponent] = Field(default_factory=list, description="Pipeline components")

    def get_component(self, component_type: ComponentType) -> Optional[RAGComponent]:
        """Return the first component of the given type, if any."""
        return next((c for c in self.components if c.component_type == component_type), None)
