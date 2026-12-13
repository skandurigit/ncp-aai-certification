# NIM Deployment - SOLUTION

class NIMMicroservice:
    '''Configuration for NVIDIA NIM microservice'''
    def __init__(self, model_name, model_version="latest", max_tokens=1024, temperature=0.7):
        self.model_name = model_name
        self.model_version = model_version
        self.max_tokens = max_tokens
        self.temperature = temperature
    
    def get_deployment_config(self):
        return {
            "model": self.model_name,
            "version": self.model_version,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature
        }


class NIMDeployer:
    '''Handles NIM microservice deployment'''
    def __init__(self, microservice):
        self.microservice = microservice
    
    def deploy(self):
        config = self.microservice.get_deployment_config()
        return f"Deploying {config['model']} v{config['version']} optimized for {config['max_tokens']} tokens at {config['temperature']} temperature"


def create_nim_service(model_name, **kwargs):
    return NIMMicroservice(model_name, **kwargs)


def deploy_nim(service):
    deployer = NIMDeployer(service)
    return deployer.deploy()
