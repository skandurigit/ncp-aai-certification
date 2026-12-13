# NVIDIA NIM Deployment Lab
#
# Implement the NIM configuration and deployment methods. The tests in
# ../tests define the expected configuration keys and deployment message.

class NIMMicroservice:
    '''Configuration for NVIDIA NIM microservice'''
    def __init__(self, model_name, model_version="latest", max_tokens=1024, temperature=0.7):
        self.model_name = model_name
        self.model_version = model_version
        self.max_tokens = max_tokens
        self.temperature = temperature

    def get_deployment_config(self):
        # TODO: return a dict with keys "model", "version", "max_tokens",
        # and "temperature".
        raise NotImplementedError("Implement NIMMicroservice.get_deployment_config")


class NIMDeployer:
    '''Handles NIM microservice deployment'''
    def __init__(self, microservice):
        self.microservice = microservice

    def deploy(self):
        # TODO: return a message containing the model, version, max_tokens,
        # and temperature from the microservice configuration.
        raise NotImplementedError("Implement NIMDeployer.deploy")


# Factory functions
def create_nim_service(model_name, **kwargs):
    return NIMMicroservice(model_name, **kwargs)


def deploy_nim(service):
    return NIMDeployer(service).deploy()
