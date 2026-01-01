# Quickstart Guide: CLI Todo App

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Clone the repository
3. Navigate to the project directory
4. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
5. Install dependencies (if any are added later):
   ```bash
   uv sync  # If using uv package manager
   ```

## Running the Application

To run the CLI Todo application:

```bash
cd src
python main.py
```

## Basic Usage

The application provides a menu-based interface with the following commands:

### Available Commands
- `add` - Add a new task
- `list` - View all tasks
- `update <id>` - Update a task by ID
- `delete <id>` - Delete a task by ID
- `done <id>` - Mark a task as complete/incomplete
- `help` - Show available commands
- `quit` - Exit the application

### Example Workflow

1. **Add a task**:
   ```
   > add
   Title: Buy groceries
   Description: Milk, bread, eggs, fruits
   Task added with ID: 1
   ```

2. **View tasks**:
   ```
   > list
   ID  Title             Description             Status
   1   Buy groceries     Milk, bread, eggs...    [ ]
   ```

3. **Mark task as complete**:
   ```
   > done 1
   Task 1 marked as complete
   ```

4. **Update a task**:
   ```
   > update 1
   New title: Buy groceries (completed)
   Task 1 updated successfully
   ```

5. **Delete a task**:
   ```
   > delete 1
   Task 1 deleted successfully
   ```

## Error Handling

The application provides clear error messages for invalid inputs:
- Invalid command: "Unknown command. Type 'help' for available commands."
- Invalid task ID: "Task with ID X does not exist."
- Empty title: "Title cannot be empty."
- Invalid command format: "Invalid command format. Type 'help' for usage."

## Development

To run tests:
```bash
pytest tests/
```

To run tests with coverage:
```bash
pytest --cov=src tests/
```