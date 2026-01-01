# CLI Todo App

A simple command-line interface todo application built with Python.

## Features

- Add new tasks with title and description
- View all tasks with ID and completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (no persistent data)

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Clone this repository
3. Navigate to the project directory
4. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Usage

To run the application:

```bash
cd src
python main.py
```

### Commands

- `add` - Add a new task
- `list` - View all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `done <id>` - Mark a task as complete/incomplete
- `help` - Show available commands
- `quit` - Exit the application

### Example

```
> add
Title: Buy groceries
Description: Milk, bread, eggs, fruits
Task added with ID: 1

> list
ID  Title             Description             Status
1   Buy groceries     Milk, bread, eggs...    [ ]

> done 1
Task 1 marked as complete
```

## Development

To run tests:
```bash
pytest tests/
```

To run tests with coverage:
```bash
pytest --cov=src tests/
```

## Project Structure

```
src/
├── main.py              # CLI entry point and main application loop
├── todo.py              # (Future: Core task management logic)
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_service.py  # Task business logic
└── cli/
    └── cli_interface.py # CLI command handlers
```

## Architecture

This application follows clean architecture principles:

- **Models**: Define the data structures
- **Services**: Contain business logic
- **CLI**: Handle user interface and input/output
- **Main**: Orchestrate the application

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request