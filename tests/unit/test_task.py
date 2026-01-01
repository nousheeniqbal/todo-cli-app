"""
Unit tests for the Task model.
"""
import pytest
from src.models.task import Task


class TestTask:
    """Test cases for the Task data model."""
    
    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
    
    def test_task_creation_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
    
    def test_task_title_length_validation(self):
        """Test that title length is validated."""
        # Valid title
        Task(id=1, title="A valid title")
        
        # Title too short
        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            Task(id=1, title="")
        
        # Title too long (over 200 characters)
        long_title = "A" * 201
        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            Task(id=1, title=long_title)
    
    def test_task_description_length_validation(self):
        """Test that description length is validated."""
        # Valid description
        Task(id=1, title="Test", description="A valid description")
        
        # Description too long (over 1000 characters)
        long_description = "A" * 1001
        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            Task(id=1, title="Test", description=long_description)