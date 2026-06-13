# Testing Infrastructure Guide

This directory contains integration and placeholder unit tests to validate the repository configurations, dependencies, and settings.

---

## 📂 Directory Structure

```
tests/
├── README.md               # This testing guide
└── test_placeholder.py    # Baseline system tests (settings, routing, imports)
```

---

## 🚀 Running Tests

### Standard Django Testing
To run all test cases (both core app tests and tests inside this directory), execute:
```bash
python manage.py test
```

### Specifying Target Tests
To run only the placeholder configuration tests:
```bash
python manage.py test tests
```

---

## 📝 Writing New Tests

When adding new features or views, ensure you add corresponding unit tests:
1. **No Speculative Testing**: Do not write tests for features that are not yet implemented.
2. **Mocking External APIs**: When testing components that use the Google Gemini API, always mock the client responses to avoid HTTP quota exhaustion or credential dependencies.
3. **Database Setup**: Use Django's standard testing environment which builds a temporary in-memory database and tears it down after tests finish.
