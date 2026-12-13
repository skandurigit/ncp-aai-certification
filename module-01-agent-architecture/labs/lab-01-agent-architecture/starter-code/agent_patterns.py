# Agent Architecture Patterns Lab
#
# Implement the four major agent architecture patterns. Each method below
# contains a TODO describing the expected behavior; the tests in ../tests
# define the exact contract.

class ReActPattern:
    '''Reasoning + Acting loop pattern'''
    def __init__(self):
        self.step = 0

    def think(self, observation):
        # TODO: increment self.step and return "Thought <step>: Analyze <observation>"
        raise NotImplementedError("Implement ReActPattern.think")

    def act(self):
        # TODO: return "Action <step>: Based on thought"
        raise NotImplementedError("Implement ReActPattern.act")


class ToolUsePattern:
    '''Tool-Use pattern'''
    def use_tool(self, tool_name, *args):
        # TODO: return "Using <tool_name> with <args>"
        raise NotImplementedError("Implement ToolUsePattern.use_tool")


class ReflectionPattern:
    '''Self-correction pattern'''
    def reflect(self, previous_action):
        # TODO: return "Reflecting on: <previous_action> - How can I improve?"
        raise NotImplementedError("Implement ReflectionPattern.reflect")


class PlanningPattern:
    '''Deliberate action planning pattern'''
    def plan(self, goal):
        # TODO: return "Planning steps toward: <goal>"
        raise NotImplementedError("Implement PlanningPattern.plan")


# Factory function
def create_agent_pattern(pattern_type):
    # TODO: map "react", "tool_use", "reflection", and "planning" to instances
    # of the classes above. Use pattern_type.lower().
    raise NotImplementedError("Implement create_agent_pattern")
