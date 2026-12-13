# Agent Architecture Patterns - SOLUTION

class ReActPattern:
    '''Reasoning + Acting loop pattern'''
    def __init__(self):
        self.step = 0
    
    def think(self, observation):
        self.step += 1
        return f"Thought {self.step}: Analyze {observation}"
    
    def act(self):
        return f"Action {self.step}: Based on thought"


class ToolUsePattern:
    '''Tool-Use pattern'''
    def use_tool(self, tool_name, *args):
        return f"Using {tool_name} with {args}"


class ReflectionPattern:
    '''Self-correction pattern'''
    def reflect(self, previous_action):
        return f"Reflecting on: {previous_action} - How can I improve?"


class PlanningPattern:
    '''Deliberate action planning pattern'''
    def plan(self, goal):
        return f"Planning steps toward: {goal}"


# Factory function
def create_agent_pattern(pattern_type):
    patterns = {
        'react': ReActPattern,
        'tool_use': ToolUsePattern,
        'reflection': ReflectionPattern,
        'planning': PlanningPattern
    }
    return patterns.get(pattern_type.lower())()