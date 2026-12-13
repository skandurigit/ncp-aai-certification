"""
Dataset models for the RAG Evaluation Course.

Defines Pydantic models for dataset metadata, preprocessing configuration,
preprocessed output, Ragas-formatted data, evaluation test sets, structured
course catalog records, and schema validation reports.
"""

import warnings
from enum import Enum
from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field


class DatasetFormat(str, Enum):
    """Supported on-disk dataset formats."""

    CSV = "csv"
    JSON = "json"
    JSONL = "jsonl"
    PARQUET = "parquet"


# ``schema`` is the natural name for the column/field -> type mapping and is
# used throughout the codebase (e.g. ``dataset.schema``). It shadows the
# deprecated ``BaseModel.schema()`` classmethod, which Pydantic warns about;
# the shadowing is intentional, so silence that warning for this class only.
with warnings.catch_warnings():
    warnings.filterwarnings("ignore", message=r".*shadows an attribute in parent.*")

    class Dataset(BaseModel):
        """Metadata describing a dataset file used in the course."""

        dataset_id: str = Field(..., description="Unique dataset identifier")
        name: str = Field(..., description="Human-readable dataset name")
        description: str = Field(default="", description="Dataset description")
        format: DatasetFormat = Field(..., description="On-disk format of the dataset")
        path: str = Field(..., description="Path to the dataset file")
        size_bytes: int = Field(default=0, ge=0, description="File size in bytes")
        num_records: int = Field(default=0, ge=0, description="Number of records")
        schema: Dict[str, str] = Field(
            default_factory=dict,
            description="Mapping of column/field name to its type name",
        )
        metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class PreprocessConfig(BaseModel):
    """Configuration for converting tabular data into embeddable text."""

    include_labels: bool = Field(
        default=True,
        description="Prefix values with descriptive labels (e.g. 'Class name:')",
    )
    columns_to_include: List[str] = Field(
        default_factory=list,
        description="Columns to keep; an empty list keeps all columns",
    )
    chunking_strategy: str = Field(
        default="row_based",
        description="Chunking strategy to apply (e.g. 'row_based')",
    )


class ProcessedDataset(BaseModel):
    """Output of preprocessing: text records ready for embedding."""

    dataset_id: str = Field(..., description="ID of the source dataset")
    processed_records: List[str] = Field(
        default_factory=list, description="Self-descriptive text records"
    )
    embeddings: Optional[List[List[float]]] = Field(
        default=None, description="Optional embeddings, one per processed record"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Processing metadata")


class RagasDataset(BaseModel):
    """Dataset formatted for the Ragas evaluation framework."""

    dataset_id: str = Field(..., description="ID of the source dataset")
    user_inputs: List[str] = Field(default_factory=list, description="User questions")
    retrieved_contexts: List[List[str]] = Field(
        default_factory=list, description="Retrieved context passages per question"
    )
    responses: List[str] = Field(default_factory=list, description="Generated responses")
    ground_truths: Optional[List[str]] = Field(
        default=None, description="Optional reference answers"
    )


class TestSet(BaseModel):
    """A test set of questions, contexts, responses and ground truths."""

    __test__ = False  # Prevent pytest from collecting this class as a test.

    test_set_id: str = Field(..., description="Unique test set identifier")
    name: str = Field(..., description="Test set name")
    questions: List[str] = Field(default_factory=list, description="Test questions")
    contexts: List[Union[str, List[str]]] = Field(
        default_factory=list,
        description="Context for each question (a passage or list of passages)",
    )
    responses: List[str] = Field(default_factory=list, description="Responses per question")
    ground_truths: Optional[List[str]] = Field(
        default=None, description="Optional reference answers per question"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")

    def __len__(self) -> int:
        """Return the number of samples (questions) in the test set."""
        return len(self.questions)

    def validate_lengths(self) -> bool:
        """Return True if all per-sample lists have the same length as ``questions``."""
        n = len(self.questions)
        lists = [self.contexts, self.responses]
        if self.ground_truths is not None:
            lists.append(self.ground_truths)
        return all(len(items) == n for items in lists)


class CourseRecord(BaseModel):
    """A single USC Course Catalog row."""

    course_name: str = Field(..., description="Course code/name, e.g. 'CSCI 567'")
    units: int = Field(..., description="Number of credit units")
    catalog_description: str = Field(..., description="Catalog description of the course")
    schedule_time: str = Field(..., description="Meeting schedule")
    instructor: str = Field(default="TBA", description="Instructor name")
    prerequisites: List[str] = Field(default_factory=list, description="Prerequisite courses")

    def to_embedding_string(self, include_labels: bool = True) -> str:
        """
        Convert the record to a self-descriptive string suitable for embedding.

        Args:
            include_labels: If True, prefix values with labels such as
                "Class name:" and "Units:"; otherwise concatenate raw values.

        Returns:
            Text representation of the course record.

        Example:
            >>> record.to_embedding_string()
            'Class name: CSCI 567. Machine Learning. Units: 4. Schedule: MW 2-3. ...'
        """
        description = self.catalog_description.strip().rstrip(".")
        if include_labels:
            parts = [
                f"Class name: {self.course_name}",
                description,
                f"Units: {self.units}",
                f"Schedule: {self.schedule_time}",
                f"Instructor: {self.instructor}",
            ]
            if self.prerequisites:
                parts.append(f"Prerequisites: {', '.join(self.prerequisites)}")
            return ". ".join(p for p in parts if p) + "."

        parts = [
            self.course_name,
            description,
            str(self.units),
            self.schedule_time,
            self.instructor,
            *self.prerequisites,
        ]
        return " ".join(p for p in parts if p)


class ValidationReport(BaseModel):
    """Result of validating a dataset's schema."""

    dataset_id: str = Field(..., description="ID of the validated dataset")
    is_valid: bool = Field(..., description="True if no errors were found")
    errors: List[str] = Field(default_factory=list, description="Blocking errors")
    warnings: List[str] = Field(default_factory=list, description="Non-blocking warnings")
    schema_issues: List[str] = Field(default_factory=list, description="Schema/type issues")
    suggestions: List[str] = Field(default_factory=list, description="Suggested fixes")
