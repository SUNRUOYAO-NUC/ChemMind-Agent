"""Interface for expandable molecular simulators."""

from abc import ABC, abstractmethod
from typing import Optional


class BaseSimulator(ABC):
    """Abstract base for molecular simulation backends."""

    name: str = "base"

    @abstractmethod
    def compute_descriptors(self, smiles: str) -> dict:
        """Compute molecular descriptors from SMILES."""

    @abstractmethod
    def generate_2d_image(self, smiles: str, output_path: str,
                          size: tuple = (600, 400), label: Optional[str] = None) -> str:
        """Render 2D structure image to file."""

    @abstractmethod
    def optimize_geometry(self, smiles: str) -> dict:
        """Generate 3D conformer and minimize energy."""

    def simulate_molecule(self, entry: dict, output_dir: str = "output") -> dict:
        """Full simulation for one molecule. Entry must have 'name' and 'smiles'."""
        import os
        from pathlib import Path

        name = entry.get("name", "unknown")
        smiles = entry.get("smiles")
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        mol_dir = os.path.join(output_dir, "molecules")
        os.makedirs(mol_dir, exist_ok=True)

        result = {"name": name, "smiles": smiles}

        if not smiles:
            result["error"] = "No SMILES provided"
            return result

        try:
            result["descriptors"] = self.compute_descriptors(smiles)
            safe_name = name.replace(" ", "_").replace("/", "_")
            img_path = os.path.join(mol_dir, f"{safe_name}_2d.png")
            self.generate_2d_image(smiles, img_path, label=name)
            result["image_2d"] = img_path
            result["mmff"] = self.optimize_geometry(smiles)
        except Exception as exc:
            result["error"] = str(exc)

        return result

    def simulate_all(self, extraction: dict, output_dir: str = "output") -> dict:
        """Run simulation on all reactants and products."""
        results = {"reactants": [], "products": []}
        for entry in extraction.get("reactants", []):
            results["reactants"].append(self.simulate_molecule(entry, output_dir))
        for entry in extraction.get("products", []):
            results["products"].append(self.simulate_molecule(entry, output_dir))
        return results