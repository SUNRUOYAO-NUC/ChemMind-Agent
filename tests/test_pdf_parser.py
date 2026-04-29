"""Tests for PDF/text parser."""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from chemmind.pdf_parser import parse_input, clean_text


def test_clean_text_normalizes_whitespace():
    raw = "Suzuki coupling  \n  of\nbromobenzaldehyde"
    cleaned = clean_text(raw)
    assert "\t" not in cleaned
    assert "  " not in cleaned


def test_clean_text_joins_hyphenated_line_breaks():
    raw = "bromo-\nbenzaldehyde"
    cleaned = clean_text(raw)
    assert "bromobenzaldehyde" in cleaned


def test_parse_input_from_text_file():
    sample = Path(__file__).parent.parent / "examples" / "sample_abstract.txt"
    result = parse_input(str(sample))
    assert "Suzuki" in result
    assert "4-bromobenzaldehyde" in result
    assert "85%" in result


def test_parse_input_from_raw_string():
    result = parse_input("Heck reaction with Pd(OAc)2, 100 C, 78% yield")
    assert "Heck reaction" in result
    assert "Pd(OAc)2" in result