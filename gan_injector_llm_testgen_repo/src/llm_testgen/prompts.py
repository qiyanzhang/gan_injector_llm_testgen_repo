from __future__ import annotations

from pathlib import Path


def load_template(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def render_template(template: str, **kwargs: str) -> str:
    safe_kwargs = {k: (v if v is not None else "") for k, v in kwargs.items()}
    return template.format(**safe_kwargs)
