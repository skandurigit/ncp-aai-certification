# Deployment Strategies - SOLUTION

class DeploymentStrategy:
    '''Base class for deployment strategies'''
    def deploy(self, agent_system, target_env):
        raise NotImplementedError("Subclasses must implement deploy()")


class CloudDeployment(DeploymentStrategy):
    '''Cloud deployment strategy'''
    def deploy(self, agent_system, target_env):
        return f"Cloud deploying {agent_system} to {target_env} with auto-scaling and load balancing"


class OnPremisesDeployment(DeploymentStrategy):
    '''On-premises deployment strategy'''
    def deploy(self, agent_system, target_env):
        return f"On-premises deploying {agent_system} to {target_env} for compliance and data sovereignty"


class HybridDeployment(DeploymentStrategy):
    '''Hybrid deployment strategy'''
    def deploy(self, agent_system, target_env):
        return f"Hybrid deploying {agent_system} to {target_env} with unified monitoring and consistent security"


class DeploymentManager:
    '''Manages deployment using different strategies'''
    def __init__(self, strategy: DeploymentStrategy):
        self.strategy = strategy
    
    def set_strategy(self, strategy: DeploymentStrategy):
        self.strategy = strategy
    
    def deploy(self, agent_system, target_env):
        return self.strategy.deploy(agent_system, target_env)


def get_deployment_strategy(strategy_type):
    strategies = {
        'cloud': CloudDeployment,
        'on_premises': OnPremisesDeployment,
        'hybrid': HybridDeployment
    }
    return strategies.get(strategy_type.lower())()
