# 🤝 Contributing to DevToolKit-CLI

Thank you for your interest in contributing to DevToolKit-CLI! This document provides guidelines for contributing.

## 📋 How to Contribute

### Reporting Bugs
1. Check if the issue has already been reported in [Issues](https://github.com/gitstq/DevToolKit-CLI/issues)
2. If not, create a new issue with:
   - Clear description of the bug
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment info (OS, Python version)

### Suggesting Features
1. Open an issue with the `[Feature Request]` label
2. Describe the feature and its use case
3. Explain why it would be useful

### Submitting Code
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write code following existing style
4. Add tests for new functionality
5. Ensure all tests pass (`python -m unittest discover tests`)
6. Commit with conventional commit messages
7. Push to your branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## 📝 Commit Message Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Build process/tooling changes

## 🧪 Development Setup

```bash
# Clone the repo
git clone https://github.com/gitstq/DevToolKit-CLI.git
cd DevToolKit-CLI

# Run tests
python -m unittest discover tests -v

# Run directly
python -m devtoolkit
```

## 📄 Code Style

- Follow PEP 8
- Use meaningful variable/function names
- Add docstrings to all public functions
- Keep functions focused and small
- Zero external dependencies policy

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.
