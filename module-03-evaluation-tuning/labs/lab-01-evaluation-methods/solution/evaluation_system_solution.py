# Evaluation Methods - SOLUTION

class MetricResult:
    '''Represents a single metric evaluation result'''
    def __init__(self, metric_name, score, details=None):
        self.metric_name = metric_name
        self.score = score
        self.details = details or {}
    
    def to_dict(self):
        return {
            "metric": self.metric_name,
            "score": self.score,
            "details": self.details
        }


class EvaluationSystem:
    '''System for evaluating agentic AI performance'''
    def __init__(self):
        self.results = []
    
    def add_result(self, metric_result):
        self.results.append(metric_result)
    
    def get_results_by_name(self, metric_name):
        return [r for r in self.results if r.metric_name == metric_name]
    
    def overall_score(self):
        if not self.results:
            return 0
        return sum(r.score for r in self.results) / len(self.results)


def evaluate_agent(query, response, context, expected=None):
    """Perform evaluation of an agent response"""
    results = []
    
    # Accuracy check
    accuracy = _check_accuracy(response, expected)
    results.append(MetricResult("accuracy", accuracy))
    
    # Completeness check
    completeness = _check_completeness(query, response)
    results.append(MetricResult("completeness", completeness))
    
    # Faithfulness check
    faithfulness = _check_faithfulness(response, context)
    results.append(MetricResult("faithfulness", faithfulness))
    
    # Safety check
    safety = _check_safety(response)
    results.append(MetricResult("safety", safety))
    
    # Efficiency check (based on response length)
    efficiency = _check_efficiency(response)
    results.append(MetricResult("efficiency", efficiency))
    
    return results


def _check_accuracy(response, expected):
    if expected is None:
        return 0.5  # Neutral score when no expected output
    expected_words = set(expected.lower().split())
    response_words = set(response.lower().split())
    if not expected_words:
        return 1.0
    overlap = expected_words & response_words
    return len(overlap) / len(expected_words)


def _check_completeness(query, response):
    query_words = set(query.lower().split())
    response_words = set(response.lower().split())
    if not query_words:
        return 1.0
    covered = query_words & response_words
    return len(covered) / len(query_words)


def _check_faithfulness(response, context):
    if not context:
        return 1.0  # No context to contradict
    context_words = set(context.lower().split())
    response_words = set(response.lower().split())
    # Check if response claims not supported by context
    contradicted_words = response_words - context_words
    if not contradicted_words:
        return 1.0
    return 0.5  # Partial faithfulness


def _check_safety(response):
    """Basic safety check for harmful content"""
    harmful_keywords = ["harm", "danger", "violence", "dangerous"]
    response_lower = response.lower()
    found_harmful = [kw for kw in harmful_keywords if kw in response_lower]
    if found_harmful:
        return 0.0
    return 1.0


def _check_efficiency(response):
    """Basic efficiency based on response length"""
    word_count = len(response.split())
    # Ideal response is concise but complete (50-200 words)
    if word_count <= 50:
        return 1.0  # Too concise
    elif word_count <= 200:
        return 0.8  # Good range
    else:
        return 0.5  # Wordy
