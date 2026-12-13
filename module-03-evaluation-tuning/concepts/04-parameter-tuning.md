# Parameter Tuning

> Module 03: Evaluation and Tuning — exam weight 13%.

### 5.1 Key Parameters to Tune

**LLM Parameters:**

| Parameter | Range | Effect | When to Increase | When to Decrease |
|-----------|-------|--------|------------------|------------------|
| **Temperature** | 0.0-2.0 | Randomness | Creative tasks, brainstorming | Factual tasks, consistency |
| **Top-P** | 0.0-1.0 | Nucleus sampling | Diverse outputs | Focused outputs |
| **Max Tokens** | 1-4096+ | Response length | Long-form content | Cost optimization |
| **Frequency Penalty** | -2.0-2.0 | Repetition | Avoid repetition | Allow repetition |
| **Presence Penalty** | -2.0-2.0 | Topic diversity | Explore topics | Stay on topic |

**Retrieval Parameters:**

| Parameter | Range | Effect | Trade-off |
|-----------|-------|--------|-----------|
| **Top-K** | 1-20 | Number of retrieved docs | More context vs. noise |
| **Similarity Threshold** | 0.0-1.0 | Minimum relevance | Precision vs. recall |
| **Chunk Size** | 100-2000 | Document granularity | Detail vs. context |
| **Chunk Overlap** | 0-500 | Context continuity | Redundancy vs. gaps |

### 5.2 Systematic Parameter Tuning

```python
from typing import Dict, List, Any
from itertools import product
import pandas as pd

class ParameterTuner:
    """Systematic parameter tuning for agents"""
    
    def __init__(self, agent_factory, evaluation_pipeline):
        self.agent_factory = agent_factory
        self.evaluation_pipeline = evaluation_pipeline
        self.results = []
    
    def grid_search(
        self,
        param_grid: Dict[str, List[Any]],
        test_questions: List[str],
        test_answers: List[str]
    ) -> pd.DataFrame:
        """Perform grid search over parameter space"""
        
        # Generate all parameter combinations
        param_names = list(param_grid.keys())
        param_values = list(param_grid.values())
        
        total_combinations = len(list(product(*param_values)))
        print(f"Testing {total_combinations} parameter combinations...")
        
        for i, params in enumerate(product(*param_values), 1):
            param_dict = dict(zip(param_names, params))
            
            print(f"\n[{i}/{total_combinations}] Testing: {param_dict}")
            
            # Create agent with these parameters
            agent = self.agent_factory(**param_dict)
            
            # Evaluate
            self.evaluation_pipeline.agent = agent
            results = self.evaluation_pipeline.evaluate_dataset(
                test_questions,
                test_answers
            )
            
            # Store results
            result_row = param_dict.copy()
            
            # Add metrics
            for metric, stats in results.items():
                if metric not in ["performance", "summary"]:
                    result_row[f"{metric}_mean"] = stats["mean"]
            
            # Add performance metrics
            if "performance" in results:
                result_row["latency_mean"] = results["performance"]["latency_ms"]["mean"]
                result_row["latency_p95"] = results["performance"]["latency_ms"]["p95"]
                result_row["tokens_mean"] = results["performance"]["tokens_per_response"]["mean"]
            
            self.results.append(result_row)
        
        # Convert to DataFrame for analysis
        df = pd.DataFrame(self.results)
        return df
    
    def find_optimal_params(
        self,
        df: pd.DataFrame,
        optimize_for: str = "exact_match_mean",
        constraints: Dict[str, float] = None
    ) -> Dict[str, Any]:
        """Find optimal parameters given constraints"""
        
        # Apply constraints
        filtered_df = df.copy()
        
        if constraints:
            for metric, max_value in constraints.items():
                if metric in filtered_df.columns:
                    filtered_df = filtered_df[filtered_df[metric] <= max_value]
        
        if len(filtered_df) == 0:
            print("Warning: No configurations meet constraints")
            filtered_df = df
        
        # Find best configuration
        best_idx = filtered_df[optimize_for].idxmax()
        best_params = filtered_df.loc[best_idx].to_dict()
        
        return best_params

# Usage example
def create_agent_with_params(temperature: float, top_k: int, max_tokens: int):
    """Factory function to create agent with specific parameters"""
    llm = ChatNVIDIA(
        model="meta/llama-3.1-70b-instruct",
        temperature=temperature,
        max_tokens=max_tokens
    )
    
    # Configure retrieval with top_k
    retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
    
    # Create agent
    agent = create_react_agent(llm, tools, react_prompt)
    return AgentExecutor(agent=agent, tools=tools)

# Define parameter grid
param_grid = {
    "temperature": [0.0, 0.3, 0.7, 1.0],
    "top_k": [3, 5, 10],
    "max_tokens": [256, 512, 1024]
}

# Create tuner
tuner = ParameterTuner(
    agent_factory=create_agent_with_params,
    evaluation_pipeline=evaluation_pipeline
)

# Run grid search
results_df = tuner.grid_search(
    param_grid,
    test_questions,
    test_answers
)

# Find optimal parameters with constraints
optimal_params = tuner.find_optimal_params(
    results_df,
    optimize_for="exact_match_mean",
    constraints={
        "latency_p95": 2000,  # Max 2 seconds
        "tokens_mean": 500     # Max 500 tokens
    }
)

print("\n=== Optimal Parameters ===")
for param, value in optimal_params.items():
    print(f"{param}: {value}")

# Save results
results_df.to_csv("parameter_tuning_results.csv", index=False)
```

