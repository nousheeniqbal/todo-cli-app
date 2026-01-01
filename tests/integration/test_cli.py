"""
Integration tests for the CLI interface.
"""
import pytest
from unittest.mock import patch, MagicMock
from src.cli.cli_interface import TodoCLI


class TestCLIInterface:
    """Test cases for the CLI interface."""
    
    def setup_method(self):
        """Set up a fresh TodoCLI for each test."""
        self.cli = TodoCLI()
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_add_task_command(self, mock_print, mock_input):
        """Test the add task command."""
        # Simulate user input
        mock_input.side_effect = ["Test Title", "Test Description"]
        
        # Call the method
        self.cli._add_task("")
        
        # Verify the task was added
        assert len(self.cli.task_service.tasks) == 1
        task = self.cli.task_service.tasks[0]
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        
        # Verify the output
        mock_print.assert_called_with(f"Task added with ID: {task.id}\n")
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_add_task_empty_title(self, mock_print, mock_input):
        """Test adding a task with empty title."""
        # Simulate user input with empty title
        mock_input.side_effect = ["", "Test Description"]
        
        # Call the method
        self.cli._add_task("")
        
        # Verify no task was added
        assert len(self.cli.task_service.tasks) == 0
        
        # Verify the error message
        mock_print.assert_called_with("Error: Title cannot be empty.\n")
    
    @patch('builtins.print')
    def test_list_tasks_command(self, mock_print):
        """Test the list tasks command."""
        # Add some tasks
        task1 = self.cli.task_service.add_task("Task 1", "Description 1")
        task2 = self.cli.task_service.add_task("Task 2", "Description 2", completed=True)
        
        # Call the method
        self.cli._list_tasks("")
        
        # Verify the output was called (at least header and separator)
        assert mock_print.call_count >= 2  # Header and separator
    
    @patch('builtins.print')
    def test_list_empty_tasks(self, mock_print):
        """Test listing when no tasks exist."""
        # Call the method
        self.cli._list_tasks("")
        
        # Verify the appropriate message
        mock_print.assert_called_with("No tasks found.\n")
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_update_task_command(self, mock_print, mock_input):
        """Test the update task command."""
        # Add a task first
        task = self.cli.task_service.add_task("Original Title", "Original Description")
        task_id = str(task.id)
        
        # Simulate user input for update
        mock_input.side_effect = ["New Title", "New Description"]
        
        # Call the method
        self.cli._update_task(task_id)
        
        # Verify the task was updated
        updated_task = self.cli.task_service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        
        # Verify the output
        mock_print.assert_called_with(f"Task {task.id} updated successfully\n")
    
    @patch('builtins.print')
    def test_delete_task_command(self, mock_print):
        """Test the delete task command."""
        # Add a task first
        task = self.cli.task_service.add_task("Test Title", "Test Description")
        task_id = str(task.id)
        
        # Verify task exists
        assert self.cli.task_service.get_task_by_id(task.id) is not None
        
        # Call the method
        self.cli._delete_task(task_id)
        
        # Verify the task was deleted
        assert self.cli.task_service.get_task_by_id(task.id) is None
        
        # Verify the output
        mock_print.assert_called_with(f"Task {task.id} deleted successfully\n")
    
    @patch('builtins.print')
    def test_toggle_task_command(self, mock_print):
        """Test the toggle task completion command."""
        # Add a task first
        task = self.cli.task_service.add_task("Test Title", "Test Description")
        task_id = str(task.id)
        
        # Verify initial state
        assert task.completed is False
        
        # Call the method
        self.cli._toggle_task(task_id)
        
        # Verify the task was toggled
        toggled_task = self.cli.task_service.get_task_by_id(task.id)
        assert toggled_task.completed is True
        
        # Verify the output
        mock_print.assert_called_with(f"Task {task.id} marked as complete\n")