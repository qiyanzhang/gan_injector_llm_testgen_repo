from __future__ import annotations

from types import SimpleNamespace
from typing import Mapping, Any


def build_config(args: Mapping[str, Any] | SimpleNamespace) -> SimpleNamespace:
    """Build a minimal training config from dict or SimpleNamespace."""
    if isinstance(args, SimpleNamespace):
        data = vars(args).copy()
    elif isinstance(args, Mapping):
        data = dict(args)
    else:
        raise TypeError("args must be a Mapping or SimpleNamespace")
    data.setdefault("lr", 1e-3)
    data.setdefault("batch_size", 8)
    data.setdefault("epochs", 1)
    data.setdefault("device", "cpu")
    return SimpleNamespace(**data)
