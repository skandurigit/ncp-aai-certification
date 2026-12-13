# Planning Algorithms - SOLUTION

class Action:
    '''Represents an action with preconditions and effects'''
    def __init__(self, name, preconditions=None, effects=None):
        self.name = name
        self.preconditions = preconditions or []
        self.effects = effects or []


class PlanningProblem:
    '''Represents a planning problem to solve'''
    def __init__(self, initial_state, goal_state, actions):
        self.initial_state = initial_state
        self.goal_state = goal_state
        self.actions = actions


class ClassicalPlanner:
    '''Basic classical planner using forward chaining'''
    def __init__(self, problem):
        self.problem = problem
    
    def plan(self):
        # Simple forward chaining - find actions that achieve goals
        plan = []
        current_state = list(self.problem.initial_state)
        remaining_goals = [g for g in self.problem.goal_state if g not in current_state]
        
        while remaining_goals and len(plan) < len(self.problem.actions) * 2:
            progress_made = False
            for action in self.problem.actions:
                # Skip actions already used or that add nothing new
                if action.name in plan:
                    continue
                # Check if preconditions are met
                if all(p in current_state for p in action.preconditions):
                    new_effects = [e for e in action.effects if e not in current_state]
                    if not new_effects:
                        continue
                    # Apply effects
                    current_state.extend(new_effects)
                    plan.append(action.name)
                    # Remove achieved goals
                    remaining_goals = [g for g in remaining_goals if g not in action.effects]
                    progress_made = True
                    break
            if not progress_made:
                break
        
        return plan if not remaining_goals else None


def create_planner(problem):
    return ClassicalPlanner(problem)
