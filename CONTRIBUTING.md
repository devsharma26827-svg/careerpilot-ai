# Contributing to CareerPilot AI

Thank you for your interest in contributing to **CareerPilot AI**! We welcome and appreciate contributions of all kinds, including bug reports, documentation improvements, feature requests, and code contributions.

Please review these guidelines to ensure a smooth contribution process.

---

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Please report any unacceptable behavior to **conduct@careerpilot.ai**.

---

## How Can I Contribute?

### 1. Reporting Bugs
- Search existing issues to ensure the bug hasn't already been reported.
- If it's a new bug, open an issue using the **Bug Report** template.
- Provide a clear summary, steps to reproduce, expected behavior, and screenshots if applicable.

### 2. Suggesting Enhancements
- Search existing issues to see if your enhancement has been suggested.
- If it is new, open an issue using the **Feature Request** template.
- Explain the feature's value, how it should work, and any alternatives you considered.

### 3. Submitting Code Changes
- Look for issues labeled `good first issue` or `help wanted` if you're looking for a place to start.
- Fork the repository and create a branch from `main`.
- Follow the branching model and coding standards detailed below.

---

## Development Setup

1. **Fork and Clone**:
   ```bash
   git clone https://github.com/your-username/careerpilot-ai.git
   cd careerpilot-ai
   ```

2. **Set Up Virtual Environment**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
   Add your development keys (Gemini API keys, custom configs) in `.env`.

5. **Run Django Database Migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Start Local Development Server**:
   ```bash
   python manage.py runserver
   ```

---

## Coding Standards

- **Python Styling**: Follow PEP 8 guidelines. We recommend using `black` or `flake8` for formatting and linting.
- **Imports**: Organize imports logically (standard library first, then third-party libraries, then local project modules).
- **Docstrings**: Write descriptive docstrings and comments for all new classes, views, and utility methods.

---

## Pull Request Guidelines

Before submitting a Pull Request (PR), please verify:
1. All unit tests pass.
2. Code is properly linted and formatted.
3. Your commits follow the semantic conventions (see below).
4. You have filled out the **Pull Request Template** completely.

### Branching Model
- `main` - Production branch. All code must be stable.
- `dev` - Integration branch. Features are merged here first.
- Feature branches - Prefix with `feature/` (e.g., `feature/add-roadmap-export`).
- Bugfix branches - Prefix with `bugfix/` (e.g., `bugfix/fix-quota-overflow`).

### Commit Message Guidelines
We follow semantic commit messages to automatically manage release notes and versions:
- `feat: ...` - For new features
- `fix: ...` - For bug fixes
- `docs: ...` - For documentation changes
- `style: ...` - For formatting, missing semi-colons, etc. (no production code changes)
- `refactor: ...` - For refactoring production code
- `test: ...` - For adding or refactoring tests
- `chore: ...` - For updating build tasks, package manager configs, etc.
