# Planning Algorithms Lab

# Represents an action with preconditions and effects
class Action:
    def __init__(self, name, preconditions=None, effects=None):
        self.name = name
        self.preconditions = preconditions or []
        self.effects = effects or []


# Represents a planning problem to solve
class PlanningProblem:
    def __init__(self, initial_state, goal_state, actions):
        self.initial_state = initial_state
        self.goal_state = goal_state
        self.actions = actions


# Basic classical planner using forward chaining
class ClassicalPlanner:
    def __init__(self, problem):
        self.problem = problem
    
    def plan(self):
        # Simple forward chaining - find actions that achieve goals
        plan = []
        current_state = list(self.problem.initial_state)
        remaining_goals = list(self.problem.goal_state)
        
        while remaining_goals and len(plan) < len(self.problem.actions) * 2:
            progress_made = False
            for action in self.problem.actions:
                # Check if preconditions are met
                if all(p in current_state for p in action.preconditions):
                    # Apply effects
                    current_state.extend(action.effects)
                    plan.append(action.name)
                    # Remove achieved goals
                    remaining_goals = [g for g in remaining_goals if g not in action.effects]
                    progress_made = True
                    break
            if not progress_made:
                break
        
        return plan if not remaining_goals else None


# Factory function
def create_planner(problem):
    return ClassicalPlanner(problem)