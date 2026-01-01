# Data Model: CLI Todo App

## Task Entity

### Fields
- **id**: integer, auto-incrementing, unique identifier (required, starts from 1)
- **title**: string, task title (required, max 200 characters)
- **description**: string, task description (optional, max 1000 characters)
- **completed**: boolean, completion status (required, default: False)

### Relationships
- No relationships with other entities (self-contained entity)

### Validation Rules
- id: Must be a positive integer, unique across all tasks
- title: Required, 1-200 characters, no leading/trailing whitespace
- description: Optional, 0-1000 characters
- completed: Must be a boolean value

### State Transitions
- completed: False → True (when task is marked complete)
- completed: True → False (when task is marked incomplete)

## In-Memory Storage Structure

### Data Structure
- Python list of Task objects: `tasks: List[Task] = []`
- ID generator: Simple counter starting at 1, incrementing with each new task

### Operations
- Create: Add new Task object to the list
- Read: Retrieve Task object by ID
- Update: Modify existing Task object fields
- Delete: Remove Task object from the list (with permanent ID gap)