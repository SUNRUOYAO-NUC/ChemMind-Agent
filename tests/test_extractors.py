"""Tests for LLM extractors."""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from chemmind.extractors.openai_extractor import OpenAIGenericExtractor
from chemmind.extractors import BaseExtractor, DEMO_EXTRACTION


def test_demo_extraction_has_all_fields():
    data = BaseExtractor.demo_extraction()
    required = {"reaction_type", "reactants", "products", "catalyst",
                "solvent", "temperature_c", "time_h", "yield_percent"}
    for key in required:
        assert key in data, f"Missing field: {key}"


def test_validate_fills_missing_fields():
    incomplete = {"reaction_type": "Suzuki"}
    result = BaseExtractor.validate(incomplete)
    assert result["reactants"] == []
    assert result["temperature_c"] is None
    assert result["reaction_type"] == "Suzuki"


def test_clean_json_strips_markdown():
    raw = "```json\n{\"key\": 1}\n```"
    assert BaseExtractor.clean_json(raw) == '{"key": 1}'


def test_openai_extractor_demo_fallback():
    ext = OpenAIGenericExtractor(api_key="sk-placeholder")
    assert not ext.available
    result = ext.extract("Suzuki coupling")
    assert result["reaction_type"] == DEMO_EXTRACTION["reaction_type"]