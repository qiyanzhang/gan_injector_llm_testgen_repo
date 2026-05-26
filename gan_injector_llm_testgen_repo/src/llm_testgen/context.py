from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json
from typing import Iterable, List


@dataclass
class FocalUnit:
    id: str
    focal_path: str
    context_paths: List[str]
    symbol: str
    test_focus: str
    test_example: str = ""


def load_focal_units(path: str | Path) -> list[FocalUnit]:
    units: list[FocalUnit] = []
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            units.append(
                FocalUnit(
                    id=obj["id"],
                    focal_path=obj["focal_path"],
                    context_paths=obj.get("context_paths", []),
                    symbol=obj.get("symbol", ""),
                    test_focus=obj.get("test_focus", ""),
                    test_example=obj.get("test_example", ""),
                )
            )
    return units


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")
    return path.read_text(encoding="utf-8")


def collect_context(project_root: str | Path, unit: FocalUnit) -> tuple[str, str]:
    root = Path(project_root)
    focal_code = read_text(root / unit.focal_path)
    chunks: list[str] = []
    for rel in unit.context_paths:
        p = root / rel
        if p.exists():
            chunks.append(f"# File: {rel}\n" + read_text(p))
    context = "\n\n".join(chunks)
    return focal_code, context
