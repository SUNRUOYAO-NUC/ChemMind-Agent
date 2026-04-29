# Contributing to ChemMind Agent

Thanks for your interest in contributing!

## Getting Started

```bash
git clone https://github.com/chemmind/chemmind-agent
cd chemmind-agent
pip install -e ".[all]"
```

## Development Setup

```bash
pip install -e ".[all]"
pip install pytest ruff pre-commit
pre-commit install
```

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
chemmind/
  extractors/    LLM backends (OpenAI, Anthropic, Ollama)
  simulators/    Molecular simulation (RDKit)
  optimizers/    Optimization advisors
  web/           Streamlit UI
  core.py        Pipeline orchestrator
  cli.py         Command-line interface
  config.py      Configuration management
  pdf_parser.py  Literature parsing
```

## Adding a New Extractor

1. Create a new file in `chemmind/extractors/`
2. Subclass `BaseExtractor` and implement `extract(text, model) -> dict`
3. Set `name` and `available` property
4. Register in `chemmind/core.py:_get_extractor()`

## Adding a New Simulator

1. Create a new file in `chemmind/simulators/`
2. Subclass `BaseSimulator` and implement the abstract methods

## Pull Request Guidelines

- Add tests for new functionality
- Keep dependencies minimal — use optional extras
- Follow existing code style
- Update pyproject.toml if adding new optional dependencies