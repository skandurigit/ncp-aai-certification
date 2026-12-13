# Tests for NVIDIA NIM Deployment

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from nim_deployment import NIMMicroservice, NIMDeployer, create_nim_service, deploy_nim


class TestNIMMicroservice:
    def test_default_configuration(self):
        service = NIMMicroservice("meta/llama-3.1-8b-instruct")
        config = service.get_deployment_config()
        assert config["model"] == "meta/llama-3.1-8b-instruct"
        assert config["version"] == "latest"
        assert config["max_tokens"] == 1024
        assert config["temperature"] == 0.7

    def test_custom_configuration(self):
        service = NIMMicroservice(
            "nvidia/nemotron", model_version="1.0", max_tokens=512, temperature=0.2
        )
        config = service.get_deployment_config()
        assert config["version"] == "1.0"
        assert config["max_tokens"] == 512
        assert config["temperature"] == 0.2


class TestNIMDeployer:
    def test_deploy_mentions_model_and_limits(self):
        service = NIMMicroservice("meta/llama-3.1-8b-instruct")
        output = NIMDeployer(service).deploy()
        assert "meta/llama-3.1-8b-instruct" in output
        assert "1024" in output


class TestFactory:
    def test_create_nim_service(self):
        service = create_nim_service("nvidia/nemotron", max_tokens=256)
        assert isinstance(service, NIMMicroservice)
        assert service.max_tokens == 256

    def test_deploy_nim(self):
        service = create_nim_service("nvidia/nemotron", model_version="2.0")
        output = deploy_nim(service)
        assert "nvidia/nemotron" in output
        assert "2.0" in output


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
