"""Ollama (local LLM) extractor — no API key needed."""

import logging
import os
from typing import Optional

from . import BaseExtractor, EXTRACTION_PROMPT

log = logging.getLogger("chemmind.extractors.ollama")


class OllamaExtractor(BaseExtractor):
    """Uses a local Ollama instance for extraction. No API key required."""

    name = "ollama"

    def __init__(self, host: Optional[str] = None, model: Optional[str] = None):
        self.host = host or os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self.default_model = model or os.getenv("CHEMMIND_MODEL", "llama3.1")

    @property
    def available(self) -> bool:
        try:
            import ollama
            return True
        except ImportError:
            return False

    def extract(self, text: str, model: Optional[str] = None) -> dict:
        if not self.available:
            log.warning("ollama package not installed; falling back to demo")
            return self.demo_extraction()

        import ollama

        model = model or self.default_model
        response = ollama.chat(
            model=model,
            messages=[
                {"role": "user", "content": EXTRACTION_PROMPT.format(text=text[:10000])},
            ],
            options={"temperature": 0.1},
        )
        raw = response["message"]["content"]
        return self.validate(self._parse_response(raw))