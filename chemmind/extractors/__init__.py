"""Base extractor interface for multi-provider LLM support."""

import json
from abc import ABC, abstractmethod
from typing import Optional

EXTRACTION_PROMPT = """You are an expert chemist AI. Extract reaction parameters from the literature text below.

Return ONLY a JSON object (no markdown, no explanation) with this exact structure:

{{
  "reaction_type": "name of reaction class",
  "reactants": [
    {{"name": "IUPAC or common name", "smiles": "SMILES string if inferrable", "amount_mmol": 1.0, "role": "electrophile/nucleophile/reagent"}}
  ],
  "products": [
    {{"name": "IUPAC or common name", "smiles": "SMILES string if inferrable"}}
  ],
  "catalyst": {{"name": "catalyst name", "smiles": "SMILES or null", "loading_mol_percent": 2.0}},
  "solvent": "solvent name or mixture",
  "temperature_c": 80,
  "time_h": 12,
  "yield_percent": 85,
  "base": "base name or null",
  "atmosphere": "N2/Ar/air",
  "pressure": "ambient or value"
}}

If a field is not found, use null. For inferred SMILES, provide best-effort standard SMILES.

Literature text:
{text}"""

SYSTEM_ROLE = "You are a precise chemical informatics AI. You output only valid JSON."

DEMO_EXTRACTION = {
    "reaction_type": "Suzuki-Miyaura cross-coupling",
    "reactants": [
        {"name": "4-bromobenzaldehyde", "smiles": "O=Cc1ccc(Br)cc1", "amount_mmol": 1.0, "role": "electrophile"},
        {"name": "phenylboronic acid", "smiles": "OB(O)c1ccccc1", "amount_mmol": 1.2, "role": "nucleophile"},
    ],
    "products": [
        {"name": "4-formylbiphenyl", "smiles": "O=Cc1ccc(-c2ccccc2)cc1"}
    ],
    "catalyst": {"name": "Pd(PPh3)4", "smiles": None, "loading_mol_percent": 2.0},
    "solvent": "THF/H2O (4:1)",
    "temperature_c": 80,
    "time_h": 12,
    "yield_percent": 85,
    "base": "K2CO3",
    "atmosphere": "N2",
    "pressure": "ambient",
}

DEFAULTS = {
    "reaction_type": None, "reactants": [], "products": [],
    "catalyst": None, "solvent": None, "temperature_c": None,
    "time_h": None, "yield_percent": None, "base": None,
    "atmosphere": None, "pressure": None,
}


class BaseExtractor(ABC):
    """Abstract base for LLM-backed reaction parameter extractors."""

    name: str = "base"

    @abstractmethod
    def extract(self, text: str, model: Optional[str] = None) -> dict:
        """Extract reaction parameters from literature text. Returns a validated dict."""

    @staticmethod
    def validate(data: dict) -> dict:
        """Fill missing fields with defaults."""
        for k, v in DEFAULTS.items():
            data.setdefault(k, v)
        return data

    @staticmethod
    def clean_json(raw: str) -> str:
        """Strip markdown code fences from LLM output."""
        for prefix in ("```json", "```"):
            raw = raw.removeprefix(prefix)
        return raw.removesuffix("```").strip()

    def _parse_response(self, raw: str) -> dict:
        clean = self.clean_json(raw)
        return json.loads(clean)

    @staticmethod
    def demo_extraction() -> dict:
        """Return built-in demo data when no API key is available."""
        import copy
        return copy.deepcopy(DEMO_EXTRACTION)