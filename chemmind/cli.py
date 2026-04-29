"""Command-line interface for ChemMind Agent."""

import argparse
import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .config import get_config
from .core import run_pipeline

console = Console()


def cmd_run(args):
    """Execute the full ChemMind pipeline."""
    source = args.input
    is_pdf = source.lower().endswith(".pdf")

    console.print(Panel.fit(
        "[bold cyan]ChemMind Agent[/bold cyan] -- AI Computational Chemistry Pipeline\n"
        "[dim]Literature -> Extraction -> Simulation -> Analysis -> Optimization[/dim]",
        border_style="cyan"
    ))

    console.print(f"\n[bold]Step 1:[/bold] Parsing input from [yellow]{source}[/yellow]...")

    if args.provider:
        import os
        os.environ["CHEMMIND_PROVIDER"] = args.provider

    result = run_pipeline(
        source=source,
        is_pdf=is_pdf,
        model=args.model or None,
        output_dir=args.output_dir,
        save_json=True,
    )

    _print_extraction(result["extraction"])
    _print_simulations(result["simulations"])
    _print_advice(result["advice"])

    json_path = result.get("result_json")
    if json_path:
        console.print(f"\n[green]Full result saved to:[/green] {json_path}")
    console.print(f"\n[dim]Extractor used: {result.get('extractor_used', 'unknown')}[/dim]")
    console.print("[bold green]Pipeline complete.[/bold green]\n")


def cmd_list_providers(_args):
    """List available LLM providers and their status."""
    cfg = get_config()

    providers = {
        "openai": ("OpenAI / compatible API", "CHEMMIND_API_KEY or OPENAI_API_KEY"),
        "anthropic": ("Anthropic Claude", "CHEMMIND_API_KEY or ANTHROPIC_API_KEY"),
        "ollama": ("Ollama (local)", "ollama package installed"),
    }

    t = Table(title="Available LLM Providers")
    t.add_column("Provider", style="cyan")
    t.add_column("Description")
    t.add_column("Status", style="green")

    for name, (desc, req) in providers.items():
        available = False
        if name == "openai":
            from .extractors.openai_extractor import OpenAIGenericExtractor
            ext = OpenAIGenericExtractor()
            available = ext.available
        elif name == "anthropic":
            from .extractors.anthropic_extractor import AnthropicExtractor
            ext = AnthropicExtractor()
            available = ext.available
        elif name == "ollama":
            from .extractors.ollama_extractor import OllamaExtractor
            ext = OllamaExtractor()
            available = ext.available

        t.add_row(name, desc, "Available" if available else f"Requires: {req}")

    console.print(t)


def _print_extraction(extr: dict):
    t = Table(title="Extracted Reaction Parameters", title_style="bold yellow")
    t.add_column("Field", style="cyan")
    t.add_column("Value", style="white")

    for key in ("reaction_type", "solvent", "temperature_c", "time_h",
                "yield_percent", "base", "atmosphere", "pressure"):
        val = extr.get(key)
        t.add_row(key, str(val) if val is not None else "-")

    catalyst = extr.get("catalyst")
    if catalyst:
        t.add_row("catalyst", f"{catalyst.get('name', '?')} ({catalyst.get('loading_mol_percent', '?')} mol%)")

    for i, r in enumerate(extr.get("reactants", [])):
        t.add_row(f"reactant[{i}]", f"{r.get('name')} -- {r.get('smiles', 'no SMILES')}")
    for i, p in enumerate(extr.get("products", [])):
        t.add_row(f"product[{i}]", f"{p.get('name')} -- {p.get('smiles', 'no SMILES')}")

    console.print(t)


def _print_simulations(sim: dict):
    console.print("\n[bold]Step 2-3:[/bold] Simulation results")

    for group, label_color in (("reactants", "blue"), ("products", "green")):
        entries = sim.get(group, [])
        if not entries:
            continue
        for mol in entries:
            name = mol["name"]
            if mol.get("error"):
                console.print(f"  [{label_color}]{name}[/{label_color}]: [red]{mol['error']}[/red]")
                continue

            desc = mol.get("descriptors", {})
            console.print(f"\n  [bold {label_color}]{name}[/bold {label_color}] -- {desc.get('smiles', '?')}")

            dt = Table(show_header=False, box=None, padding=0)
            dt.add_column(style="dim")
            dt.add_column()
            for k in ("molecular_weight", "logp", "hba", "hbd", "rotatable_bonds", "tpsa"):
                dt.add_row(k, str(desc.get(k, "-")))
            console.print(dt)

            mmff = mol.get("mmff", {})
            if mmff.get("energy_kcal_mol") is not None:
                con = "converged" if mmff.get("converged") else "not converged"
                console.print(f"  MMFF energy: {mmff['energy_kcal_mol']} kcal/mol ({con})")

            img = mol.get("image_2d", "")
            if img:
                console.print(f"  2D structure: {img}")


def _print_advice(advice: dict):
    console.print("\n[bold]Step 4:[/bold] Optimization Advice")
    for category, tip in advice.items():
        if category == "general":
            for g in tip:
                console.print(f"  [yellow]- {g}[/yellow]")
        else:
            console.print(f"  [bold]{category.replace('_', ' ').title()}[/bold]: {tip}")


def main():
    parser = argparse.ArgumentParser(
        description="ChemMind Agent -- AI-powered computational chemistry assistant",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  chemmind demo
  chemmind run --input examples/sample_abstract.txt
  chemmind run --input paper.pdf --provider anthropic
  chemmind run --input "Suzuki coupling ... 85% yield"
  chemmind providers
        """
    )
    sub = parser.add_subparsers(dest="command")

    run_parser = sub.add_parser("run", help="Execute full pipeline")
    run_parser.add_argument("--input", "-i", required=True, help="PDF file, text file, or raw text")
    run_parser.add_argument("--model", "-m", help="LLM model name override")
    run_parser.add_argument("--provider", "-p", choices=["openai", "anthropic", "ollama"],
                            help="LLM provider (default: auto-detect)")
    run_parser.add_argument("--output-dir", "-o", default="output", help="Output directory")
    run_parser.set_defaults(func=cmd_run)

    demo_parser = sub.add_parser("demo", help="Run pipeline with built-in demo (no API key needed)")
    demo_parser.add_argument("--output-dir", "-o", default="output", help="Output directory")
    demo_parser.set_defaults(func=cmd_demo)

    sub.add_parser("providers", help="List available LLM providers").set_defaults(func=cmd_list_providers)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    args.func(args)


def cmd_demo(args):
    sample_path = Path(__file__).parent.parent / "examples" / "sample_abstract.txt"
    args.input = str(sample_path)
    args.model = None
    args.provider = None
    cmd_run(args)


if __name__ == "__main__":
    main()