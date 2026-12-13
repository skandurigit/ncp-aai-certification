# Deployment Strategies Lab

# Base class for deployment strategies
class DeploymentStrategy:
    def deploy(self, agent_system, target_env):
        raise NotImplementedError("Subclasses must implement deploy()")


# Cloud deployment strategy
class CloudDeployment(DeploymentStrategy):
    def deploy(self, agent_system, target_env):
        return f"Cloud deploying {agent_system} to {target_env} with auto-scaling"


# On-premises deployment strategy
class OnPremisesDeployment(DeploymentStrategy):
    def deploy(self, agent_system, target_env):
        return f"On-premises deploying {agent_system} to {target_env} for compliance"


# Hybrid deployment strategy
class HybridDeployment(DeploymentStrategy):
    def deploy(self, agent_system, target_env):
        return f"Hybrid deploying {agent_system} to {target_env} mixing cloud and on-premises"


# Manages deployment using different strategies
class DeploymentManager:
    def __init__(self, strategy: DeploymentStrategy):
        self.strategy = strategy
    
    def set_strategy(self, strategy: DeploymentStrategy):
        self.strategy = strategy
    
    def deploy(self, agent_system, target_env):
        return self.strategy.deploy(agent_system, target_env)


def get_deployment_strategy(strategy_type):
    # TODO: map "cloud", "on_premises", and "hybrid" to instances of the
    # matching strategy class. The lookup should be case-insensitive.
    raise NotImplementedError("Implement get_deployment_strategy")