# Re-export public subpackages to flatten the namespace
from . import controller

__all__ = ["controller", "envs", "trainer"]


def __getattr__(name):
    if name == "envs":
        from . import envs
        return envs
    elif name == "trainer":
        from . import trainer
        return trainer
    raise AttributeError(f"module 'agentenv' has no attribute {name!r}")