"""Core pipeline orchestrator — Literature -> Extraction -> Simulation -> Analysis -> Optimization."""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Optional

from .config import get_config
from .logging_setup import get_logger
from .simulators.rdkit_simulator import RDKitSimulator
from .optimizers.heuristic_optimizer import HeuristicOptimizer

log = get_logger(__name__)


def _get_extractor():
    """Auto-detect the best available extractor."""
    cfg = get_config()
    provider = cfg.llm_provider

    if provider == "anthropic":
        from .extractors.anthropic_extractor import AnthropicExtractor
        ext = AnthropicExtractor()
        if ext.available:
            return ext
        log.info("Anthropic key not configured, trying OpenAI fallback")

    if provider in ("openai", "generic"):
        from .extractors.openai_extractor import OpenAIGenericExtractor
        ext = OpenAIGenericExtractor()
        if ext.available:
            return ext
        log.info("OpenAI key not configured, trying Ollama fallback")

    from .extractors.ollama_extractor import OllamaExtractor
    ext = OllamaExtractor()
    if ext.available:
        return ext

    log.info("No live extractor available, using built-in demo mode")
    from .extractors.openai_extractor import OpenAIGenericExtractor
    return OpenAIGenericExtractor()


def run_pipeline(
    source: str,
    is_pdf: bool = False,
    model: Optional[str] = None,
    output_dir: Optional[str] = None,
    save_json: bool = True,
) -> dict:
    """Full ChemMind pipeline.

    Args:
        source: File path or raw text.
        is_pdf: Treat source as a PDF file.
        model: Override LLM model.
        output_dir: Output directory override.
        save_json: Write result JSON to disk.

    Returns:
        Complete pipeline result dict.
    """
    cfg = get_config()
    output_dir = output_dir or cfg.output_dir
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Step 1: Parse literature
    from .pdf_parser import parse_input
    text = parse_input(source, is_pdf=is_pdf)
    log.info("Parsed literature text (%d chars)", len(text))

    # Step 2: Extract parameters via LLM
    extractor = _get_extractor()
    log.info("Extracting parameters with %s backend", extractor.name)
    extraction = extractor.extract(text, model=model)
    extraction = extractor.validate(extraction)

    # Step 3: Molecular simulation
    simulator = RDKitSimulator()
    log.info("Running molecular simulations")
    simulations = simulator.simulate_all(extraction, output_dir=output_dir)

    # Step 4: Optimization advice
    optimizer = HeuristicOptimizer()
    log.info("Generating optimization advice")
    advice = optimizer.generate_advice(extraction, simulations)

    result = {
        "pipeline": "ChemMind Agent v0.2.0",
        "timestamp": datetime.now().isoformat(),
        "extractor_used": extractor.name,
        "source_length": len(text),
        "extraction": extraction,
        "simulations": simulations,
        "advice": advice,
    }

    if save_json:
        json_path = os.path.join(output_dir, "chemind_result.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False, default=str)
        result["result_json"] = json_path
        log.info("Result saved to %s", json_path)

    return result