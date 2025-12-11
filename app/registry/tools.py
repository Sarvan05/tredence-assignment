from typing import Callable, Dict, Any

class ToolRegistry:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ToolRegistry, cls).__new__(cls)
            cls._instance.tools = {}
        return cls._instance

    def register(self, name: str, func: Callable):
        self.tools[name] = func

    def get_tool(self, name: str) -> Callable:
        return self.tools.get(name)

    def list_tools(self) -> Dict[str, str]:
        return {name: func.__doc__ or "No description" for name, func in self.tools.items()}

# Global instance
registry = ToolRegistry()

# Decorator for easy registration
def tool(name: str):
    def decorator(func):
        registry.register(name, func)
        return func
    return decorator
