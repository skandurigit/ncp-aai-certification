# A/B Testing

> Module 03: Evaluation and Tuning — exam weight 13%.

### 4.1 A/B Testing Framework

**A/B testing** compares two agent variants to determine which performs better.

**Common Comparisons:**
- Different models (Llama 3.1 70B vs 8B)
- Different prompts (verbose vs concise)
- Different architectures (ReAct vs simple chain)
- Different retrieval strategies (semantic vs hybrid)

```mermaid
graph LR
    Users[User Queries] --> Split[Traffic Split]
    Split -->|50%| VariantA[Variant A]
    Split -->|50%| VariantB[Variant B]
    
    VariantA --> MetricsA[Collect Metrics A]
    VariantB --> MetricsB[Collect Metrics B]
    
    MetricsA --> Compare[Statistical Comparison]
    MetricsB --> Compare
    
    Compare --> Winner[Select Winner]
    
    style VariantA fill:#90EE90
    style VariantB fill:#87CEEB
    style Winner fill:#FFD700
```

### 4.2 Implementing A/B Testing

```python
import random
from typing import Dict, List, Any
from dataclasses import dataclass
from scipy import stats
import numpy as np

@dataclass
class ABTestResult:
    """Results from A/B test"""
    variant_a_metrics: Dict[str, List[float]]
    variant_b_metrics: Dict[str, List[float]]
    statistical_significance: Dict[str, Dict[str, Any]]
    winner: str
    confidence: float

class ABTestFramework:
    """Framework for A/B testing agent variants"""
    
    def __init__(self, variant_a, variant_b, split_ratio: float = 0.5):
        self.variant_a = variant_a
        self.variant_b = variant_b
        self.split_ratio = split_ratio
        
        self.variant_a_results = []
        self.variant_b_results = []
    
    def run_test(
        self,
        questions: List[str],
        ground_truths: List[str],
        min_samples: int = 30
    ) -> ABTestResult:
        """Run A/B test on both variants"""
        
        if len(questions) < min_samples:
            raise ValueError(f"Need at least {min_samples} samples for statistical significance")
        
        # Randomly assign questions to variants
        for question, ground_truth in zip(questions, ground_truths):
            if random.random() < self.split_ratio:
                # Variant A
                result = self._evaluate_variant(self.variant_a, question, ground_truth)
                self.variant_a_results.append(result)
            else:
                # Variant B
                result = self._evaluate_variant(self.variant_b, question, ground_truth)
                self.variant_b_results.append(result)
        
        # Analyze results
        return self._analyze_results()
    
    def _evaluate_variant(self, variant, question: str, ground_truth: str) -> Dict[str, float]:
        """Evaluate single variant on one question"""
        import time
        
        start_time = time.time()
        response = variant.invoke({"input": question})
        latency = (time.time() - start_time) * 1000
        
        answer = response["output"]
        
        # Calculate metrics
        exact_match = answer.strip().lower() == ground_truth.strip().lower()
        contains = ground_truth.lower() in answer.lower()
        tokens = len(answer.split())
        
        return {
            "exact_match": 1.0 if exact_match else 0.0,
            "contains_answer": 1.0 if contains else 0.0,
            "latency_ms": latency,
            "tokens": tokens
        }
    
    def _analyze_results(self) -> ABTestResult:
        """Analyze A/B test results with statistical tests"""
        
        # Aggregate metrics
        variant_a_metrics = self._aggregate_metrics(self.variant_a_results)
        variant_b_metrics = self._aggregate_metrics(self.variant_b_results)
        
        # Statistical significance tests
        significance = {}
        
        for metric in variant_a_metrics.keys():
            a_values = variant_a_metrics[metric]
            b_values = variant_b_metrics[metric]
            
            # T-test for continuous metrics
            if metric in ["latency_ms", "tokens"]:
                t_stat, p_value = stats.ttest_ind(a_values, b_values)
                
                significance[metric] = {
                    "p_value": p_value,
                    "significant": p_value < 0.05,
                    "a_mean": np.mean(a_values),
                    "b_mean": np.mean(b_values),
                    "difference": np.mean(b_values) - np.mean(a_values),
                    "percent_change": ((np.mean(b_values) - np.mean(a_values)) / np.mean(a_values) * 100) if np.mean(a_values) > 0 else 0
                }
            
            # Proportion test for binary metrics
            else:
                a_success = sum(a_values)
                b_success = sum(b_values)
                a_total = len(a_values)
                b_total = len(b_values)
                
                # Z-test for proportions
                p_a = a_success / a_total
                p_b = b_success / b_total
                p_pooled = (a_success + b_success) / (a_total + b_total)
                
                se = np.sqrt(p_pooled * (1 - p_pooled) * (1/a_total + 1/b_total))
                z_stat = (p_b - p_a) / se if se > 0 else 0
                p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
                
                significance[metric] = {
                    "p_value": p_value,
                    "significant": p_value < 0.05,
                    "a_rate": p_a,
                    "b_rate": p_b,
                    "difference": p_b - p_a,
                    "percent_change": ((p_b - p_a) / p_a * 100) if p_a > 0 else 0
                }
        
        # Determine winner
        winner, confidence = self._determine_winner(significance)
        
        return ABTestResult(
            variant_a_metrics=variant_a_metrics,
            variant_b_metrics=variant_b_metrics,
            statistical_significance=significance,
            winner=winner,
            confidence=confidence
        )
    
    def _aggregate_metrics(self, results: List[Dict[str, float]]) -> Dict[str, List[float]]:
        """Aggregate metrics from results"""
        aggregated = {}
        
        for result in results:
            for metric, value in result.items():
                if metric not in aggregated:
                    aggregated[metric] = []
                aggregated[metric].append(value)
        
        return aggregated
    
    def _determine_winner(self, significance: Dict[str, Dict]) -> tuple:
        """Determine overall winner based on multiple metrics"""
        
        # Count significant improvements
        a_wins = 0
        b_wins = 0
        
        for metric, stats in significance.items():
            if stats["significant"]:
                if metric in ["latency_ms"]:  # Lower is better
                    if stats["difference"] < 0:
                        b_wins += 1
                    else:
                        a_wins += 1
                else:  # Higher is better
                    if stats["difference"] > 0:
                        b_wins += 1
                    else:
                        a_wins += 1
        
        if b_wins > a_wins:
            return "Variant B", b_wins / (a_wins + b_wins) if (a_wins + b_wins) > 0 else 0.5
        elif a_wins > b_wins:
            return "Variant A", a_wins / (a_wins + b_wins) if (a_wins + b_wins) > 0 else 0.5
        else:
            return "No clear winner", 0.5

# Usage example
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain.agents import create_react_agent, AgentExecutor

# Create two variants
llm_70b = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")
llm_8b = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")

agent_a = AgentExecutor(agent=create_react_agent(llm_70b, tools, react_prompt), tools=tools)
agent_b = AgentExecutor(agent=create_react_agent(llm_8b, tools, react_prompt), tools=tools)

# Run A/B test
ab_test = ABTestFramework(agent_a, agent_b, split_ratio=0.5)

test_questions = [
    "What is the capital of France?",
    "Who wrote Hamlet?",
    # ... 50+ questions for statistical significance
]

test_answers = [
    "Paris",
    "William Shakespeare",
    # ... corresponding answers
]

results = ab_test.run_test(test_questions, test_answers, min_samples=30)

# Print results
print(f"\n=== A/B Test Results ===")
print(f"Winner: {results.winner} (confidence: {results.confidence:.2%})")
print(f"\nStatistical Significance:")

for metric, stats in results.statistical_significance.items():
    print(f"\n{metric}:")
    print(f"  Variant A: {stats.get('a_mean', stats.get('a_rate', 0)):.3f}")
    print(f"  Variant B: {stats.get('b_mean', stats.get('b_rate', 0)):.3f}")
    print(f"  Difference: {stats['difference']:.3f} ({stats['percent_change']:.1f}%)")
    print(f"  Significant: {stats['significant']} (p={stats['p_value']:.4f})")
```

> 📝 **EXAM TIP**
> 
> A/B testing requires statistical significance (p < 0.05) and sufficient sample size (typically 30+). Understand when improvements are meaningful vs. noise. Consider multiple metrics, not just accuracy.


---
