from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from llm_testgen.context import load_focal_units
from llm_testgen.evaluator import static_check


def test_load_focal_units():
    units = load_focal_units(ROOT / "data" / "focal_units.jsonl")
    assert len(units) >= 3
    assert units[0].id == "generator_forward"


def test_static_check_detects_assert_and_import():
    code = "import torch\n\ndef test_x():\n    assert torch.tensor([1]).numel() == 1\n"
    metrics = static_check(code)
    assert metrics.syntax_pass
    assert metrics.has_import
    assert metrics.has_assert
