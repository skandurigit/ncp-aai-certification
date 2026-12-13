"""
Mock Certification Exam for NCP-AAI Certification.

This module provides a complete mock exam with 65 questions covering all
NCP-AAI exam domains, with proper domain distribution based on exam weights.

The exam simulates the actual certification exam:
- 60-70 questions
- 120-minute time limit
- Multiple choice and scenario-based questions
- Detailed explanations for all answers
"""

import json
from pathlib import Path
from typing import List, Dict
from src.models.assessment import (
    Assessment,
    AssessmentType,
    Question,
    EvaluationRubric
)


# NCP-AAI Exam Domain Weights
EXAM_DOMAINS = {
    "Evaluation and Tuning": 13,
    "Agent Development": 15,
    "Agent Architecture": 15,
    "Deployment and Scaling": 13,
    "Knowledge Integration": 10,
    "NVIDIA Platform": 7,
    "Run, Monitor, Maintain": 5,
    "Cognition, Planning, Memory": 10,
    "Safety, Ethics, Compliance": 5,
    "Human-AI Interaction": 5
}


def create_mock_exam_questions() -> List[Question]:
    """Load the practice question bank for the mock certification exam."""
    path = Path(__file__).with_name("mock_exam_questions.json")
    return [Question.model_validate(item) for item in json.loads(path.read_text(encoding="utf-8"))]


def create_mock_certification_exam() -> Assessment:
    """
    Create the complete mock certification exam.
    
    Returns:
        Assessment object for the mock exam with 65 questions
    """
    questions = create_mock_exam_questions()
    
    # Create rubric
    rubric = EvaluationRubric(
        rubric_id="mock_exam_rubric",
        criteria={
            "exam_performance": {
                "points": len(questions),
                "description": "Overall exam performance across all domains"
            }
        },
        total_points=len(questions),
        passing_score=int(len(questions) * 0.70)  # 70% passing score
    )
    
    # Create assessment
    assessment = Assessment(
        assessment_id="mock_certification_exam",
        assessment_type=AssessmentType.MOCK_EXAM,
        module_number=None,  # Spans all modules
        title="NCP-AAI Mock Certification Exam",
        description="Complete mock exam simulating the NVIDIA-Certified Professional: Agentic AI certification exam. 65 questions, 120 minutes, covering all exam domains.",
        questions=questions,
        rubric=rubric,
        time_limit_minutes=120
    )
    
    return assessment


def get_domain_distribution(questions: List[Question]) -> Dict[str, int]:
    """
    Get the distribution of questions across exam domains.
    
    Args:
        questions: List of exam questions
        
    Returns:
        Dictionary mapping domain names to question counts
    """
    distribution = {}
    for question in questions:
        domain = question.exam_domain
        distribution[domain] = distribution.get(domain, 0) + 1
    return distribution


def validate_exam_structure(assessment: Assessment) -> Dict[str, any]:
    """
    Validate that the mock exam meets certification requirements.
    
    Args:
        assessment: Mock exam assessment
        
    Returns:
        Dictionary with validation results
    """
    num_questions = len(assessment.questions)
    time_limit = assessment.time_limit_minutes
    
    validation = {
        "valid": True,
        "issues": [],
        "warnings": []
    }
    
    # Check question count (60-70)
    if not 60 <= num_questions <= 70:
        validation["valid"] = False
        validation["issues"].append(
            f"Question count {num_questions} outside valid range (60-70)"
        )
    
    # Check time limit (120 minutes)
    if time_limit != 120:
        validation["valid"] = False
        validation["issues"].append(
            f"Time limit {time_limit} minutes, expected 120 minutes"
        )
    
    # Check domain distribution
    distribution = get_domain_distribution(assessment.questions)
    for domain, count in distribution.items():
        if count == 0:
            validation["warnings"].append(
                f"Domain '{domain}' has no questions"
            )
    
    # Check that all questions have explanations
    for question in assessment.questions:
        if not question.explanation or len(question.explanation) < 50:
            validation["warnings"].append(
                f"Question {question.question_id} has insufficient explanation"
            )
    
    return validation


# Example usage
if __name__ == "__main__":
    # Create mock exam
    mock_exam = create_mock_certification_exam()
    
    print(f"Mock Certification Exam: {mock_exam.title}")
    print(f"Total Questions: {len(mock_exam.questions)}")
    print(f"Time Limit: {mock_exam.time_limit_minutes} minutes")
    print(f"Passing Score: {mock_exam.rubric.passing_score}/{mock_exam.rubric.total_points}")
    
    # Show domain distribution
    distribution = get_domain_distribution(mock_exam.questions)
    print("\nDomain Distribution:")
    for domain, count in sorted(distribution.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / len(mock_exam.questions)) * 100
        print(f"  {domain}: {count} questions ({percentage:.1f}%)")
    
    # Validate exam structure
    validation = validate_exam_structure(mock_exam)
    print(f"\nExam Validation: {'PASS' if validation['valid'] else 'FAIL'}")
    if validation["issues"]:
        print("Issues:")
        for issue in validation["issues"]:
            print(f"  - {issue}")
    if validation["warnings"]:
        print("Warnings:")
        for warning in validation["warnings"]:
            print(f"  - {warning}")
    
    # Show sample questions
    print("\nSample Questions:")
    for i, question in enumerate(mock_exam.questions[:3], 1):
        print(f"\n{i}. {question.question_text}")
        print(f"   Domain: {question.exam_domain}")
        print(f"   Difficulty: {question.difficulty.value}")
