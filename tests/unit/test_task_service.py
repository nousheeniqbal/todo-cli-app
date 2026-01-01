"""
Unit tests for the TaskService.
"""
import pytest
from src.services.task_service import TaskService
from src.models.task import Task


class TestTaskService:
    """Test cases for the TaskService."""
    
    def setup_method(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
    
    def test_add_task(self):
        """Test adding a new task."""
        task = self.service.add_task("Test Title", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        
        assert len(self.service.tasks) == 1
        assert self.service.tasks[0] == task
    
    def test_add_task_without_description(self):
        """Test adding a task without a description."""
        task = self.service.add_task("Test Title")
        
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == ""
        assert task.completed is False
    
    def test_get_task_by_id(self):
        """Test retrieving a task by its ID."""
        # Add a task
        task = self.service.add_task("Test Title", "Test Description")
        task_id = task.id
        
        # Retrieve the task
        retrieved_task = self.service.get_task_by_id(task_id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task_id
        assert retrieved_task.title == "Test Title"
        assert retrieved_task.description == "Test Description"
    
    def test_get_task_by_id_not_found(self):
        """Test retrieving a non-existent task."""
        result = self.service.get_task_by_id(999)
        
        assert result is None
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        # Add multiple tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        task3 = self.service.add_task("Task 3", "Description 3")
        
        # Get all tasks
        all_tasks = self.service.get_all_tasks()
        
        assert len(all_tasks) == 3
        assert all_tasks[0] == task1
        assert all_tasks[1] == task2
        assert all_tasks[2] == task3
        
        # Verify it's a copy by modifying the list
        original_len = len(self.service.tasks)
        all_tasks.append("fake_task")
        assert len(self.service.tasks) == original_len  # Original should be unchanged
    
    def test_update_task(self):
        """Test updating a task."""
        # Add a task
        task = self.service.add_task("Original Title", "Original Description")
        task_id = task.id
        
        # Update the task
        success = self.service.update_task(task_id, "New Title", "New Description")
        
        assert success is True
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
    
    def test_update_task_partial(self):
        """Test updating only title or description."""
        # Add a task
        task = self.service.add_task("Original Title", "Original Description")
        task_id = task.id
        
        # Update only the title
        success = self.service.update_task(task_id, title="New Title")
        
        assert success is True
        updated_task = self.service.get_task_by_id(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
    
    def test_update_task_not_found(self):
        """Test updating a non-existent task."""
        success = self.service.update_task(999, "New Title")
        
        assert success is False
    
    def test_delete_task(self):
        """Test deleting a task."""
        # Add a task
        task = self.service.add_task("Test Title", "Test Description")
        task_id = task.id
        
        # Verify task exists
        assert self.service.get_task_by_id(task_id) is not None
        assert len(self.service.tasks) == 1
        
        # Delete the task
        success = self.service.delete_task(task_id)
        
        assert success is True
        assert self.service.get_task_by_id(task_id) is None
        assert len(self.service.tasks) == 0
    
    def test_delete_task_not_found(self):
        """Test deleting a non-existent task."""
        success = self.service.delete_task(999)
        
        assert success is False
    
    def test_toggle_task_completion(self):
        """Test toggling task completion status."""
        # Add a task (default is not completed)
        task = self.service.add_task("Test Title", "Test Description")
        task_id = task.id
        
        # Verify initial state
        assert task.completed is False
        
        # Toggle to completed
        success = self.service.toggle_task_completion(task_id)
        
        assert success is True
        toggled_task = self.service.get_task_by_id(task_id)
        assert toggled_task.completed is True
        
        # Toggle back to not completed
        success = self.service.toggle_task_completion(task_id)
        
        assert success is True
        toggled_task = self.service.get_task_by_id(task_id)
        assert toggled_task.completed is False
    
    def test_toggle_task_completion_not_found(self):
        """Test toggling completion for a non-existent task."""
        success = self.service.toggle_task_completion(999)
        
        assert success is False