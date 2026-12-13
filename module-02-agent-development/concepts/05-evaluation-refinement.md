# Evaluation and Refinement

> Module 02: Agent Development — exam weight 15%.

### 6.1 Agent Performance Metrics

**Key Metrics for Agent Evaluation:**

| Metric | Description | Target | Measurement |
|--------|-------------|--------|-------------|
| **Task Success Rate** | % of tasks completed successfully | >90% | Successful completions / Total attempts |
| **Average Response Time** | Mean time to generate response | <2s | Σ(response times) / count |
| **Tool Call Accuracy** | % of correct tool selections | >95% | Correct calls / Total calls |
| **Error Rate** | % of requests resulting in errors | <5% | Errors / Total requests |
| **User Satisfaction** | User rating of responses | >4/5 | Average user rating |
| **Cost per Request** | Average cost per interaction | <$0.01 | Total cost / Total requests |

**Implementing Metrics Collection:**

```python
import time
from datetime import datetime
from typing import Dict, Any, List
import json

class AgentMetrics:
    """Collect and analyze agent performance metrics"""
    
    def __init__(self):
        self.metrics = []
    
    def record_interaction(
        self,
        query: str,
        response: str,
        success: bool,
        response_time: float,
        tools_used: List[str],
        error: Optional[str] = None,
        cost: float = 0.0
    ):
        """Record a single interaction"""
        self.metrics.append({
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "response": response,
            "success": success,
            "response_time": response_time,
            "tools_used": tools_used,
            "error": error,
            "cost": cost
        })
    
    def get_summary(self) -> Dict[str, Any]:
        """Get summary statistics"""
        if not self.metrics:
            return {}
        
        total = len(self.metrics)
        successful = sum(1 for m in self.metrics if m["success"])
        
        return {
            "total_interactions": total,
            "success_rate": successful / total * 100,
            "average_response_time": sum(m["response_time"] for m in self.metrics) / total,
            "error_rate": (total - successful) / total * 100,
            "total_cost": sum(m["cost"] for m in self.metrics),
            "average_cost": sum(m["cost"] for m in self.metrics) / total,
            "most_used_tools": self._get_tool_usage()
        }
    
    def _get_tool_usage(self) -> Dict[str, int]:
        """Get tool usage statistics"""
        tool_counts = {}
        for metric in self.metrics:
            for tool in metric["tools_used"]:
                tool_counts[tool] = tool_counts.get(tool, 0) + 1
        return dict(sorted(tool_counts.items(), key=lambda x: x[1], reverse=True))

# Usage with agent
class MonitoredAgent:
    """Agent with built-in metrics collection"""
    
    def __init__(self, agent_executor):
        self.agent_executor = agent_executor
        self.metrics = AgentMetrics()
    
    def invoke(self, query: str) -> str:
        """Invoke agent and collect metrics"""
        start_time = time.time()
        tools_used = []
        error = None
        success = False
        response = ""
        
        try:
            result = self.agent_executor.invoke({"input": query})
            response = result["output"]
            success = True
            
            # Extract tools used
            if "intermediate_steps" in result:
                tools_used = [step[0].tool for step in result["intermediate_steps"]]
            
        except Exception as e:
            error = str(e)
            response = "An error occurred"
        
        finally:
            response_time = time.time() - start_time
            
            # Estimate cost (example: $0.002 per 1K tokens)
            estimated_tokens = len(query.split()) + len(response.split())
            cost = (estimated_tokens / 1000) * 0.002
            
            # Record metrics
            self.metrics.record_interaction(
                query=query,
                response=response,
                success=success,
                response_time=response_time,
                tools_used=tools_used,
                error=error,
                cost=cost
            )
        
        return response
    
    def get_performance_report(self) -> str:
        """Generate performance report"""
        summary = self.metrics.get_summary()
        
        report = f"""
Agent Performance Report
========================

Total Interactions: {summary['total_interactions']}
Success Rate: {summary['success_rate']:.2f}%
Error Rate: {summary['error_rate']:.2f}%
Average Response Time: {summary['average_response_time']:.3f}s
Total Cost: ${summary['total_cost']:.4f}
Average Cost per Request: ${summary['average_cost']:.6f}

Most Used Tools:
"""
        for tool, count in summary['most_used_tools'].items():
            report += f"  - {tool}: {count} times\n"
        
        return report

# Usage
monitored_agent = MonitoredAgent(agent_executor)

# Run multiple queries
queries = [
    "What's the weather in Tokyo?",
    "Calculate 15% of 250",
    "Search for recent AI news"
]

for query in queries:
    response = monitored_agent.invoke(query)
    print(f"Q: {query}\nA: {response}\n")

# Get performance report
print(monitored_agent.get_performance_report())
```

