"""
CLI interface module.

This module handles the command-line interface for the todo application,
processing user input and displaying output.
"""
import sys
from typing import Optional
from services.task_service import TaskService


class TodoCLI:
    """
    Command-line interface for the todo application.
    
    This class handles user input, command parsing, and output display.
    """
    
    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()
        self.commands = {
            'add': self._add_task,
            'list': self._list_tasks,
            'update': self._update_task,
            'delete': self._delete_task,
            'done': self._toggle_task,
            'help': self._show_help,
            'quit': self._quit,
            'exit': self._quit
        }
    
    def run(self):
        """Main loop for the CLI application."""
        print("Welcome to CLI Todo App!")
        print("Type 'help' for available commands or 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("> ").strip()
                
                if not user_input:
                    continue
                
                # Parse command and arguments
                parts = user_input.split(' ', 1)
                command = parts[0].lower()
                args = parts[1] if len(parts) > 1 else ""
                
                # Execute command
                if command in self.commands:
                    self.commands[command](args)
                else:
                    print(f"Error: Unknown command '{command}'. Type 'help' for available commands.\n")
            
            except KeyboardInterrupt:
                print("\nGoodbye!")
                sys.exit(0)
            except EOFError:
                print("\nGoodbye!")
                sys.exit(0)
    
    def _add_task(self, args: str):
        """Handle the 'add' command to add a new task."""
        print("Title: ", end="")
        title = input().strip()
        
        if not title:
            print("Error: Title cannot be empty.\n")
            return
        
        print("Description: ", end="")
        description = input().strip()
        
        task = self.task_service.add_task(title, description)
        print(f"Task added with ID: {task.id}\n")
    
    def _list_tasks(self, args: str):
        """Handle the 'list' command to display all tasks."""
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.\n")
            return
        
        # Print header
        print(f"{'ID':<4} {'Title':<20} {'Description':<30} {'Status':<8}")
        print("-" * 65)
        
        # Print each task
        for task in tasks:
            title = task.title if len(task.title) <= 20 else task.title[:17] + "..."
            description = task.description if len(task.description) <= 30 else task.description[:27] + "..."
            status = "[✓]" if task.completed else "[ ]"
            print(f"{task.id:<4} {title:<20} {description:<30} {status:<8}")
        print()
    
    def _update_task(self, args: str):
        """Handle the 'update' command to update a task."""
        if not args:
            print("Usage: update [id]\n")
            return
        
        try:
            task_id = int(args)
        except ValueError:
            print("Error: Task ID must be a number.\n")
            return
        
        task = self.task_service.get_task_by_id(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} does not exist.\n")
            return
        
        print(f"Current title: {task.title}")
        print("New title (leave empty to keep current): ", end="")
        new_title = input().strip()
        
        print(f"Current description: {task.description}")
        print("New description (leave empty to keep current): ", end="")
        new_description = input().strip()
        
        # Use current values if new values are empty
        title = new_title if new_title else task.title
        description = new_description if new_description else task.description
        
        if not title:
            print("Error: Title cannot be empty.\n")
            return
        
        success = self.task_service.update_task(task_id, title, description)
        if success:
            print(f"Task {task_id} updated successfully\n")
        else:
            print(f"Error: Failed to update task {task_id}\n")
    
    def _delete_task(self, args: str):
        """Handle the 'delete' command to delete a task."""
        if not args:
            print("Usage: delete [id]\n")
            return
        
        try:
            task_id = int(args)
        except ValueError:
            print("Error: Task ID must be a number.\n")
            return
        
        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully\n")
        else:
            print(f"Error: Task with ID {task_id} does not exist.\n")
    
    def _toggle_task(self, args: str):
        """Handle the 'done' command to toggle task completion."""
        if not args:
            print("Usage: done [id]\n")
            return
        
        try:
            task_id = int(args)
        except ValueError:
            print("Error: Task ID must be a number.\n")
            return
        
        success = self.task_service.toggle_task_completion(task_id)
        if success:
            task = self.task_service.get_task_by_id(task_id)
            status = "complete" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {status}\n")
        else:
            print(f"Error: Task with ID {task_id} does not exist.\n")
    
    def _show_help(self, args: str):
        """Handle the 'help' command to show available commands."""
        print("Available commands:")
        print("- add: Add a new task")
        print("- list: View all tasks")
        print("- update [id]: Update a task")
        print("- delete [id]: Delete a task")
        print("- done [id]: Mark task as complete/incomplete")
        print("- help: Show this help")
        print("- quit: Exit the application\n")
    
    def _quit(self, args: str):
        """Handle the 'quit' command to exit the application."""
        print("Goodbye!")
        sys.exit(0)