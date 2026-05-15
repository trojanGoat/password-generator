# Contributing to password-generator

Thank you for your interest in contributing to password-generator! This document provides guidelines and instructions for contributing.

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- A clear, descriptive title
- Steps to reproduce the behavior
- Expected vs. actual behavior
- Environment details (Python version, OS)
- Screenshots if applicable

### Suggesting Features

Feature suggestions are welcome! Please provide:

- A clear description of the feature
- Use cases or scenarios where it would be useful
- Any potential implementation ideas

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit with clear messages (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Include docstrings for functions and classes
- Keep functions focused and small
- Add tests for new functionality

### Testing

- Run the test suite before submitting: `pytest tests/`
- Ensure all tests pass
- Add tests for new features
- Aim for good test coverage

### Documentation

- Update README.md for user-facing changes
- Add docstrings to new functions
- Keep documentation up-to-date

### Commit Messages

Follow conventional commits format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting)
- `refactor:` Code refactoring
- `test:` Adding or modifying tests
- `chore:` Maintenance tasks

Example:
```
feat: add custom passphrase separator option

- Added --separator flag for passphrase mode
- Updated tests to verify separator functionality
- Updated documentation with new flag details
```

## Development Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run tests:
   ```bash
   pytest tests/
   ```

## Questions?

If you have questions, feel free to open an issue or reach out to the maintainers.

Thank you for contributing to password-generator!
