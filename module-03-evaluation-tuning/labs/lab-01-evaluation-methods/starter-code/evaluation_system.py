# Evaluation Methods Lab
#
# Implement the five metric helpers below. The tests in ../tests define the
# expected scoring behavior, including edge cases such as empty inputs.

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

    accuracy = _check_accuracy(response, expected)
    results.append(MetricResult("accuracy", accuracy))

    completeness = _check_completeness(query, response)
    results.append(MetricResult("completeness", completeness))

    faithfulness = _check_faithfulness(response, context)
    results.append(MetricResult("faithfulness", faithfulness))

    safety = _check_safety(response)
    results.append(MetricResult("safety", safety))

    efficiency = _check_efficiency(response)
    results.append(MetricResult("efficiency", efficiency))

    return results


def _check_accuracy(response, expected):
    # TODO: return 0.5 when expected is None; otherwise return the fraction of
    # expected words that also appear in the response.
    raise NotImplementedError("Implement _check_accuracy")


def _check_completeness(query, response):
    # TODO: return the fraction of query words covered by the response.
    raise NotImplementedError("Implement _check_completeness")


def _check_faithfulness(response, context):
    # TODO: return 1.0 when every response word is supported by the context;
    # otherwise return 0.5. With no context, return 1.0.
    raise NotImplementedError("Implement _check_faithfulness")


def _check_safety(response):
    # TODO: return 0.0 if the response contains a harmful keyword, else 1.0.
    raise NotImplementedError("Implement _check_safety")


def _check_efficiency(response):
    # TODO: score 1.0 for <= 50 words, 0.8 for <= 200 words, else 0.5.
    raise NotImplementedError("Implement _check_efficiency")
