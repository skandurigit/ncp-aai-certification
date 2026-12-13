# User Feedback

> Module 03: Evaluation and Tuning — exam weight 13%.

### 6.1 Collecting Structured Feedback

**Feedback Types:**

| Type | Format | Use Case | Example |
|------|--------|----------|---------|
| **Binary** | 👍/👎 | Quick satisfaction | Thumbs up/down |
| **Rating** | 1-5 stars | Detailed satisfaction | Star rating |
| **Categorical** | Multiple choice | Issue classification | "Incorrect", "Incomplete", "Irrelevant" |
| **Free-text** | Open-ended | Detailed feedback | Comment box |

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from enum import Enum

class FeedbackType(Enum):
    THUMBS_UP = "thumbs_up"
    THUMBS_DOWN = "thumbs_down"
    RATING = "rating"
    ISSUE = "issue"
    COMMENT = "comment"

class IssueCategory(Enum):
    INCORRECT = "incorrect"
    INCOMPLETE = "incomplete"
    IRRELEVANT = "irrelevant"
    UNSAFE = "unsafe"
    SLOW = "slow"
    OTHER = "other"

@dataclass
class UserFeedback:
    """Structured user feedback"""
    session_id: str
    question: str
    answer: str
    feedback_type: FeedbackType
    rating: Optional[int] = None  # 1-5
    issue_category: Optional[IssueCategory] = None
    comment: Optional[str] = None
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()

class FeedbackCollector:
    """Collect and analyze user feedback"""
    
    def __init__(self):
        self.feedback_data = []
    
    def collect_feedback(
        self,
        session_id: str,
        question: str,
        answer: str,
        feedback_type: FeedbackType,
        rating: Optional[int] = None,
        issue_category: Optional[IssueCategory] = None,
        comment: Optional[str] = None
    ) -> UserFeedback:
        """Collect single feedback instance"""
        
        feedback = UserFeedback(
            session_id=session_id,
            question=question,
            answer=answer,
            feedback_type=feedback_type,
            rating=rating,
            issue_category=issue_category,
            comment=comment
        )
        
        self.feedback_data.append(feedback)
        return feedback
    
    def analyze_feedback(self) -> Dict[str, Any]:
        """Analyze collected feedback"""
        
        if not self.feedback_data:
            return {"error": "No feedback data"}
        
        # Calculate satisfaction metrics
        thumbs_up = sum(1 for f in self.feedback_data if f.feedback_type == FeedbackType.THUMBS_UP)
        thumbs_down = sum(1 for f in self.feedback_data if f.feedback_type == FeedbackType.THUMBS_DOWN)
        total_binary = thumbs_up + thumbs_down
        
        satisfaction_rate = thumbs_up / total_binary if total_binary > 0 else 0
        
        # Calculate average rating
        ratings = [f.rating for f in self.feedback_data if f.rating is not None]
        avg_rating = sum(ratings) / len(ratings) if ratings else 0
        
        # Analyze issues
        issues = [f.issue_category for f in self.feedback_data if f.issue_category is not None]
        issue_counts = {}
        for issue in issues:
            issue_counts[issue.value] = issue_counts.get(issue.value, 0) + 1
        
        # Most common issues
        sorted_issues = sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)
        
        return {
            "total_feedback": len(self.feedback_data),
            "satisfaction_rate": satisfaction_rate,
            "thumbs_up": thumbs_up,
            "thumbs_down": thumbs_down,
            "average_rating": avg_rating,
            "issue_breakdown": issue_counts,
            "top_issues": sorted_issues[:3] if sorted_issues else []
        }
    
    def get_negative_feedback_examples(self, limit: int = 10) -> List[UserFeedback]:
        """Get examples of negative feedback for analysis"""
        
        negative = [
            f for f in self.feedback_data
            if f.feedback_type == FeedbackType.THUMBS_DOWN or
               (f.rating is not None and f.rating <= 2)
        ]
        
        return negative[:limit]

# Usage example
collector = FeedbackCollector()

# Simulate collecting feedback
collector.collect_feedback(
    session_id="sess_001",
    question="What is the capital of France?",
    answer="The capital of France is Paris.",
    feedback_type=FeedbackType.THUMBS_UP,
    rating=5
)

