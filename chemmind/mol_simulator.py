"""Molecular simulation and visualization via RDKit."""

import os
from pathlib import Path
from typing import Optional


def _mol_from_smiles(smiles: str):
    """Create RDKit Mol from SMILES with error handling."""
    from rdkit import Chem
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Cannot parse SMILES: {smiles}")
    return mol


def compute_descriptors(smiles: str) -> dict:
    """Calculate molecular descriptors: MW, LogP, HBA, HBD, rotatable bonds, TPSA."""
    from rdkit import Chem
    from rdkit.Chem import Descriptors

    mol = _mol_from_smiles(smiles)
    return {
        "smiles": Chem.MolToSmiles(mol, canonical=True),
        "molecular_weight": round(Descriptors.MolWt(mol), 2),
        "logp": round(Descriptors.MolLogP(mol), 2),
        "hba": Descriptors.NumHAcceptors(mol),
        "hbd": Descriptors.NumHDonors(mol),
        "rotatable_bonds": Descriptors.NumRotatableBonds(mol),
        "tpsa": round(Descriptors.TPSA(mol), 2),
        "num_heavy_atoms": mol.GetNumHeavyAtoms(),
    }


def generate_2d_image(smiles: str, output_path: str, size: tuple = (600, 400),
                      label: Optional[str] = None) -> str:
    """Generate a 2D structure image and save to output_path. Returns the path."""
    from rdkit import Chem
    from rdkit.Chem import Draw

    mol = _mol_from_smiles(smiles)
    img = Draw.MolToImage(mol, size=size, legend=label or "")
    img.save(output_path)
    return output_path


def run_mmff_optimization(smiles: str) -> dict:
    """Generate 3D conformer and optimize with MMFF94 force field.

    Returns energy and per-atom coordinates.
    """
    from rdkit import Chem
    from rdkit.Chem import AllChem

    mol = _mol_from_smiles(smiles)
    mol = Chem.AddHs(mol)

    if AllChem.EmbedMolecule(mol, randomSeed=42) != 0:
        return {"error": "Embedding failed", "energy_kcal_mol": None, "num_conformers": 0}

    result = AllChem.MMFFOptimizeMolecule(mol)
    if isinstance(result, tuple):
        converged = result[0] == 0
    else:
        converged = result == 0

    mp = AllChem.MMFFGetMoleculeProperties(mol)
    ff = AllChem.MMFFGetMoleculeForceField(mol, mp)
    energy = ff.CalcEnergy() if ff else None
    mol = Chem.RemoveHs(mol)
    conf = mol.GetConformer()
    coords = [
        {"x": round(conf.GetAtomPosition(i).x, 4),
         "y": round(conf.GetAtomPosition(i).y, 4),
         "z": round(conf.GetAtomPosition(i).z, 4)}
        for i in range(mol.GetNumAtoms())
    ]

    return {
        "smiles": Chem.MolToSmiles(mol, canonical=True),
        "energy_kcal_mol": round(energy, 4) if energy is not None else None,
        "converged": converged,
        "num_conformers": mol.GetNumConformers(),
        "atom_count": mol.GetNumAtoms(),
        "coords_angstrom": coords,
    }


def simulate_molecule(data: dict, output_dir: str = "output") -> dict:
    """Run full simulation for one molecule: descriptors, 2D image, MMFF optimization."""
    smiles = data.get("smiles")
    name = data.get("name", "unknown")
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    result = {"name": name, "smiles": smiles}
    mol_dir = os.path.join(output_dir, "molecules")
    os.makedirs(mol_dir, exist_ok=True)

    if smiles:
        try:
            result["descriptors"] = compute_descriptors(smiles)
            safe_name = name.replace(" ", "_").replace("/", "_")
            img_path = os.path.join(mol_dir, f"{safe_name}_2d.png")
            generate_2d_image(smiles, img_path, label=name)
            result["image_2d"] = img_path
            result["mmff"] = run_mmff_optimization(smiles)
        except Exception as exc:
            result["error"] = str(exc)
    else:
        result["error"] = "No SMILES provided"

    return result


def simulate_all(extraction: dict, output_dir: str = "output") -> dict:
    """Run simulation on all reactants and products in the extraction."""
    results = {"reactants": [], "products": []}

    for entry in extraction.get("reactants", []):
        results["reactants"].append(simulate_molecule(entry, output_dir))

    for entry in extraction.get("products", []):
        results["products"].append(simulate_molecule(entry, output_dir))

    return results