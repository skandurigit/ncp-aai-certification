# Stateful Orchestration

> Module 05: Cognition, Planning, and Memory — exam weight 10%.

### 4.1 LangGraph State Management

```python
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver

class AgentState(TypedDict):
    messages: List[str]
    user_info: Dict[str, Any]
    context: Dict[str, Any]
    next_action: str

# Define nodes
def process_input(state: AgentState) -> AgentState:
    """Process user input"""
    last_message = state["messages"][-1]
    
    # Update context based on input
    if "name" in last_message.lower():
        name = extract_name(last_message)
        state["user_info"]["name"] = name
    
    state["next_action"] = "respond"
    return state

def generate_response(state: AgentState) -> AgentState:
    """Generate personalized response"""
    context = f"User info: {state['user_info']}"
    prompt = f"{context}\n\nUser: {state['messages'][-1]}\nAssistant:"
    
    response = llm.invoke(prompt)
    state["messages"].append(response.content)
    state["next_action"] = "end"
    
    return state

# Build graph with persistence
memory = SqliteSaver.from_conn_string(":memory:")

workflow = StateGraph(AgentState)
workflow.add_node("process", process_input)
workflow.add_node("respond", generate_response)

workflow.set_entry_point("process")
workflow.add_edge("process", "respond")
workflow.add_edge("respond", END)

app = workflow.compile(checkpointer=memory)

# Use with persistent state
config = {"configurable": {"thread_id": "user_123"}}

# First interaction
result1 = app.invoke({
    "messages": ["My name is Alice"],
    "user_info": {},
    "context": {},
    "next_action": ""
}, config)

# Second interaction (remembers Alice)
result2 = app.invoke({
    "messages": ["What's my name?"],
    "user_info": result1["user_info"],
    "context": {},
    "next_action": ""
}, config)
```

> 📝 **EXAM TIP**
> 
> Stateful orchestration maintains context across interactions. LangGraph with checkpointers enables persistent state and conversation resumption.

---
