"""PDF and plain-text parsing for chemical literature."""

import re
from pathlib import Path


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract raw text from a PDF file using PyMuPDF."""
    import fitz

    doc = fitz.open(pdf_path)
    pages = []
    for page in doc:
        text = page.get_text()
        if text.strip():
            pages.append(text.strip())
    doc.close()
    return "\n\n".join(pages)


def read_text_file(file_path: str) -> str:
    """Read plain text from a .txt file."""
    return Path(file_path).read_text(encoding="utf-8")


def clean_text(raw: str) -> str:
    """Normalize whitespace and strip common PDF artifacts."""
    raw = re.sub(r"-\n", "", raw)
    raw = re.sub(r"(?<!\n)\n(?!\n)", " ", raw)
    raw = re.sub(r"\n{3,}", "\n\n", raw)
    raw = re.sub(r"[ \t]{2,}", " ", raw)
    return raw.strip()


def parse_input(source: str, is_pdf: bool = False) -> str:
    """Unified entry: parse text from PDF or plain text file, or use raw string."""
    if is_pdf:
        raw = extract_text_from_pdf(source)
    elif Path(source).exists():
        raw = read_text_file(source)
    else:
        raw = source
    return clean_text(raw)