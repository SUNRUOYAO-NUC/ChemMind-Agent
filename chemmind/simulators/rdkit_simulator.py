"""RDKit-powered molecular simulation with fingerprints and drug-likeness."""

import os
from pathlib import Path
from typing import Optional

from . import BaseSimulator


def _mol_from_smiles(smiles: str):
    """Safe SMILES -> Mol conversion."""
    from rdkit import Chem
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Cannot parse SMILES: {smiles}")
    return mol


class RDKitSimulator(BaseSimulator):
    """Full RDKit simulator: descriptors, 2D images, MMFF optimization, fingerprints."""

    name = "rdkit"

    # ---- Descriptors ----

    def compute_descriptors(self, smiles: str) -> dict:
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
            "num_rings": Descriptors.RingCount(mol),
            "fraction_csp3": round(Descriptors.FractionCSP3(mol), 3),
        }

    # ---- 2D Image ----

    def generate_2d_image(self, smiles: str, output_path: str,
                          size: tuple = (600, 400), label: Optional[str] = None) -> str:
        from rdkit.Chem import Draw

        mol = _mol_from_smiles(smiles)
        img = Draw.MolToImage(mol, size=size, legend=label or "")
        img.save(output_path)
        return output_path

    # ---- Geometry Optimization ----

    def optimize_geometry(self, smiles: str) -> dict:
        from rdkit import Chem
        from rdkit.Chem import AllChem

        mol = _mol_from_smiles(smiles)
        mol = Chem.AddHs(mol)

        if AllChem.EmbedMolecule(mol, randomSeed=42) != 0:
            return {"error": "Embedding failed", "energy_kcal_mol": None, "num_conformers": 0}

        result = AllChem.MMFFOptimizeMolecule(mol)
        converged = result == 0 if isinstance(result, int) else result[0] == 0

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

    # ---- Fingerprints ----

    def compute_fingerprint(self, smiles: str, radius: int = 2, nbits: int = 2048) -> dict:
        """Morgan (ECFP) fingerprint as bit vector."""
        from rdkit import Chem
        from rdkit.Chem import AllChem

        mol = _mol_from_smiles(smiles)
        fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius=radius, nBits=nbits)
        on_bits = list(fp.GetOnBits())
        return {
            "type": f"morgan_r{radius}_{nbits}",
            "num_on_bits": len(on_bits),
            "on_bits": on_bits[:256],
        }

    def fingerprint_similarity(self, smiles_a: str, smiles_b: str) -> dict:
        """Tanimoto similarity between two molecules."""
        from rdkit.Chem import MACCSkeys
        from rdkit import DataStructs

        mol_a = _mol_from_smiles(smiles_a)
        mol_b = _mol_from_smiles(smiles_b)
        fp_a = MACCSkeys.GenMACCSKeys(mol_a)
        fp_b = MACCSkeys.GenMACCSKeys(mol_b)
        tanimoto = DataStructs.TanimotoSimilarity(fp_a, fp_b)
        return {"tanimoto": round(tanimoto, 4), "fingerprint_type": "maccs"}

    # ---- Drug-likeness ----

    def compute_druglikeness(self, smiles: str) -> dict:
        """Lipinski Rule of 5 + QED score."""
        from rdkit import Chem
        from rdkit.Chem import Descriptors, QED

        mol = _mol_from_smiles(smiles)
        mw = Descriptors.MolWt(mol)
        logp = Descriptors.MolLogP(mol)
        hba = Descriptors.NumHAcceptors(mol)
        hbd = Descriptors.NumHDonors(mol)
        rot = Descriptors.NumRotatableBonds(mol)
        tpsa = Descriptors.TPSA(mol)

        violations = sum([
            mw > 500,
            logp > 5,
            hba > 10,
            hbd > 5,
        ])

        return {
            "lipinski_violations": violations,
            "lipinski_pass": violations < 2,
            "qed": round(QED.qed(mol), 3),
            "mw": round(mw, 2),
            "logp": round(logp, 2),
            "hba": hba,
            "hbd": hbd,
            "rotatable_bonds": rot,
            "tpsa": round(tpsa, 2),
        }