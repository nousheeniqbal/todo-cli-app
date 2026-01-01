"""
Task service module.

This module contains the business logic for managing tasks,
including adding, updating, deleting, and retrieving tasks.
"""
from typing import List, Optional
from models.task import Task


class TaskService:
    """
    Service class for managing tasks.
    
    This class handles all business logic related to task management,
    including creation, retrieval, update, and deletion of tasks.
    """
    
    def __init__(self):
        """Initialize the task service with an empty task list and ID counter."""
        self.tasks: List[Task] = []
        self._next_id = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the list.
        
        Args:
            title: The title of the task (1-200 characters)
            description: Optional description of the task (0-1000 characters)
            
        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip()
        )
        self.tasks.append(task)
        self._next_id += 1
        return task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            A list of all Task objects
        """
        return self.tasks.copy()
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None) -> bool:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            
        Returns:
            True if the task was updated, False if the task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if the task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        self.tasks.remove(task)
        return True
    
    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id: The ID of the task to toggle
            
        Returns:
            True if the task status was toggled, False if the task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        
        task.completed = not task.completed
        return True