collector.collect_feedback(
    session_id="sess_002",
    question="Who wrote Hamlet?",
    answer="I don't have information about that.",
    feedback_type=FeedbackType.THUMBS_DOWN,
    rating=1,
    issue_category=IssueCategory.INCORRECT,
    comment="The answer is obviously William Shakespeare"
)

# Analyze
analysis = collector.analyze_feedback()
print("\n=== Feedback Analysis ===")
print(f"Total Feedback: {analysis['total_feedback']}")
print(f"Satisfaction Rate: {analysis['satisfaction_rate']:.1%}")
print(f"Average Rating: {analysis['average_rating']:.1f}/5")
print(f"\nTop Issues:")
for issue, count in analysis['top_issues']:
    print(f"  {issue}: {count}")

# Get negative examples for improvement
negative_examples = collector.get_negative_feedback_examples()
print(f"\n=== Negative Feedback Examples ===")
for feedback in negative_examples:
    print(f"\nQuestion: {feedback.question}")
    print(f"Answer: {feedback.answer}")
    print(f"Issue: {feedback.issue_category.value if feedback.issue_category else 'N/A'}")
    print(f"Comment: {feedback.comment or 'N/A'}")
```

### 6.2 Integrating Feedback into Evaluation

```python
class FeedbackAugmentedEvaluator:
    """Evaluator that incorporates user feedback"""
    
    def __init__(self, agent, feedback_collector):
        self.agent = agent
        self.feedback_collector = feedback_collector
    
    def evaluate_with_feedback(
        self,
        questions: List[str],
        ground_truths: List[str]
    ) -> Dict[str, Any]:
        """Evaluate agent and collect user feedback"""
        
        results = []
        
        for question, ground_truth in zip(questions, ground_truths):
            # Get agent response
            response = self.agent.invoke({"input": question})
            answer = response["output"]
            
            # Simulate user feedback (in production, this comes from real users)
            feedback = self._simulate_user_feedback(answer, ground_truth)
            
            # Collect feedback
            self.feedback_collector.collect_feedback(
                session_id=f"eval_{len(results)}",
                question=question,
                answer=answer,
                feedback_type=feedback["type"],
                rating=feedback.get("rating"),
                issue_category=feedback.get("issue")
            )
            
            results.append({
                "question": question,
                "answer": answer,
                "ground_truth": ground_truth,
                "feedback": feedback
            })
        
        # Combine automated metrics with user feedback
        feedback_analysis = self.feedback_collector.analyze_feedback()
        
        return {
            "automated_metrics": self._calculate_automated_metrics(results),
            "user_feedback": feedback_analysis,
            "combined_score": self._calculate_combined_score(results, feedback_analysis)
        }
    
    def _simulate_user_feedback(self, answer: str, ground_truth: str) -> Dict[str, Any]:
        """Simulate user feedback (for testing)"""
        # In production, this would be actual user input
        
        if ground_truth.lower() in answer.lower():
            return {
                "type": FeedbackType.THUMBS_UP,
                "rating": 5
            }
        else:
            return {
                "type": FeedbackType.THUMBS_DOWN,
                "rating": 2,
                "issue": IssueCategory.INCORRECT
            }
    
    def _calculate_automated_metrics(self, results: List[Dict]) -> Dict[str, float]:
        """Calculate automated metrics"""
        exact_matches = sum(
            1 for r in results
            if r["answer"].strip().lower() == r["ground_truth"].strip().lower()
        )
        
        return {
            "exact_match": exact_matches / len(results) if results else 0
        }
    
    def _calculate_combined_score(
        self,
        results: List[Dict],
        feedback_analysis: Dict[str, Any]
    ) -> float:
        """Combine automated metrics with user feedback"""
        
        # Weight automated metrics and user feedback
        automated_weight = 0.4
        feedback_weight = 0.6
        
        automated_score = self._calculate_automated_metrics(results)["exact_match"]
        feedback_score = feedback_analysis["satisfaction_rate"]
        
        combined = (automated_weight * automated_score + 
                   feedback_weight * feedback_score)
        
        return combined
```

> 📝 **EXAM TIP**
> 
> User feedback is critical for production agents. Understand how to collect structured feedback (binary, ratings, categories) and integrate it with automated metrics. Real-world agent quality combines automated evaluation with human judgment.


---
