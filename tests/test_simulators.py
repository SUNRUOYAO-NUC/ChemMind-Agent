"""Tests for molecular simulators."""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from chemmind.simulators.rdkit_simulator import RDKitSimulator


def test_compute_descriptors():
    sim = RDKitSimulator()
    result = sim.compute_descriptors("CCO")
    assert result["molecular_weight"] > 40
    assert result["num_heavy_atoms"] == 3


def test_compute_descriptors_benzene():
    sim = RDKitSimulator()
    result = sim.compute_descriptors("c1ccccc1")
    assert result["num_rings"] == 1
    assert result["logp"] > 1


def test_fingerprint():
    sim = RDKitSimulator()
    fp = sim.compute_fingerprint("c1ccccc1")
    assert fp["num_on_bits"] > 0
    assert len(fp["on_bits"]) <= 256


def test_fingerprint_similarity():
    sim = RDKitSimulator()
    result = sim.fingerprint_similarity("c1ccccc1", "c1ccccc1C")
    assert result["tanimoto"] > 0.5


def test_druglikeness():
    sim = RDKitSimulator()
    dl = sim.compute_druglikeness("CC(=O)OC1=CC=CC=C1C(=O)O")
    assert "lipinski_violations" in dl
    assert "qed" in dl


def test_simulate_molecule_no_smiles():
    sim = RDKitSimulator()
    result = sim.simulate_molecule({"name": "test"}, "output")
    assert "error" in result


def test_simulate_all_with_demo_data():
    from chemmind.extractors import DEMO_EXTRACTION
    sim = RDKitSimulator()
    results = sim.simulate_all(DEMO_EXTRACTION, "output")
    assert len(results["reactants"]) == 2
    assert len(results["products"]) == 1