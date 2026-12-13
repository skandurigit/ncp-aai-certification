# Evaluation Pipelines

> Module 03: Evaluation and Tuning — exam weight 13%.

### 3.1 Evaluation Pipeline Architecture

```mermaid
graph TB
    TestSet[Test Dataset] --> Agent[Agent System]
    Agent --> Predictions[Generated Responses]
    
    Predictions --> Retrieval[Retrieval Metrics]
    Predictions --> Generation[Generation Metrics]
    Predictions --> RAG[RAG Metrics]
    Predictions --> Performance[Performance Metrics]
    
    Retrieval --> Aggregation[Aggregate Results]
    Generation --> Aggregation
    RAG --> Aggregation
    Performance --> Aggregation
    
    Aggregation --> Report[Evaluation Report]
    Report --> Analysis[Analysis & Insights]
    
    style TestSet fill:#90EE90
    style Agent fill:#87CEEB
    style Report fill:#FFD700
```

### 3.2 Implementing an Evaluation Pipeline

```python
from typing import List, Dict, Any
from dataclasses import dataclass
import time
import json
from datetime import datetime

@dataclass
class EvaluationResult:
    """Single evaluation result"""
    question: str
    answer: str
    contexts: List[str]
    ground_truth: str
    metrics: Dict[str, float]
    latency_ms: float
    tokens_used: int
    timestamp: str

class AgentEvaluationPipeline:
    """Comprehensive evaluation pipeline for RAG agents"""
    
    def __init__(self, agent, metrics_config: Dict[str, bool]):
        self.agent = agent
        self.metrics_config = metrics_config
        self.results = []
    
    def evaluate_single(
        self,
        question: str,
        ground_truth: str,
        contexts: List[str] = None
    ) -> EvaluationResult:
        """Evaluate agent on a single question"""
        
        # Measure latency
        start_time = time.time()
        
        # Get agent response
        response = self.agent.invoke({"input": question})
        answer = response["output"]
        
        latency_ms = (time.time() - start_time) * 1000
        
        # Extract contexts if not provided
        if contexts is None and "intermediate_steps" in response:
            contexts = self._extract_contexts(response["intermediate_steps"])
        
        # Calculate metrics
        metrics = {}
        
        if self.metrics_config.get("retrieval", True):
            metrics.update(self._calculate_retrieval_metrics(contexts, ground_truth))
        
        if self.metrics_config.get("generation", True):
            metrics.update(self._calculate_generation_metrics(answer, ground_truth))
        
        if self.metrics_config.get("rag", True):
            metrics.update(self._calculate_rag_metrics(question, answer, contexts, ground_truth))
        
        # Count tokens (approximate)
        tokens_used = len(answer.split()) + len(question.split())
        
        return EvaluationResult(
            question=question,
            answer=answer,
            contexts=contexts or [],
            ground_truth=ground_truth,
            metrics=metrics,
            latency_ms=latency_ms,
            tokens_used=tokens_used,
            timestamp=datetime.now().isoformat()
        )
    
    def evaluate_dataset(
        self,
        questions: List[str],
        ground_truths: List[str],
        contexts_list: List[List[str]] = None
    ) -> Dict[str, Any]:
        """Evaluate agent on entire dataset"""
        
        if contexts_list is None:
            contexts_list = [None] * len(questions)
        
        self.results = []
        
        for i, (question, ground_truth, contexts) in enumerate(
            zip(questions, ground_truths, contexts_list)
        ):
            print(f"Evaluating {i+1}/{len(questions)}: {question[:50]}...")
            
            try:
                result = self.evaluate_single(question, ground_truth, contexts)
                self.results.append(result)
            except Exception as e:
                print(f"Error evaluating question {i+1}: {str(e)}")
                continue
        
        # Aggregate results
        return self._aggregate_results()
    
    def _calculate_retrieval_metrics(self, contexts: List[str], ground_truth: str) -> Dict[str, float]:
        """Calculate retrieval metrics"""
        if not contexts:
            return {"context_recall": 0.0}
        
        # Simple context recall: does any context contain ground truth?
        recall = any(ground_truth.lower() in ctx.lower() for ctx in contexts)
        
        return {
            "context_recall": 1.0 if recall else 0.0,
            "num_contexts": len(contexts)
        }
    
    def _calculate_generation_metrics(self, answer: str, ground_truth: str) -> Dict[str, float]:
        """Calculate generation metrics"""
        # Exact match
        exact_match = answer.strip().lower() == ground_truth.strip().lower()
        
        # Contains ground truth
        contains = ground_truth.lower() in answer.lower()
        
        # BLEU score
        bleu = calculate_bleu(ground_truth, answer)
        
        return {
            "exact_match": 1.0 if exact_match else 0.0,
            "contains_answer": 1.0 if contains else 0.0,
            "bleu": bleu
        }
    
    def _calculate_rag_metrics(
        self,
        question: str,
        answer: str,
        contexts: List[str],
        ground_truth: str
    ) -> Dict[str, float]:
        """Calculate RAG-specific metrics"""
        # Faithfulness: is answer supported by contexts?
        faithfulness = self._check_faithfulness(answer, contexts)
        
        # Answer relevance: does answer address question?
        relevance = self._check_relevance(question, answer)
        
        return {
            "faithfulness": faithfulness,
            "answer_relevance": relevance
        }
    
    def _check_faithfulness(self, answer: str, contexts: List[str]) -> float:
        """Check if answer is grounded in contexts"""
        if not contexts:
            return 0.0
        
        # Simple heuristic: check if answer phrases appear in contexts
        answer_phrases = answer.split('. ')
        supported = sum(
            any(phrase.lower() in ctx.lower() for ctx in contexts)
            for phrase in answer_phrases
        )
        
        return supported / len(answer_phrases) if answer_phrases else 0.0
    
    def _check_relevance(self, question: str, answer: str) -> float:
        """Check if answer is relevant to question"""
        # Simple heuristic: check for keyword overlap
        question_words = set(question.lower().split())
        answer_words = set(answer.lower().split())
        
        overlap = len(question_words & answer_words)
        return min(overlap / len(question_words), 1.0) if question_words else 0.0
    
    def _extract_contexts(self, intermediate_steps: List) -> List[str]:
        """Extract contexts from agent intermediate steps"""
        contexts = []
        for step in intermediate_steps:
            if isinstance(step, tuple) and len(step) > 1:
                observation = step[1]
                if isinstance(observation, str):
                    contexts.append(observation)
        return contexts
    
    def _aggregate_results(self) -> Dict[str, Any]:
        """Aggregate evaluation results"""
        if not self.results:
            return {"error": "No results to aggregate"}
        
        # Aggregate metrics
        all_metrics = {}
        for result in self.results:
            for metric, value in result.metrics.items():
                if metric not in all_metrics:
                    all_metrics[metric] = []
                all_metrics[metric].append(value)
        
        aggregated = {
            metric: {
                "mean": sum(values) / len(values),
                "min": min(values),
                "max": max(values)
            }
            for metric, values in all_metrics.items()
        }
        
        # Aggregate performance
        latencies = [r.latency_ms for r in self.results]
        tokens = [r.tokens_used for r in self.results]
        
        aggregated["performance"] = {
            "latency_ms": {
                "mean": sum(latencies) / len(latencies),
                "p50": sorted(latencies)[len(latencies) // 2],
                "p95": sorted(latencies)[int(len(latencies) * 0.95)],
                "p99": sorted(latencies)[int(len(latencies) * 0.99)]
            },
            "tokens_per_response": {
                "mean": sum(tokens) / len(tokens),
                "total": sum(tokens)
            }
        }
        
        aggregated["summary"] = {
            "total_questions": len(self.results),
            "timestamp": datetime.now().isoformat()
        }
        
        return aggregated
    
    def save_results(self, filepath: str):
        """Save evaluation results to file"""
        output = {
            "results": [
                {
                    "question": r.question,
                    "answer": r.answer,
                    "ground_truth": r.ground_truth,
                    "metrics": r.metrics,
                    "latency_ms": r.latency_ms,
                    "tokens_used": r.tokens_used
                }
                for r in self.results
            ],
            "aggregated": self._aggregate_results()
        }
        
        with open(filepath, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"Results saved to {filepath}")

# Usage example
from langchain.agents import create_react_agent, AgentExecutor
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Create agent
llm = ChatNVIDIA(model="meta/llama-3.1-70b-instruct")
agent = create_react_agent(llm, tools, react_prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools)

# Create evaluation pipeline
pipeline = AgentEvaluationPipeline(
    agent=agent_executor,
    metrics_config={
        "retrieval": True,
        "generation": True,
        "rag": True
    }
)

# Evaluate
test_questions = [
    "What is the capital of France?",
    "Who wrote Romeo and Juliet?",
    "What is the speed of light?"
]

test_answers = [
    "Paris",
    "William Shakespeare",
    "299,792,458 meters per second"
]

results = pipeline.evaluate_dataset(test_questions, test_answers)

# Print summary
print("\n=== Evaluation Summary ===")
print(f"Total Questions: {results['summary']['total_questions']}")
print(f"\nMetrics:")
for metric, stats in results.items():
    if metric not in ["performance", "summary"]:
        print(f"  {metric}: {stats['mean']:.3f} (min: {stats['min']:.3f}, max: {stats['max']:.3f})")

print(f"\nPerformance:")
print(f"  Mean Latency: {results['performance']['latency_ms']['mean']:.1f}ms")
print(f"  P95 Latency: {results['performance']['latency_ms']['p95']:.1f}ms")
print(f"  Tokens/Response: {results['performance']['tokens_per_response']['mean']:.1f}")

# Save results
pipeline.save_results("evaluation_results.json")
```

> 📝 **EXAM TIP**
> 
> Evaluation pipelines should measure multiple dimensions: accuracy, latency, cost, and safety. Understand how to aggregate metrics across test sets and identify performance bottlenecks.


---
