# Requirements Document

## Introduction

This specification defines the documentation update required to provide clear, complete instructions for executing automated tests in `README.md` for the Community Feedback API project.

## Requirements

### Requirement 1: Document Test Execution in README

**User Story:**
As a developer, I want clear instructions in `README.md` on how to run the test suite so that I can validate the API locally without affecting development data.

#### Acceptance Criteria

1.1 WHEN a developer reads the test execution section in `README.md`, THEN the section SHALL include the commands to run the full test suite (`python -m pytest -q` and `pytest tests/ -v`).

1.2 WHEN a developer follows the test instructions, THEN `README.md` SHALL specify the prerequisite environment (Python 3.12+ and dependencies from `requirements.txt`).

1.3 WHEN a developer reads the test instructions, THEN `README.md` SHALL explain that tests run against an isolated temporary SQLite database and do not modify `feedback.db`.
