# Contributing to pixcss

Thank you for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/izag8216/pixcss.git
cd pixcss
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest                    # Run all tests
pytest --cov=pixcss       # With coverage report
pytest tests/test_cli.py  # Single test file
```

## Coding Standards

- Python 3.10+ (use modern type hints)
- Follow PEP 8 (enforced by ruff)
- Keep functions under 50 lines
- All public APIs need docstrings
- Write tests for new features

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`feat/my-feature`)
3. Write tests first (TDD)
4. Ensure all tests pass (`pytest`)
5. Update documentation if needed
6. Submit PR with a clear description

## Commit Convention

Use conventional commits:

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation changes
- `test:` test additions/changes
- `refactor:` code restructuring
- `chore:` maintenance tasks

## Reporting Issues

- Use GitHub Issues
- Include Python version and OS
- Provide a minimal reproduction case
- Tag with appropriate label
