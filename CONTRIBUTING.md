# Contributing to pylogstream

Thanks for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/shamithmylar20/pylogstream.git
cd pylogstream
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
pytest --cov=pylogstream  # with coverage
```

## Code Style

We use `ruff` for linting and `black` for formatting:

```bash
ruff check src/ tests/
black src/ tests/
mypy src/
```

## Pull Requests

1. Fork the repo and create your branch from `main`
2. Add tests for any new functionality
3. Ensure all tests pass
4. Update documentation if needed
5. Submit your PR

## Reporting Issues

Please use GitHub Issues and include:
- Python version
- pylogstream version
- Minimal reproduction case
- Expected vs actual behavior
