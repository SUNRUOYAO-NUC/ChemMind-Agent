"""Anthropic Claude extractor."""

import logging
import os
from typing import Optional

from . import BaseExtractor, EXTRACTION_PROMPT, SYSTEM_ROLE

log = logging.getLogger("chemmind.extractors.anthropic")


class AnthropicExtractor(BaseExtractor):
    """Uses Anthropic Claude API for extraction."""

    name = "anthropic"

    def __init__(self, api_key: str = ""):
        self.api_key = api_key or os.getenv("CHEMMIND_API_KEY") or os.getenv("ANTHROPIC_API_KEY", "")

    @property
    def available(self) -> bool:
        return bool(self.api_key) and self.api_key != "sk-placeholder"

    def extract(self, text: str, model: Optional[str] = None) -> dict:
        if not self.available:
            log.info("No Anthropic API key configured; returning demo data")
            return self.demo_extraction()

        try:
            from anthropic import Anthropic
        except ImportError:
            log.warning("anthropic package not installed; falling back to demo")
            return self.demo_extraction()

        model = model or os.getenv("CHEMMIND_MODEL", "claude-sonnet-4-6")
        client = Anthropic(api_key=self.api_key)

        response = client.messages.create(
            model=model,
            max_tokens=2000,
            system=SYSTEM_ROLE,
            messages=[
                {"role": "user", "content": EXTRACTION_PROMPT.format(text=text[:10000])},
            ],
        )
        raw = response.content[0].text
        return self.validate(self._parse_response(raw))