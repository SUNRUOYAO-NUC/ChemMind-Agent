"""Streamlit web UI for ChemMind Agent."""

import json
import os
import sys
import tempfile
from pathlib import Path

try:
    import streamlit as st
except ImportError:
    print("Install streamlit: pip install streamlit", file=sys.stderr)
    sys.exit(1)

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from chemmind.core import run_pipeline
from chemmind.extractors import DEMO_EXTRACTION


st.set_page_config(page_title="ChemMind Agent", page_icon="🧪", layout="wide")
st.title("🧪 ChemMind Agent")
st.caption("AI-Powered Computational Chemistry — Literature to Optimization")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    llm_provider = st.selectbox("LLM Provider", ["auto (demo fallback)", "openai", "anthropic", "ollama"])
    llm_model = st.text_input("Model", value="gpt-4o", help="Override the default model")
    api_key = st.text_input("API Key", type="password", help="Leave blank to use env var or demo mode")

    st.divider()
    st.caption("Set environment variables: CHEMMIND_API_KEY, CHEMMIND_MODEL, CHEMMIND_PROVIDER")

# Main input area
tab1, tab2 = st.tabs(["Paste Text", "Upload PDF"])

input_text = ""

with tab1:
    input_text = st.text_area(
        "Paste chemical literature abstract or experimental section:",
        height=250,
        placeholder="Suzuki-Miyaura cross-coupling of 4-bromobenzaldehyde (1.0 mmol) with phenylboronic acid..."
    )

with tab2:
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            pdf_path = tmp.name
        st.success(f"Uploaded: {uploaded_file.name}")

if st.button("Run Pipeline", type="primary", use_container_width=True):
    if not input_text and not uploaded_file:
        st.warning("Please paste text or upload a PDF.")
    else:
        with st.spinner("Running ChemMind pipeline..."):
            if api_key:
                os.environ["CHEMMIND_API_KEY"] = api_key
            if llm_provider != "auto (demo fallback)":
                os.environ["CHEMMIND_PROVIDER"] = llm_provider
            if llm_model:
                os.environ["CHEMMIND_MODEL"] = llm_model

            source = pdf_path if uploaded_file else input_text
            is_pdf = bool(uploaded_file)

            result = run_pipeline(source=source, is_pdf=is_pdf, output_dir="output")

        st.success("Pipeline complete!")

        # Extraction results
        st.subheader("📋 Extracted Reaction Parameters")
        extr = result["extraction"]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Reaction Type", extr.get("reaction_type", "N/A"))
            st.metric("Temperature (C)", extr.get("temperature_c", "N/A"))
            st.metric("Time (h)", extr.get("time_h", "N/A"))
        with col2:
            st.metric("Yield (%)", extr.get("yield_percent", "N/A"))
            st.metric("Solvent", extr.get("solvent", "N/A"))
            st.metric("Base", extr.get("base", "N/A"))
        with col3:
            cat = extr.get("catalyst", {}) or {}
            st.metric("Catalyst", cat.get("name", "N/A"))
            st.metric("Atmosphere", extr.get("atmosphere", "N/A"))

        # Reactants & Products
        st.subheader("🧬 Molecules")
        for mol in extr.get("reactants", []):
            st.markdown(f"**Reactant:** {mol.get('name')} — `{mol.get('smiles', '?')}`")
        for mol in extr.get("products", []):
            st.markdown(f"**Product:** {mol.get('name')} — `{mol.get('smiles', '?')}`")

        # Simulation results
        st.subheader("🔬 Simulation Results")
        sim = result["simulations"]
        for group, emoji in (("reactants", "⚗️"), ("products", "🧪")):
            for mol in sim.get(group, []):
                with st.expander(f"{emoji} {mol['name']}"):
                    if mol.get("error"):
                        st.error(mol["error"])
                        continue
                    desc = mol.get("descriptors", {})
                    c1, c2 = st.columns(2)
                    with c1:
                        st.write("**Descriptors**")
                        st.json({
                            "MW": desc.get("molecular_weight"),
                            "LogP": desc.get("logp"),
                            "HBA/HBD": f"{desc.get('hba')}/{desc.get('hbd')}",
                            "TPSA": desc.get("tpsa"),
                        })
                    with c2:
                        mmff = mol.get("mmff", {})
                        if mmff.get("energy_kcal_mol"):
                            st.metric("MMFF Energy", f"{mmff['energy_kcal_mol']} kcal/mol")
                        img = mol.get("image_2d")
                        if img and os.path.exists(img):
                            st.image(img, caption=mol["name"])

        # Advice
        st.subheader("💡 Optimization Advice")
        advice = result["advice"]
        for cat, tip in advice.items():
            if cat == "general":
                for g in tip:
                    st.info(g)
            else:
                st.write(f"**{cat.replace('_', ' ').title()}:** {tip}")

        # JSON download
        st.download_button(
            "Download Full Result (JSON)",
            data=json.dumps(result, indent=2, ensure_ascii=False, default=str),
            file_name="chemind_result.json",
            mime="application/json",
        )

        if uploaded_file:
            os.unlink(pdf_path)