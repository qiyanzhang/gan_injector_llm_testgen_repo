from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
import json

from .context import FocalUnit, collect_context
from .evaluator import static_check, summarize_results
from .llm_clients import LLMClient
from .prompts import load_template, render_template
from .runner import run_pytest
from .reporting import write_json


class LLMTestGenPipeline:
    def __init__(
        self,
        project_root: str | Path,
        out_dir: str | Path,
        client: LLMClient,
        generation_template: str | Path = "prompts/test_generation_prompt.txt",
        repair_template: str | Path = "prompts/error_repair_prompt.txt",
        max_repair: int = 1,
        pytest_timeout: int = 30,
    ) -> None:
        self.project_root = Path(project_root)
        self.out_dir = Path(out_dir)
        self.generated_dir = self.out_dir / "generated_tests"
        self.log_dir = self.out_dir / "logs"
        self.client = client
        self.generation_template = load_template(generation_template)
        self.repair_template = load_template(repair_template)
        self.max_repair = max_repair
        self.pytest_timeout = pytest_timeout
        self.generated_dir.mkdir(parents=True, exist_ok=True)
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def run_unit(self, unit: FocalUnit) -> dict:
        focal_code, context = collect_context(self.project_root, unit)
        prompt = render_template(
            self.generation_template,
            focal_code=focal_code,
            context=context,
            test_example=unit.test_example,
        )
        code = self.client.generate(prompt, unit_id=unit.id)
        repair_count = 0
        test_file = self.generated_dir / f"test_{unit.id}.py"
        test_file.write_text(code, encoding="utf-8")

        static = static_check(code)
        result = run_pytest(test_file, self.project_root, timeout=self.pytest_timeout)
        error_log = result.stdout + "\n" + result.stderr
        (self.log_dir / f"{unit.id}.log").write_text(error_log, encoding="utf-8")

        while not result.passed and repair_count < self.max_repair:
            repair_prompt = render_template(
                self.repair_template,
                generated_test=code,
                error_log=error_log,
            )
            code = self.client.generate(repair_prompt, unit_id=unit.id)
            repair_count += 1
            test_file.write_text(code, encoding="utf-8")
            static = static_check(code)
            result = run_pytest(test_file, self.project_root, timeout=self.pytest_timeout)
            error_log = result.stdout + "\n" + result.stderr
            (self.log_dir / f"{unit.id}.repair{repair_count}.log").write_text(
                error_log, encoding="utf-8"
            )

        return {
            "unit": asdict(unit),
            "test_file": str(test_file),
            "syntax_pass": static.syntax_pass,
            "import_pass": result.returncode != 2,
            "runtime_pass": result.passed,
            "assertion_pass": result.passed,
            "repair_count": repair_count,
            "pytest_returncode": result.returncode,
            "pytest_stdout": result.stdout,
            "pytest_stderr": result.stderr,
        }

    def run(self, units: list[FocalUnit]) -> dict:
        rows = [self.run_unit(unit) for unit in units]
        results_path = self.out_dir / "results.jsonl"
        with results_path.open("w", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        summary = summarize_results(rows)
        write_json(self.out_dir / "summary.json", summary)
        return {"rows": rows, "summary": summary}
