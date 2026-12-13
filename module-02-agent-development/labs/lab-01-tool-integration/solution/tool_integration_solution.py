# Tool Integration - SOLUTION

class DirectFunctionCalling:
    '''Direct function invocation by the agent'''
    def call_function(self, function_name, **kwargs):
        kwargs_str = ', '.join(f"{k}={v}" for k, v in kwargs.items())
        return f"Calling {function_name} with [{kwargs_str}]"


class APIWrapper:
    '''Standardized API access wrapper'''
    def __init__(self, api_name, base_url):
        self.api_name = api_name
        self.base_url = base_url
    
    def request(self, endpoint, method="GET", **kwargs):
        kwargs_str = ', '.join(f"{k}={v}" for k, v in kwargs.items())
        return f"{self.api_name} {method} {self.base_url}/{endpoint}?{kwargs_str}"


class SecurityBoundary:
    '''Security boundary for tool access control'''
    def __init__(self, allowed_tools):
        self.allowed_tools = allowed_tools
    
    def check_access(self, tool_name):
        return tool_name in self.allowed_tools


class StateTracker:
    '''Track which tools have been called and their results'''
    def __init__(self):
        self.call_history = []
    
    def record_call(self, tool_name, result):
        self.call_history.append({"tool": tool_name, "result": result})
    
    def get_call_history(self):
        return self.call_history


def integrate_tools(function_name, api_name, base_url, allowed_tools):
    """Factory function to set up tool integration"""
    tracker = StateTracker()
    boundary = SecurityBoundary(allowed_tools)
    
    def attempt_call(function_name, **kwargs):
        if boundary.check_access(function_name):
            result = DirectFunctionCalling().call_function(function_name, **kwargs)
            tracker.record_call(function_name, result)
            return result
        return f"Access denied for {function_name}"
    
    return attempt_call
