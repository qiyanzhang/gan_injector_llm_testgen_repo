from __future__ import annotations

from pathlib import Path
import ast
import json
from dataclasses import dataclass
from typing import Any


@dataclass
class TestStaticMetrics:
    syntax_pass: bool
    has_import: bool
    has_assert: bool


def static_check(test_code: str) -> TestStaticMetrics:
    try:
        tree = ast.parse(test_code)
        syntax_pass = True
    except SyntaxError:
        return TestStaticMetrics(False, False, False)
    has_import = any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(tree))
    has_assert = any(isinstance(n, ast.Assert) for n in ast.walk(tree))
    return TestStaticMetrics(syntax_pass, has_import, has_assert)


def load_results(path: str | Path) -> list[dict[str, Any]]:
    rows = []
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def summarize_results(rows: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(rows) or 1
    syntax = sum(1 for r in rows if r.get("syntax_pass"))
    imported = sum(1 for r in rows if r.get("import_pass"))
    runtime = sum(1 for r in rows if r.get("runtime_pass"))
    assertion = sum(1 for r in rows if r.get("assertion_pass"))
    fixes = sum(int(r.get("repair_count", 0)) for r in rows)
    return {
        "num_units": len(rows),
        "syntax_pass_rate": syntax / n,
        "import_pass_rate": imported / n,
        "runtime_pass_rate": runtime / n,
        "assertion_pass_rate": assertion / n,
        "manual_fix_count": fixes / n,
        "coverage_improvement": None,
    }
