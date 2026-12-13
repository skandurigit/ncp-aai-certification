# Task Decomposition

> Module 05: Cognition, Planning, and Memory — exam weight 10%.

### 3.1 Hierarchical Task Planning

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, List

class PlanState(TypedDict):
    task: str
    subtasks: List[str]
    completed: List[str]
    current_subtask: str
    result: str

def decompose_task(state: PlanState) -> PlanState:
    """Break task into subtasks"""
    prompt = f"Break this task into 3-5 subtasks: {state['task']}"
    response = llm.invoke(prompt)
    
    # Parse subtasks
    subtasks = [line.strip() for line in response.content.split('\n') if line.strip()]
    state["subtasks"] = subtasks
    state["current_subtask"] = subtasks[0] if subtasks else ""
    
    return state

def execute_subtask(state: PlanState) -> PlanState:
    """Execute current subtask"""
    result = agent_executor.invoke({"input": state["current_subtask"]})
    
    state["completed"].append(state["current_subtask"])
    state["result"] = result["output"]
    
    # Move to next subtask
    remaining = [t for t in state["subtasks"] if t not in state["completed"]]
    state["current_subtask"] = remaining[0] if remaining else ""
    
    return state

def should_continue(state: PlanState) -> str:
    """Check if more subtasks remain"""
    return "execute" if state["current_subtask"] else "end"

# Build workflow
workflow = StateGraph(PlanState)
workflow.add_node("decompose", decompose_task)
workflow.add_node("execute", execute_subtask)

workflow.set_entry_point("decompose")
workflow.add_edge("decompose", "execute")
workflow.add_conditional_edges("execute", should_continue, {
    "execute": "execute",
    "end": END
})

app = workflow.compile()
```

### 3.2 ReWOO (Reasoning WithOut Observation)

```python
class ReWOOPlanner:
    """Plan all steps before execution"""
    
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
    
    def plan(self, task: str) -> List[Dict]:
        """Generate complete plan"""
        prompt = f"""
        Create a plan to solve: {task}
        
        Available tools: {[t.name for t in self.tools]}
        
        Format:
        #E1 = Tool[input]
        #E2 = Tool[input using #E1]
        ...
        """
        
        response = self.llm.invoke(prompt)
        return self._parse_plan(response.content)
    
    def execute_plan(self, plan: List[Dict]) -> str:
        """Execute all steps"""
        results = {}
        
        for step in plan:
            tool = self._get_tool(step["tool"])
            input_text = self._resolve_references(step["input"], results)
            
            result = tool.run(input_text)
            results[step["id"]] = result
        
        return results[plan[-1]["id"]]
```

> 📝 **EXAM TIP**
> 
> Task decomposition is essential for complex multi-step problems. ReWOO plans all steps upfront (faster), while ReAct plans iteratively (more adaptive).

---
