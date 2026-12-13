"""
Capstone Project Specification for RAG Evaluation Course.

This module defines the requirements, evaluation rubric, and domain selection
guidance for the course capstone project.

The capstone requires students to build and evaluate a complete RAG system
for a custom domain, demonstrating mastery of all course concepts.
"""

import json
from pathlib import Path
from typing import Dict
from src.models.assessment import (
    Assessment,
    AssessmentType,
    Question,
    QuestionType,
    Difficulty,
    EvaluationRubric
)


# Capstone Project Specification
CAPSTONE_PROJECT_SPEC = json.loads(
    Path(__file__).with_name("capstone_spec.json").read_text(encoding="utf-8")
)


def create_capstone_assessment() -> Assessment:
    """
    Create the capstone project assessment object.
    
    Returns:
        Assessment object for the capstone project
    """
    # Create evaluation rubric
    rubric = EvaluationRubric(
        rubric_id=CAPSTONE_PROJECT_SPEC["evaluation_rubric"]["rubric_id"],
        criteria=CAPSTONE_PROJECT_SPEC["evaluation_rubric"]["criteria"],
        total_points=CAPSTONE_PROJECT_SPEC["evaluation_rubric"]["total_points"],
        passing_score=CAPSTONE_PROJECT_SPEC["evaluation_rubric"]["passing_score"]
    )
    
    # Create project requirements as "questions" (deliverables)
    questions = []
    for req_id, req_data in CAPSTONE_PROJECT_SPEC["requirements"].items():
        question = Question(
            question_id=req_id,
            question_text=f"{req_data['title']}: {req_data['description']}",
            question_type=QuestionType.OPEN_ENDED,
            options=None,
            correct_answer=None,
            explanation="\n".join([f"- {d}" for d in req_data["deliverables"]]),
            exam_domain="Evaluation and Tuning",
            difficulty=Difficulty.ADVANCED,
            points=req_data["points"]
        )
        questions.append(question)
    
    # Create assessment
    assessment = Assessment(
        assessment_id="capstone_project",
        assessment_type=AssessmentType.CAPSTONE,
        module_number=None,  # Capstone spans all modules
        title=CAPSTONE_PROJECT_SPEC["title"],
        description=CAPSTONE_PROJECT_SPEC["description"],
        questions=questions,
        rubric=rubric,
        time_limit_minutes=None  # No time limit for capstone
    )
    
    return assessment


def get_domain_guidance(domain: str) -> Dict:
    """
    Get domain-specific guidance for capstone project.
    
    Args:
        domain: Domain name (e.g., "Healthcare", "Finance")
        
    Returns:
        Dictionary with domain-specific guidance
    """
    for domain_info in CAPSTONE_PROJECT_SPEC["domain_selection_guidance"]["recommended_domains"]:
        if domain_info["domain"].lower() == domain.lower():
            return domain_info
    
    return {
        "domain": domain,
        "description": "Custom domain",
        "considerations": ["Define domain-specific requirements"],
        "example_use_cases": ["Define your use case"]
    }


def get_evaluation_criteria() -> Dict:
    """
    Get detailed evaluation criteria for capstone project.
    
    Returns:
        Dictionary with evaluation criteria and rubric
    """
    return CAPSTONE_PROJECT_SPEC["evaluation_rubric"]


def get_submission_requirements() -> Dict:
    """
    Get submission requirements for capstone project.
    
    Returns:
        Dictionary with submission format and requirements
    """
    return CAPSTONE_PROJECT_SPEC["submission_requirements"]


# Example usage
if __name__ == "__main__":
    # Create capstone assessment
    capstone = create_capstone_assessment()
    
    print(f"Capstone Project: {capstone.title}")
    print(f"Total Points: {capstone.rubric.total_points}")
    print(f"Passing Score: {capstone.rubric.passing_score}")
    print(f"\nRequirements ({len(capstone.questions)} deliverables):")
    
    for question in capstone.questions:
        print(f"\n{question.question_text}")
        print(f"Points: {question.points}")
        print(f"Deliverables:\n{question.explanation}")
    
    print("\n" + "="*80)
    print("Domain Selection Guidance:")
    print("="*80)
    
    for domain_info in CAPSTONE_PROJECT_SPEC["domain_selection_guidance"]["recommended_domains"]:
        print(f"\n{domain_info['domain']}: {domain_info['description']}")
        print(f"Example use cases: {', '.join(domain_info['example_use_cases'][:2])}")
