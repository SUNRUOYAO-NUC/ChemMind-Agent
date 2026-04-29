"""LLM-based structured extraction of reaction parameters from text."""

import json
import os
import sys
from typing import Optional

EXTRACTION_PROMPT = """You are an expert chemist AI. Extract reaction parameters from the literature text below.

Return ONLY a JSON object (no markdown, no explanation) with this exact structure:

{
  "reaction_type": "name of reaction class",
  "reactants": [
    {"name": "IUPAC or common name", "smiles": "SMILES string if inferrable", "amount_mmol": 1.0, "role": "electrophile/nucleophile/reagent"}
  ],
  "products": [
    {"name": "IUPAC or common name", "smiles": "SMILES string if inferrable"}
  ],
  "catalyst": {"name": "catalyst name", "smiles": "SMILES or null", "loading_mol_percent": 2.0},
  "solvent": "solvent name or mixture",
  "temperature_c": 80,
  "time_h": 12,
  "yield_percent": 85,
  "base": "base name or null",
  "atmosphere": "N2/Ar/air",
  "pressure": "ambient or value"
}

If a field is not found, use null. For inferred SMILES, provide best-effort standard SMILES.
The text may be in English. Focus on accuracy for the main reaction described.

Literature text:
{text}"""

SYSTEM_ROLE = "You are a precise chemical informatics AI. You output only valid JSON."

DEMO_EXTRACTION = {
    "reaction_type": "Suzuki–Miyaura cross-coupling",
    "reactants": [
        {"name": "4-bromobenzaldehyde", "smiles": "O=Cc1ccc(Br)cc1", "amount_mmol": 1.0, "role": "electrophile"},
        {"name": "phenylboronic acid", "smiles": "OB(O)c1ccccc1", "amount_mmol": 1.2, "role": "nucleophile"}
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
    "pressure": "ambient"
}


def _get_client():
    """Create an OpenAI-compatible client from environment variables."""
    from openai import OpenAI

    api_key = os.getenv("CHEMMIND_API_KEY") or os.getenv("OPENAI_API_KEY") or "sk-placeholder"
    base_url = os.getenv("CHEMMIND_BASE_URL") or os.getenv("OPENAI_BASE_URL") or "https://api.openai.com/v1"
    return OpenAI(api_key=api_key, base_url=base_url)


def extract_parameters(text: str, model: Optional[str] = None) -> dict:
    """Call LLM to extract structured reaction parameters.

    Falls back to demo mode if no valid API key is configured.
    """
    if not model:
        model = os.getenv("CHEMMIND_MODEL", "gpt-4o")

    api_key = os.getenv("CHEMMIND_API_KEY") or os.getenv("OPENAI_API_KEY", "")
    if not api_key or api_key == "sk-placeholder":
        print("[chemind] No API key set — using demo extraction result.", file=sys.stderr)
        return dict(DEMO_EXTRACTION)

    client = _get_client()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_ROLE},
            {"role": "user", "content": EXTRACTION_PROMPT.format(text=text[:10000])}
        ],
        temperature=0.1,
        max_tokens=2000,
    )

    raw = response.choices[0].message.content.strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(raw)


def validate_extraction(data: dict) -> dict:
    """Ensure required fields exist; fill missing with null."""
    defaults = {
        "reaction_type": None, "reactants": [], "products": [],
        "catalyst": None, "solvent": None, "temperature_c": None,
        "time_h": None, "yield_percent": None, "base": None,
        "atmosphere": None, "pressure": None
    }
    for k, v in defaults.items():
        data.setdefault(k, v)
    return data