# Tests for Deployment Strategies

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from deployment_strategies import (
    DeploymentStrategy,
    CloudDeployment,
    OnPremisesDeployment,
    HybridDeployment,
    DeploymentManager,
    get_deployment_strategy,
)


class TestStrategies:
    def test_base_strategy_is_abstract(self):
        with pytest.raises(NotImplementedError):
            DeploymentStrategy().deploy("agent", "prod")

    def test_cloud_deployment(self):
        output = CloudDeployment().deploy("support-agent", "prod")
        assert output.startswith("Cloud deploying support-agent to prod")
        assert "auto-scaling" in output

    def test_on_premises_deployment(self):
        output = OnPremisesDeployment().deploy("support-agent", "prod")
        assert output.startswith("On-premises deploying support-agent to prod")
        assert "compliance" in output

    def test_hybrid_deployment(self):
        output = HybridDeployment().deploy("support-agent", "prod")
        assert output.startswith("Hybrid deploying support-agent to prod")
        assert "monitoring" in output


class TestDeploymentManager:
    def test_deploy_with_initial_strategy(self):
        manager = DeploymentManager(CloudDeployment())
        assert "Cloud deploying" in manager.deploy("agent", "prod")

    def test_switch_strategy(self):
        manager = DeploymentManager(CloudDeployment())
        manager.set_strategy(OnPremisesDeployment())
        assert "On-premises" in manager.deploy("agent", "prod")


class TestFactory:
    def test_cloud(self):
        assert isinstance(get_deployment_strategy("cloud"), CloudDeployment)

    def test_on_premises(self):
        assert isinstance(get_deployment_strategy("on_premises"), OnPremisesDeployment)

    def test_hybrid(self):
        assert isinstance(get_deployment_strategy("hybrid"), HybridDeployment)

    def test_case_insensitive(self):
        assert isinstance(get_deployment_strategy("CLOUD"), CloudDeployment)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