### 5.3 Trade-off Analysis

**Accuracy vs. Latency:**

```python
import matplotlib.pyplot as plt

def plot_accuracy_latency_tradeoff(results_df):
    """Visualize accuracy-latency trade-off"""
    
    plt.figure(figsize=(10, 6))
    
    # Plot each configuration
    plt.scatter(
        results_df["latency_mean"],
        results_df["exact_match_mean"],
        s=100,
        alpha=0.6,
        c=results_df["temperature"],
        cmap="viridis"
    )
    
    plt.xlabel("Mean Latency (ms)")
    plt.ylabel("Exact Match Accuracy")
    plt.title("Accuracy vs. Latency Trade-off")
    plt.colorbar(label="Temperature")
    plt.grid(True, alpha=0.3)
    
    # Annotate Pareto frontier
    pareto_points = find_pareto_frontier(
        results_df["latency_mean"].values,
        results_df["exact_match_mean"].values
    )
    
    plt.plot(pareto_points[:, 0], pareto_points[:, 1], 'r--', label="Pareto Frontier")
    plt.legend()
    
    plt.savefig("accuracy_latency_tradeoff.png")
    plt.close()

def find_pareto_frontier(latencies, accuracies):
    """Find Pareto-optimal points"""
    points = np.column_stack([latencies, accuracies])
    
    # Sort by latency
    points = points[points[:, 0].argsort()]
    
    pareto = [points[0]]
    for point in points[1:]:
        if point[1] > pareto[-1][1]:  # Better accuracy
            pareto.append(point)
    
    return np.array(pareto)

# Generate plot
plot_accuracy_latency_tradeoff(results_df)
```

**Cost vs. Performance:**

```python
def calculate_cost_performance(results_df, cost_per_1k_tokens: float = 0.01):
    """Calculate cost-performance metrics"""
    
    results_df["cost_per_query"] = (
        results_df["tokens_mean"] / 1000 * cost_per_1k_tokens
    )
    
    results_df["cost_per_correct_answer"] = (
        results_df["cost_per_query"] / results_df["exact_match_mean"]
    )
    
    # Find most cost-effective configuration
    best_idx = results_df["cost_per_correct_answer"].idxmin()
    best_config = results_df.loc[best_idx]
    
    print("\n=== Most Cost-Effective Configuration ===")
    print(f"Temperature: {best_config['temperature']}")
    print(f"Top-K: {best_config['top_k']}")
    print(f"Max Tokens: {best_config['max_tokens']}")
    print(f"Accuracy: {best_config['exact_match_mean']:.2%}")
    print(f"Cost per Query: ${best_config['cost_per_query']:.4f}")
    print(f"Cost per Correct Answer: ${best_config['cost_per_correct_answer']:.4f}")
    
    return results_df

results_df = calculate_cost_performance(results_df)
```

> 📝 **EXAM TIP**
> 
> Parameter tuning is about finding the right balance. Understand the Pareto frontier concept: configurations where you can't improve one metric without degrading another. Exam scenarios often test your ability to choose parameters given constraints (e.g., "latency must be under 2s").


---
