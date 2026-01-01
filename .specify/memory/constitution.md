<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: Core Principles for Todo-CLI-APP, Technical Constraints, Feature Requirements, Project Structure
Removed sections: N/A
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Todo-CLI-APP Constitution

## Core Principles

### I. Minimalist Design
The application must follow YAGNI (You Aren't Gonna Need It) principles; features must be essential for core functionality only; every line of code should serve a clear purpose; unnecessary complexity is strictly prohibited.

### II. Command-Line Interface
The application exposes functionality via CLI only; Text in/out protocol: user commands → stdout, errors → stderr; Support both human-readable formats and simple command syntax (e.g. add, ls, update, del, done).

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written before implementation → Tests fail → Then implement feature; Red-Green-Refactor cycle strictly enforced; All features must have corresponding unit tests before merging.

### IV. In-Memory Data Management
Task storage uses in-memory data structures only; No persistent storage required for this implementation; Tasks exist only during runtime; Simple list of dataclasses or dictionaries for data representation.

### V. Type Safety & Error Handling
All functions must have proper type hints; Clear error handling for invalid input, ID not found, and other edge cases; User-friendly error messages for invalid commands or parameters.

### VI. Clean Code Architecture
Small, focused functions with single responsibilities; Comprehensive docstrings for all public functions; Separation of concerns between data models, business logic, and user interface; Follow PEP 8 style guidelines.

## Technical Constraints
- Python 3.13+ required for all development
- UV package manager for dependency management
- Use dataclasses for task models
- Console interface with simple text menu or git-like commands
- Tasks get auto-incrementing integer IDs (starting from 1)
- Follow clean code principles: small functions, type hints, docstrings
- Error handling: graceful messages for invalid input/ID not found

## Feature Requirements
1. Add a new task — requires title and description, auto-assign ID
2. Delete a task by its numeric ID
3. Update an existing task (change title and/or description)
4. View/List all tasks — show ID, title, description (truncated if long), status (e.g. [ ] or [✓])
5. Mark task as complete: Toggle completion by ID

## Project Structure
- constitution.md (this file)
- specs_history/ (folder with version spec files, e.g. v1_add_task.spec.yaml)
- src/ (Python code: main.py, todo.py)
- README.md (setup: uv venv, run instructions; demo of all features with sample input/outputs)

## Governance
This constitution supersedes all other practices; Amendments require documentation and approval; All PRs/reviews must verify compliance with these principles; Code must follow clean architecture patterns with clear separation of concerns.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01