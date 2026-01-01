"""
Task data model.

This module defines the Task dataclass that represents a single todo task.
"""
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo task.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task (1-200 characters)
        description (str): Optional description of the task (0-1000 characters)
        completed (bool): Completion status of the task
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if not 1 <= len(self.title) <= 200:
            raise ValueError("Title must be between 1 and 200 characters")
        
        if len(self.description) > 1000:
            raise ValueError("Description must not exceed 1000 characters")