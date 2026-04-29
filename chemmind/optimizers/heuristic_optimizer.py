"""Heuristic rule-based optimization advisor."""

from typing import Optional

from . import BaseOptimizer


class HeuristicOptimizer(BaseOptimizer):
    """Generates optimization suggestions from heuristic rules."""

    name = "heuristic"

    def generate_advice(self, extraction: dict, simulations: dict) -> dict:
        advice = {
            "temperature": self._temp_advice(extraction.get("temperature_c")),
            "yield": self._yield_advice(extraction.get("yield_percent")),
            "catalyst": self._catalyst_advice(extraction.get("catalyst")),
            "solvent": self._solvent_advice(extraction.get("solvent")),
            "time": self._time_advice(extraction.get("time_h")),
            "green_chemistry": self._green_advice(extraction),
            "general": [],
        }
        self._add_energy_insights(simulations, advice)
        self._add_druglikeness_insights(simulations, advice)
        return advice

    def _temp_advice(self, t_c: Optional[float]) -> str:
        if t_c is None:
            return "No temperature data — screen 25-120 C in 20 C steps."
        if t_c > 150:
            return f"High temperature ({t_c} C). Try microwave or flow chemistry."
        return f"{t_c} C is typical. +/-15 C may improve selectivity."

    def _yield_advice(self, y: Optional[float]) -> str:
        if y is None:
            return "Yield unknown — run a Design of Experiments (DoE) screen."
        if y >= 90:
            return f"Excellent yield ({y}%). Optimize for scale and cost."
        if y >= 70:
            return f"Moderate yield ({y}%). Screen catalyst/ligand combinations."
        return f"Low yield ({y}%). Systematic ligand/base/solvent screening recommended."

    def _catalyst_advice(self, cat: Optional[dict]) -> str:
        if not cat or not cat.get("name"):
            return "No catalyst data. Evaluate Pd/Ni/Cu systems."
        name = cat["name"]
        loading = cat.get("loading_mol_percent")
        if loading and loading > 10:
            return f"High loading ({loading} mol% {name}). Try 1-5 mol% with optimized ligand."
        return f"{name} is standard. Evaluate cheaper alternatives (Pd/C, Pd(OAc)2, Ni)."

    def _solvent_advice(self, solv: Optional[str]) -> str:
        if not solv:
            return "Solvent unknown. Screen polar aprotic and ethereal options."
        return f"{solv} noted. Consider greener alternatives (2-MeTHF, CPME, H2O)."

    def _time_advice(self, t: Optional[float]) -> str:
        if t is None:
            return "Reaction time unknown. Monitor by TLC/GC-MS."
        if t and t > 24:
            return f"Long time ({t} h). Try higher temperature or better catalyst."
        return f"{t} h is reasonable. Check if shorter times suffice."

    def _green_advice(self, extr: dict) -> str:
        """Green chemistry checklist."""
        solvent = (extr.get("solvent") or "").lower()
        issues = []
        if "dmf" in solvent or "dmac" in solvent or "nmp" in solvent:
            issues.append(f"{solvent} is reprotoxic — replace with 2-MeTHF or CPME")
        if "dcm" in solvent or "ch2cl2" in solvent:
            issues.append("DCM is environmentally persistent — try EtOAc or MTBE")
        cat = extr.get("catalyst") or {}
        cat_name = (cat.get("name") or "").lower()
        if "pd" in cat_name:
            issues.append("Pd is a critical raw material — explore Ni or Fe catalysis")
        if not issues:
            return "No major green chemistry concerns detected."
        return " | ".join(issues)

    def _add_energy_insights(self, sim: dict, advice: dict) -> None:
        all_energies = []
        for group_key in ("reactants", "products"):
            for entry in sim.get(group_key, []):
                mmff = entry.get("mmff", {})
                energy = mmff.get("energy_kcal_mol")
                if energy is not None:
                    all_energies.append({"name": entry["name"], "energy": energy})

        if len(all_energies) >= 2:
            sorted_mols = sorted(all_energies, key=lambda x: x["energy"])
            most_stable, least_stable = sorted_mols[0], sorted_mols[-1]
            advice["general"].append(
                f"MMFF ranking: most stable = {most_stable['name']} ({most_stable['energy']:.1f} kcal/mol), "
                f"least stable = {least_stable['name']} ({least_stable['energy']:.1f} kcal/mol)."
            )

        high_energy = [m for m in all_energies if m["energy"] and m["energy"] > 200]
        if high_energy:
            advice["general"].append(
                f"High strain in {', '.join(m['name'] for m in high_energy)}. Consider alternate routes."
            )

        if not advice["general"]:
            advice["general"].append(
                "Limited simulation data. Run DFT (ORCA/Gaussian) for reliable energetics."
            )

    def _add_druglikeness_insights(self, sim: dict, advice: dict) -> None:
        """Summarize drug-likeness for products."""
        for entry in sim.get("products", []):
            dl = entry.get("descriptors", {}).get("druglikeness")
            if dl:
                status = "pass" if dl.get("lipinski_pass") else "FAIL"
                advice["general"].append(
                    f"{entry['name']}: Lipinski {status} ({dl['lipinski_violations']} violations), "
                    f"QED={dl.get('qed', 'N/A')}"
                )