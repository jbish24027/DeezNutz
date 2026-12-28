from __future__ import annotations

import copy
from typing import Mapping


def deep_update(target: dict, source: Mapping) -> dict:
    """Recursively merge source into target and return target."""
    for key, value in source.items():
        if isinstance(value, Mapping) and isinstance(target.get(key), dict):
            deep_update(target[key], value)
        else:
            target[key] = copy.deepcopy(value)
    return target


def normalize_slashes(value: object, slash: str = "\\") -> str:
    text = str(value).replace("/", "\\")
    if slash == "/":
        text = text.replace("\\", "/")
    return text