### 6.2 A/B Testing for Agents

**Compare different agent configurations:**

```python
import random
from typing import Dict, List

class ABTestingFramework:
    """Framework for A/B testing agent configurations"""
    
    def __init__(self, variant_a, variant_b, split_ratio=0.5):
        self.variant_a = variant_a
        self.variant_b = variant_b
        self.split_ratio = split_ratio
        self.results_a = []
        self.results_b = []
    
    def route_request(self, query: str) -> tuple:
        """Route request to variant A or B"""
        if random.random() < self.split_ratio:
            variant = "A"
            response = self.variant_a.invoke(query)
            self.results_a.append({
                "query": query,
                "response": response,
                "variant": "A"
            })
        else:
            variant = "B"
            response = self.variant_b.invoke(query)
            self.results_b.append({
                "query": query,
                "response": response,
                "variant": "B"
            })
        
        return variant, response
    
    def collect_feedback(self, variant: str, rating: int):
        """Collect user feedback"""
        if variant == "A":
            self.results_a[-1]["rating"] = rating
        else:
            self.results_b[-1]["rating"] = rating
    
    def analyze_results(self) -> Dict[str, Any]:
        """Analyze A/B test results"""
        avg_rating_a = sum(r.get("rating", 0) for r in self.results_a) / len(self.results_a) if self.results_a else 0
        avg_rating_b = sum(r.get("rating", 0) for r in self.results_b) / len(self.results_b) if self.results_b else 0
        
        return {
            "variant_a": {
                "count": len(self.results_a),
                "average_rating": avg_rating_a
            },
            "variant_b": {
                "count": len(self.results_b),
                "average_rating": avg_rating_b
            },
            "winner": "A" if avg_rating_a > avg_rating_b else "B",
            "improvement": abs(avg_rating_a - avg_rating_b) / min(avg_rating_a, avg_rating_b) * 100
        }

# Example: Test different prompt strategies
variant_a = MonitoredAgent(agent_executor_detailed)  # Detailed prompts
variant_b = MonitoredAgent(agent_executor_concise)   # Concise prompts

ab_test = ABTestingFramework(variant_a, variant_b)

# Run test
for query in test_queries:
    variant, response = ab_test.route_request(query)
    print(f"Variant {variant}: {response}")
    
    # Simulate user feedback
    rating = random.randint(3, 5)  # In production, get real user ratings
    ab_test.collect_feedback(variant, rating)

# Analyze results
results = ab_test.analyze_results()
print(f"Winner: Variant {results['winner']}")
print(f"Improvement: {results['improvement']:.2f}%")
```

### 6.3 Iterative Refinement Process

**Continuous improvement workflow:**

