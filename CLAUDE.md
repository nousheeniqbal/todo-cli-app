# CLAUDE.md - Project Instructions for AI Assistant

## Project Overview
CLI Todo App is a simple command-line interface todo application built with Python. The application allows users to manage tasks through CLI commands without any persistent storage - all data is stored in memory only.

## Project Structure
```
src/
├── main.py              # CLI entry point and main application loop
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_service.py  # Task business logic
└── cli/
    └── cli_interface.py # CLI command handlers
```

## Key Technologies
- Python 3.13+
- Standard library only (no external dependencies for minimalist design)
- Dataclasses for data modeling
- Type hints for type safety

## Architecture Principles
- Minimalist design (YAGNI principle)
- CLI-only interface
- Test-first development (TDD)
- In-memory data management
- Type safety and error handling
- Clean code architecture with separation of concerns

## Current Implementation
The application currently supports:
1. Adding tasks with title and description
2. Viewing all tasks with ID and completion status
3. Updating existing tasks
4. Deleting tasks
5. Marking tasks as complete/incomplete

## Development Guidelines
- Follow PEP 8 style guidelines
- Use type hints for all function parameters and return values
- Write comprehensive docstrings for all public functions
- Maintain separation of concerns between data models, business logic, and user interface
- Handle errors gracefully with user-friendly messages
- Keep functions small and focused on a single responsibility

## Adding New Features
When adding new features:
1. First update the specification in specs/1-cli-todo-app/spec.md
2. Update the implementation plan if needed
3. Add new functionality following the existing architecture patterns
4. Add appropriate tests
5. Update documentation as needed

## Testing
- Write unit tests for all business logic in the services layer
- Write integration tests for CLI interactions
- Follow TDD practices when possible