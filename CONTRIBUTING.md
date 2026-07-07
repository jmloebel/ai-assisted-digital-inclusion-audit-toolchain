# Contributing Guidelines

Thank you for your interest in contributing to the AI-Assisted Digital Inclusion Audit Toolchain!

## Getting Started

1. Fork the repository
2. Clone your fork locally:
   ```bash
   git clone https://github.com/jmloebel/ai-assisted-digital-inclusion-audit-toolchain.git
   cd ai-assisted-digital-inclusion-audit-toolchain
   ```
3. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   python3 -m pip install --upgrade pip
   python3 -m pip install -e ".[dev]"
   ```

## Making Changes

1. Create a new branch for your feature or fix:
   ```bash
   git checkout -b feature/my-feature
   ```

2. Make your changes and commit them:
   ```bash
   git commit -am "Add my feature"
   ```

3. Push to your fork:
   ```bash
   git push origin feature/my-feature
   ```

4. Submit a Pull Request on GitHub

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add comments for complex logic
- Include docstrings for functions and classes
- Use type hints where applicable
- Do not commit scraped media, compiled corpora, local model files, or other generated research data.

## Commit Messages

- Use clear, descriptive commit messages
- Use present tense: "Add feature" not "Added feature"
- Reference issues when applicable: "Fixes #123"

## Reporting Issues

When reporting bugs, please include:
- Python version
- OS and version
- Exact command you ran
- Error message or unexpected behavior
- Steps to reproduce the issue

## Suggested Improvements

- Support for additional OCR engines
- Performance optimizations
- Support for other social media platforms
- Better error handling and validation
- Additional unit tests
- Documentation improvements

## Questions?

Feel free to open an issue or discussion if you have questions about the project.

Thank you for contributing!