```python
class AgentRefinementPipeline:
    """Pipeline for iterative agent refinement"""
    
    def __init__(self, agent, test_cases):
        self.agent = agent
        self.test_cases = test_cases
        self.refinement_history = []
    
    def evaluate_current_version(self) -> Dict[str, Any]:
        """Evaluate current agent version"""
        results = []
        
        for test_case in self.test_cases:
            response = self.agent.invoke(test_case["query"])
            
            # Evaluate response quality
            score = self._evaluate_response(
                response,
                test_case["expected_behavior"]
            )
            
            results.append({
                "query": test_case["query"],
                "response": response,
                "score": score,
                "passed": score >= test_case["threshold"]
            })
        
        avg_score = sum(r["score"] for r in results) / len(results)
        pass_rate = sum(1 for r in results if r["passed"]) / len(results) * 100
        
        return {
            "average_score": avg_score,
            "pass_rate": pass_rate,
            "results": results
        }
    
    def _evaluate_response(self, response: str, expected: str) -> float:
        """Evaluate response quality (0-1 score)"""
        # In production, use LLM-based evaluation or human review
        # Simple example: check if key terms are present
        key_terms = expected.lower().split()
        response_lower = response.lower()
        
        matches = sum(1 for term in key_terms if term in response_lower)
        return matches / len(key_terms)
    
    def identify_failure_patterns(self, evaluation: Dict) -> List[str]:
        """Identify common failure patterns"""
        failures = [r for r in evaluation["results"] if not r["passed"]]
        
        patterns = []
        
        # Analyze failures
        if len(failures) > len(evaluation["results"]) * 0.3:
            patterns.append("High failure rate - review prompt template")
        
        # Check for specific failure types
        tool_failures = [f for f in failures if "tool" in f["query"].lower()]
        if tool_failures:
            patterns.append(f"Tool usage issues in {len(tool_failures)} cases")
        
        return patterns
    
    def suggest_improvements(self, patterns: List[str]) -> List[str]:
        """Suggest improvements based on patterns"""
        suggestions = []
        
        for pattern in patterns:
            if "prompt template" in pattern:
                suggestions.append("Refine prompt template with more specific instructions")
            elif "tool usage" in pattern:
                suggestions.append("Improve tool descriptions and examples")
            elif "timeout" in pattern:
                suggestions.append("Optimize for latency or increase timeout")
        
        return suggestions
    
    def run_refinement_cycle(self):
        """Run one refinement cycle"""
        print("=== Refinement Cycle ===\n")
        
        # Step 1: Evaluate
        print("Step 1: Evaluating current version...")
        evaluation = self.evaluate_current_version()
        print(f"Average Score: {evaluation['average_score']:.2f}")
        print(f"Pass Rate: {evaluation['pass_rate']:.1f}%\n")
        
        # Step 2: Identify patterns
        print("Step 2: Identifying failure patterns...")
        patterns = self.identify_failure_patterns(evaluation)
        for pattern in patterns:
            print(f"  - {pattern}")
        print()
        
        # Step 3: Suggest improvements
        print("Step 3: Suggesting improvements...")
        suggestions = self.suggest_improvements(patterns)
        for suggestion in suggestions:
            print(f"  - {suggestion}")
        print()
        
        # Record history
        self.refinement_history.append({
            "evaluation": evaluation,
            "patterns": patterns,
            "suggestions": suggestions
        })
        
        return suggestions

# Usage
test_cases = [
    {
        "query": "What's the weather in Tokyo?",
        "expected_behavior": "weather tokyo temperature",
        "threshold": 0.7
    },
    {
        "query": "Calculate 15% of 250",
        "expected_behavior": "calculate 15 250 37.5",
        "threshold": 0.8
    }
]

pipeline = AgentRefinementPipeline(monitored_agent, test_cases)

# Run multiple refinement cycles
for cycle in range(3):
    print(f"\n{'='*50}")
    print(f"CYCLE {cycle + 1}")
    print(f"{'='*50}\n")
    
    suggestions = pipeline.run_refinement_cycle()
    
    # In production: implement suggestions and update agent
    # agent = apply_improvements(agent, suggestions)
```

> 📝 **EXAM TIP**
> 
> Evaluation and refinement is critical for production agents. Understand key metrics (success rate, latency, cost), A/B testing methodology, and iterative improvement processes.


---
