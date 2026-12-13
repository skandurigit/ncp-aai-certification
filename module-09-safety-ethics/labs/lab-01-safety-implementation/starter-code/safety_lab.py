# Safety Implementation Lab

# Represents a constraint on agent behavior
class SafetyConstraint:
    def __init__(self, constraint_name, violation_action="stop", severity=1):
        self.constraint_name = constraint_name
        self.violation_action = violation_action
        self.severity = severity
    
    def check_violation(self, agent_action):
        # Placeholder - in real system, evaluates if action violates constraint
        return False
    
    def enforce(self):
        return f"Enforcing {self.constraint_name} (severity {self.severity})"


# Manages multiple safety constraints for agentic AI
class SafetyManager:
    def __init__(self):
        self.constraints = []
    
    def add_constraint(self, constraint: SafetyConstraint):
        self.constraints.append(constraint)
    
    def evaluate_action(self, agent_action):
        violations = []
        for constraint in self.constraints:
            if constraint.check_violation(agent_action):
                violations.append({
                    "constraint": constraint.constraint_name,
                    "action": agent_action,
                    "severity": constraint.severity
                })
        return violations
    
    def get_safety_status(self):
        return {"active_constraints": len(self.constraints), "total_severity": sum(c.severity for c in self.constraints)}


def create_safety_manager(constraints=None):
    manager = SafetyManager()
    if constraints:
        for c in constraints:
            manager.add_constraint(c)
    return manager