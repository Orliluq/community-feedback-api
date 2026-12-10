# Design Document

## Overview

Update the `## Running Tests` section in `README.md` to clearly document test prerequisites, execution commands, and database isolation behavior, aligning with `.kiro/steering/project-standards.md`.

## Changes

### README.md (`## Running Tests`)

- Document prerequisite: dependencies installed via `pip install -r requirements.txt` in a Python 3.12+ environment.
- Provide the quick validation command (`python -m pytest -q`) used by the `PostTaskExec` hook.
- Provide the verbose test command (`pytest tests/ -v`) for per-test output.
- Explain test database isolation (`tests/conftest.py` creates a temporary SQLite database per session, leaving `feedback.db` untouched).
