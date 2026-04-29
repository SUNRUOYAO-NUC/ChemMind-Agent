"""Optimization suggestion engine based on simulation results and literature data."""

from typing import Optional


def _temp_advice(t_c: Optional[float]) -> str:
    if t_c is None:
        return "No temperature data — consider screening 25–120 °C in 20 °C steps."
    if t_c > 150:
        return f"Reaction runs at {t_c} °C (high). Evaluate microwave heating or flow chemistry to reduce thermal degradation."
    return f"Current temperature {t_c} °C is in a typical range. ±15 °C screening may improve selectivity."


def _yield_advice(yield_pct: Optional[float]) -> str:
    if yield_pct is None:
        return "Yield not reported — use design-of-experiment (DoE) to optimize."
    if yield_pct >= 90:
        return f"Yield is excellent ({yield_pct}%). Focus on scalability and cost reduction."
    if yield_pct >= 70:
        return f"Yield is moderate ({yield_pct}%). Consider catalyst/ligand screening or solvent tweaks."
    return f"Yield is low ({yield_pct}%). Screen ligands, bases, and solvents systematically."


def _catalyst_advice(catalyst: Optional[dict]) -> str:
    if not catalyst or not catalyst.get("name"):
        return "No catalyst specified — consider Pd, Ni, or Cu systems depending on coupling type."
    name = catalyst["name"]
    loading = catalyst.get("loading_mol_percent")
    if loading and loading > 10:
        return f"Catalyst loading is high ({loading} mol% {name}). Try 1–5 mol% with optimized ligand."
    return f"Catalyst {name} is a standard choice. Evaluate cheaper alternatives (e.g., Pd/C, Pd(OAc)2)."


def _solvent_advice(solvent: Optional[str]) -> str:
    if not solvent:
        return "Solvent not specified — screen polar aprotic (DMF, DMSO, MeCN) and ethereal (THF, dioxane) options."
    return f"Solvent {solvent} noted. Greener alternatives (2-MeTHF, CPME, water) could be tested."


def generate_advice(extraction: dict, simulations: dict) -> dict:
    """Produce optimization advice for each parameter category."""

    advice = {
        "temperature": _temp_advice(extraction.get("temperature_c")),
        "yield": _yield_advice(extraction.get("yield_percent")),
        "catalyst": _catalyst_advice(extraction.get("catalyst")),
        "solvent": _solvent_advice(extraction.get("solvent")),
        "time": _time_advice(extraction.get("time_h")),
        "general": [],
    }

    _add_energy_insights(simulations, advice)

    return advice


def _time_advice(time_h: Optional[float]) -> str:
    if time_h is None:
        return "Reaction time unknown — monitor by TLC/GC-MS and stop at full conversion."
    if time_h > 24:
        return f"Long reaction time ({time_h} h). Consider higher temperature, better catalyst, or flow setup."
    return f"Reaction time ({time_h} h) is reasonable. Check if shorter times suffice."


def _add_energy_insights(simulations: dict, advice: dict) -> None:
    """Add MMFF energy-based insights to general advice."""
    all_energies = []
    for group_key in ("reactants", "products"):
        for entry in simulations.get(group_key, []):
            mmff = entry.get("mmff", {})
            energy = mmff.get("energy_kcal_mol")
            if energy is not None:
                all_energies.append({"name": entry["name"], "energy": energy})

    if len(all_energies) >= 2:
        sorted_mols = sorted(all_energies, key=lambda x: x["energy"])
        most_stable = sorted_mols[0]
        least_stable = sorted_mols[-1]
        advice["general"].append(
            f"MMFF energy ranking: most stable is {most_stable['name']} "
            f"({most_stable['energy']:.1f} kcal/mol), least stable is {least_stable['name']} "
            f"({least_stable['energy']:.1f} kcal/mol). Thermodynamic driving force favors product formation."
        )

    high_energy = [m for m in all_energies if m["energy"] and m["energy"] > 200]
    if high_energy:
        advice["general"].append(
            f"High strain energy detected in {', '.join(m['name'] for m in high_energy)}. "
            "Consider alternative synthetic routes."
        )

    if not advice["general"]:
        advice["general"].append(
            "Simulation data is limited. Run DFT geometry optimization (e.g., ORCA, Gaussian) "
            "for more reliable energy comparisons."
        )