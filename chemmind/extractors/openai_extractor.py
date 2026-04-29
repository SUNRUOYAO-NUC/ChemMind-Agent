"""OpenAI-compatible extractor."""

import logging
import os
from typing import Optional

from . import BaseExtractor, EXTRACTION_PROMPT, SYSTEM_ROLE

log = logging.getLogger("chemmind.extractors.openai")


class OpenAIGenericExtractor(BaseExtractor):
    """Works with OpenAI and any OpenAI-compatible API (vLLM, DeepSeek, etc.)."""

    name = "openai"

    def __init__(self, api_key: str = "", base_url: Optional[str] = None):
        self.api_key = api_key or os.getenv("CHEMMIND_API_KEY") or os.getenv("OPENAI_API_KEY", "")
        self.base_url = base_url or os.getenv("CHEMMIND_BASE_URL") or os.getenv("OPENAI_BASE_URL")

    @property
    def available(self) -> bool:
        """Check if API key is configured and not placeholder."""
        return bool(self.api_key) and self.api_key != "sk-placeholder"

    def extract(self, text: str, model: Optional[str] = None) -> dict:
        if not self.available:
            log.info("No API key configured; returning demo data")
            return self.demo_extraction()

        try:
            from openai import OpenAI
        except ImportError:
            log.warning("openai package not installed; falling back to demo")
            return self.demo_extraction()

        model = model or os.getenv("CHEMMIND_MODEL", "gpt-4o")
        kwargs = {"api_key": self.api_key}
        if self.base_url:
            kwargs["base_url"] = self.base_url

        client = OpenAI(**kwargs)
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_ROLE},
                {"role": "user", "content": EXTRACTION_PROMPT.format(text=text[:10000])},
            ],
            temperature=0.1,
            max_tokens=2000,
        )
        raw = response.choices[0].message.content or "{}"
        return self.validate(self._parse_response(raw))