"""Integration tests for the pipeline."""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from chemmind.core import run_pipeline


def test_pipeline_runs_with_raw_text():
    text = "Suzuki coupling of bromobenzene with phenylboronic acid, Pd(PPh3)4 2 mol%, K2CO3, THF, 80 C, 85% yield"
    result = run_pipeline(source=text, save_json=False)
    assert "extraction" in result
    assert "simulations" in result
    assert "advice" in result


def test_pipeline_runs_with_sample_file():
    sample = Path(__file__).parent.parent / "examples" / "sample_abstract.txt"
    result = run_pipeline(source=str(sample), save_json=False)
    extr = result["extraction"]
    assert extr["reaction_type"] is not None
    assert any(r.get("smiles") for r in extr["reactants"])
    assert len(result["simulations"]["reactants"]) >= 1