# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-06-13

### Added
- Created Docker architecture (`Dockerfile`, `docker-compose.yml`) for instant container deployment.
- Initialized test framework with root `tests/` directory and test suite `test_placeholder.py`.
- Formulated open-source repository policies: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.
- Drafted `.gitignore` catalog targeting Python, Django, Streamlit, and operating system artifacts.
- Created GitHub community assets: Issue Templates (Bug Report, Feature Request) and Pull Request Templates.
- Implemented GitHub Actions linting, validation, and build compilation workflow (`validation.yml`).
- Added robust environment template configurations in `.env.example`.

### Changed
- Major update of `README.md` to reflect Django core settings and SQLite models (`User`, `Project`, `ChatHistory`, `ProjectScore`, `SavedReport`, `AgentOutput`).
- Replaced exposed Gemini credentials in `.env.example` with secure placeholders.

---

## [0.9.0] - 2026-06-09

### Added
- Integrated multi-key rotation and failover system supporting up to 3 keys (`GEMINI_API_KEY`, `GEMINI_API_KEY_2`, `GEMINI_API_KEY_3`) to handle quota limits automatically.
- Added API Diagnostics dashboard page to check and test live API key rotation.
- Added Django core database migrations and custom tables.

### Fixed
- Fixed empty dashboard cards and nested component placements.
- Refactored API client integration to migrate to the new `google-genai` SDK and resolved client closed lifecycle exceptions.
- Updated deprecated Gemini models to currently active versions (`gemini-2.5-flash` primary and `gemini-2.5-pro` secondary).

---

## [0.1.0] - 2026-06-03

### Added
- Initial project prototype with core layout and feature views.
- Streamlit application multi-page setup.
- Basic resume analysis and skill-gap gauges.
