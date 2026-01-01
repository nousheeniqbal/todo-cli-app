# CLI Interface Contract: CLI Todo App

## Overview
This document specifies the command-line interface contract for the CLI Todo application. It defines the commands, parameters, input/output formats, and error handling for all user interactions.

## Command Format
The application follows a git-style command format:
```
command [arguments]
```

## Commands

### Add Task
**Command**: `add`

**Description**: Adds a new task to the list

**Input Format**:
```
add
Title: [task title, 1-200 characters]
Description: [task description, 0-1000 characters]
```

**Output Format**:
```
Task added with ID: [new task ID]
```

**Error Cases**:
- Empty title: "Error: Title cannot be empty."
- Invalid input: "Error: Invalid input format."

### List Tasks
**Command**: `list`

**Description**: Displays all tasks with their status

**Input Format**: `list`

**Output Format**:
```
ID  Title              Description              Status
1   Sample task        Sample description...    [ ]
2   Another task       Description...           [✓]
```
*Note: Descriptions longer than 20 characters are truncated with "...". Status is [ ] for incomplete, [✓] for complete.*

**Error Cases**:
- No tasks: "No tasks found."

### Update Task
**Command**: `update [id]`

**Description**: Updates the title and/or description of an existing task

**Input Format**:
```
update [task_id]
New title: [new title, 1-200 characters, optional]
New description: [new description, 0-1000 characters, optional]
```
*Note: Either title or description (or both) can be updated. Empty responses keep the existing values.*

**Output Format**:
```
Task [id] updated successfully
```

**Error Cases**:
- Invalid ID: "Error: Task with ID [id] does not exist."
- Empty title: "Error: Title cannot be empty."

### Delete Task
**Command**: `delete [id]`

**Description**: Removes a task from the list

**Input Format**: `delete [task_id]`

**Output Format**:
```
Task [id] deleted successfully
```

**Error Cases**:
- Invalid ID: "Error: Task with ID [id] does not exist."

### Toggle Task Completion
**Command**: `done [id]`

**Description**: Toggles the completion status of a task

**Input Format**: `done [task_id]`

**Output Format**:
```
Task [id] marked as [complete/incomplete]
```

**Error Cases**:
- Invalid ID: "Error: Task with ID [id] does not exist."

### Help
**Command**: `help`

**Description**: Displays available commands

**Input Format**: `help`

**Output Format**:
```
Available commands:
- add: Add a new task
- list: View all tasks
- update [id]: Update a task
- delete [id]: Delete a task
- done [id]: Mark task as complete/incomplete
- help: Show this help
- quit: Exit the application
```

### Quit
**Command**: `quit`

**Description**: Exits the application

**Input Format**: `quit`

**Output Format**:
```
Goodbye!
```

## Error Handling

All errors follow the format:
```
Error: [error message]
```

## Validation Rules

1. Task IDs must be positive integers
2. Task titles must be 1-200 characters
3. Task descriptions can be 0-1000 characters
4. All inputs are validated before processing
5. Invalid commands return a helpful error message