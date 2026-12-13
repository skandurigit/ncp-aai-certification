"""
Evaluation data models.

Models for RAG evaluation metrics, per-sample and aggregated results,
custom (LLM-as-a-Judge) metric definitions, and analysis reports.
"""

from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

from pydantic import BaseModel, Field, field_validator


class MetricType(str, Enum):
    """Which part of a RAG pipeline a metric evaluates."""

    RETRIEVAL = "retrieval"
    GENERATION = "generation"
    END_TO_END = "end_to_end"


class Metric(BaseModel):
    """Description of an evaluation metric."""

    metric_id: str = Field(..., min_length=1, description="Unique metric identifier")
    name: str = Field(..., min_length=1, description="Human-readable metric name")
    metric_type: MetricType = Field(..., description="Pipeline stage the metric evaluates")
    description: str = Field(default="", description="What the metric measures")
    score_range: Tuple[float, float] = Field(default=(0.0, 1.0), description="(min, max) score")
    higher_is_better: bool = Field(default=True, description="Whether larger scores are better")

    @field_validator("score_range")
    @classmethod
    def _check_range(cls, value: Tuple[float, float]) -> Tuple[float, float]:
        if value[0] >= value[1]:
            raise ValueError(f"score_range min must be below max, got {value}")
        return value


class DetailedResult(BaseModel):
    """Evaluation scores for a single sample."""

    sample_id: str = Field(..., description="Sample identifier")
    query: str = Field(..., description="User question")
    response: str = Field(..., description="Generated response")
    context: str = Field(default="", description="Retrieved context (joined)")
    ground_truth: Optional[str] = Field(default=None, description="Reference answer, if any")
    metric_scores: Dict[str, float] = Field(default_factory=dict, description="Metric -> score")


class EvaluationResults(BaseModel):
    """Aggregated results of an evaluation run."""

    evaluation_id: str = Field(..., min_length=1, description="Unique evaluation identifier")
    metrics: Dict[str, float] = Field(default_factory=dict, description="Metric -> mean score")
    detailed_results: List[DetailedResult] = Field(
        default_factory=list, description="Per-sample results"
    )
    summary: str = Field(default="", description="Human-readable summary")
    recommendations: List[str] = Field(default_factory=list, description="Suggested improvements")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Run metadata")

    def get_metric_statistics(self, metric_name: str) -> Dict[str, float]:
        """
        Mean/min/max/std of a metric across per-sample results.

        Falls back to the aggregated score when no per-sample scores exist.
        """
        scores = [
            r.metric_scores[metric_name]
            for r in self.detailed_results
            if metric_name in r.metric_scores
        ]
        if not scores:
            value = self.metrics.get(metric_name, 0.0)
            return {"mean": value, "min": value, "max": value, "std": 0.0, "count": 0}
        mean = sum(scores) / len(scores)
        std = (sum((x - mean) ** 2 for x in scores) / len(scores)) ** 0.5
        return {"mean": mean, "min": min(scores), "max": max(scores), "std": std, "count": len(scores)}


class MetricDefinition(BaseModel):
    """
    Specification for a custom LLM-as-a-Judge (or other) metric.

    ``scoring_method`` is expected to be "llm", "embedding", or "rule_based". It is
    deliberately not enforced: notebook 5 plants a typo here for students to find.
    """

    name: str = Field(..., min_length=1, description="Metric name")
    description: str = Field(default="", description="What the metric measures")
    evaluation_criteria: List[str] = Field(..., min_length=1, description="Criteria to score")
    prompt_template: str = Field(..., min_length=1, description="Judge prompt template")
    scoring_method: str = Field(default="llm", description="llm, embedding, or rule_based")


class CustomMetric(BaseModel):
    """A custom metric ready to be used by the evaluation framework."""

    metric_id: str = Field(..., min_length=1, description="Unique metric identifier")
    name: str = Field(..., min_length=1, description="Metric name")
    prompt_template: str = Field(..., description="Judge prompt template")
    scoring_rubric: Dict[str, str] = Field(default_factory=dict, description="Score -> meaning")
    output_format: str = Field(default="json", description="Expected judge output format")


class AnalysisReport(BaseModel):
    """Interpretation of evaluation results with actionable recommendations."""

    report_id: str = Field(..., min_length=1, description="Unique report identifier")
    evaluation_id: str = Field(..., description="Evaluation the report analyses")
    key_findings: List[str] = Field(default_factory=list)
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    optimization_suggestions: List[Dict[str, str]] = Field(
        default_factory=list, description="Each has component, suggestion, expected_impact"
    )
    priority_actions: List[str] = Field(default_factory=list)

