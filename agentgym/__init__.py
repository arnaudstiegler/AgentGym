"""Convenience helpers for importing AgentGym environments."""
from importlib import import_module
from typing import Dict, Iterable

# Mapping of short environment names to their importable packages.
_ENV_PACKAGES: Dict[str, str] = {
    "alfworld": "agentenv_alfworld",
    "babyai": "agentenv_babyai",
    "lmrlgym": "agentenv_lmrlgym",
    "sciworld": "agentenv_sciworld",
    "searchqa": "agentenv_searchqa",
    "sqlgym": "agentenv_sqlgym",
    "textcraft": "agentenv_textcraft",
    "webarena": "agentenv_webarena",
    "webshop": "agentenv_webshop",
    "tool-weather": "agentenv_weather",
    "tool-movie": "agentenv_movie",
    "tool-academia": "agentenv_academia",
    "tool-sheet": "agentenv_sheet",
    "tool-todo": "agentenv_todo",
}


def available_environments() -> Dict[str, str]:
    """Return a copy of the available short-name to module mapping."""
    return dict(_ENV_PACKAGES)


def environment_aliases() -> Iterable[str]:
    """Return the known short names for environments."""
    return _ENV_PACKAGES.keys()


def load_environment(name: str):
    """Import and return the module that implements the requested environment."""
    normalised = name.lower().replace(" ", "-")
    module_name = _ENV_PACKAGES.get(normalised, name)
    return import_module(module_name)


__all__ = ["available_environments", "environment_aliases", "load_environment"]
