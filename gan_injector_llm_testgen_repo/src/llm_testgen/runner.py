from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os
import subprocess
import sys


@dataclass
class PytestResult:
    returncode: int
    stdout: str
    stderr: str
    command: list[str]

    @property
    def passed(self) -> bool:
        return self.returncode == 0


def run_pytest(
    test_file: str | Path,
    project_root: str | Path,
    timeout: int = 30,
    extra_pythonpath: list[str] | None = None,
) -> PytestResult:
    test_path = Path(test_file).resolve()
    root = Path(project_root).resolve()
    env = os.environ.copy()
    pythonpath_items = [str(root), str(Path.cwd() / "src")]
    if extra_pythonpath:
        pythonpath_items.extend(extra_pythonpath)
    env["PYTHONPATH"] = os.pathsep.join(pythonpath_items + [env.get("PYTHONPATH", "")])
    cmd = [sys.executable, "-m", "pytest", str(test_path), "-q"]
    try:
        completed = subprocess.run(
            cmd,
            cwd=str(root),
            env=env,
            text=True,
            capture_output=True,
            timeout=timeout,
        )
        return PytestResult(completed.returncode, completed.stdout, completed.stderr, cmd)
    except subprocess.TimeoutExpired as exc:
        return PytestResult(
            returncode=124,
            stdout=exc.stdout or "",
            stderr=(exc.stderr or "") + "\nTIMEOUT",
            command=cmd,
        )
