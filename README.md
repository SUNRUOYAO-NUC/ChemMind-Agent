# ChemMind Agent

ChemMind Agent is an AI-powered computational chemistry assistant for extracting reaction conditions from literature, simulating molecules with RDKit, and producing optimization advice.

## Features

- Parse reaction information from text or PDF sources
- Simulate reactants and products with RDKit
- Generate 2D depictions and molecular descriptors
- Provide a lightweight CLI for demo and batch runs

## Quick Start

```bash
pip install -e .
chemmind demo
```

## CLI

- `chemmind demo` - run the built-in sample pipeline
- `chemmind run --input examples/sample_abstract.txt` - process a text file
- `chemmind providers` - list available LLM providers

## Tests

```bash
pytest
```
