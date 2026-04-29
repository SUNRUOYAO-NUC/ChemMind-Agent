"""Central configuration for ChemMind Agent."""

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ChemMindConfig:
    """All ChemMind settings, populated from env vars with sensible defaults."""

    # LLM
    llm_provider: str = field(default_factory=lambda: os.getenv("CHEMMIND_PROVIDER", "openai"))
    llm_model: str = field(default_factory=lambda: os.getenv("CHEMMIND_MODEL", "gpt-4o"))
    llm_api_key: str = field(default_factory=lambda: os.getenv("CHEMMIND_API_KEY", ""))
    llm_base_url: Optional[str] = field(default_factory=lambda: os.getenv("CHEMMIND_BASE_URL") or None)

    # Output
    output_dir: str = field(default_factory=lambda: os.getenv("CHEMMIND_OUTPUT_DIR", "output"))

    # Logging
    log_level: str = field(default_factory=lambda: os.getenv("CHEMMIND_LOG_LEVEL", "INFO"))

    # Simulation
    generate_2d_images: bool = True
    run_mmff: bool = True
    compute_fingerprints: bool = True

    @property
    def has_api_key(self) -> bool:
        """Check if any real API key is configured (not placeholder)."""
        if self.llm_api_key and self.llm_api_key not in ("sk-placeholder", ""):
            return True
        # Check provider-specific env vars
        provider_keys = {
            "openai": "OPENAI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY",
        }
        env_var = provider_keys.get(self.llm_provider)
        if env_var:
            val = os.getenv(env_var, "")
            return bool(val) and val not in ("sk-placeholder", "")
        return False


_config: Optional[ChemMindConfig] = None


def get_config() -> ChemMindConfig:
    """Get the global config singleton."""
    global _config
    if _config is None:
        _config = ChemMindConfig()
    return _config


def reset_config() -> None:
    """Reset config (useful for testing)."""
    global _config
    _config = None