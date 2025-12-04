"""Task data model and manager for the todo application."""

import uuid
from datetime import datetime
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """Enumeration for task completion status."""
    PENDING = "pending"
    COMPLETE = "complete"


class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier (UUID4)
        title: Task title (required)
        description: Task description (optional)
        is_complete: Completion status
        created_at: Timestamp when task was created
    """

    def __init__(
        self,
        title: str,
        description: str = "",
        task_id: Optional[str] = None,
        is_complete: bool = False,
        created_at: Optional[datetime] = None
    ):
        """Initialize a new Task.

        Args:
            title: Task title (required, cannot be empty)
            description: Task description (optional)
            task_id: Unique identifier (auto-generated if not provided)
            is_complete: Initial completion status (default: False)
            created_at: Creation timestamp (auto-generated if not provided)

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        self.id = task_id if task_id else str(uuid.uuid4())
        self.title = title.strip()
        self.description = description.strip()
        self.is_complete = is_complete
        self.created_at = created_at if created_at else datetime.now()

    @property
    def short_id(self) -> str:
        """Return first 8 characters of UUID for display."""
        return self.id[:8]

    @property
    def formatted_date(self) -> str:
        """Return formatted creation date: 'Dec 7, 2025 10:30 AM'."""
        return self.created_at.strftime("%b %d, %Y %I:%M %p")

    @property
    def status(self) -> TaskStatus:
        """Return task status as enum."""
        return TaskStatus.COMPLETE if self.is_complete else TaskStatus.PENDING

    def toggle_complete(self) -> None:
        """Toggle task completion status."""
        self.is_complete = not self.is_complete

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update task details.

        Args:
            title: New title (if provided)
            description: New description (if provided)

        Raises:
            ValueError: If new title is empty or whitespace-only
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description.strip()

    def __repr__(self) -> str:
        """Return string representation of task."""
        status_symbol = "✓" if self.is_complete else "○"
        return f"Task({self.short_id}, {status_symbol} {self.title})"


class TaskManager:
    """Manages a collection of tasks in memory.

    Provides CRUD operations for tasks with validation.
    """

    def __init__(self):
        """Initialize an empty task manager."""
        self._tasks: dict[str, Task] = {}

    def add(self, task: Task) -> Task:
        """Add a new task to the manager.

        Args:
            task: Task object to add

        Returns:
            The added task

        Raises:
            ValueError: If a task with the same ID already exists
        """
        if task.id in self._tasks:
            raise ValueError(f"Task with ID {task.short_id} already exists")

        self._tasks[task.id] = task
        return task

    def get(self, task_id: str) -> Optional[Task]:
        """Retrieve a task by ID (full or short ID).

        Args:
            task_id: Full UUID or first 8 characters

        Returns:
            Task if found, None otherwise
        """
        # Try exact match first
        if task_id in self._tasks:
            return self._tasks[task_id]

        # Try short ID match
        for full_id, task in self._tasks.items():
            if full_id.startswith(task_id):
                return task

        return None

    def get_all(self) -> list[Task]:
        """Retrieve all tasks ordered by creation date.

        Returns:
            List of all tasks, oldest first
        """
        return sorted(self._tasks.values(), key=lambda t: t.created_at)

    def update(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """Update a task's details.

        Args:
            task_id: Full UUID or first 8 characters
            title: New title (optional)
            description: New description (optional)

        Returns:
            Updated task

        Raises:
            ValueError: If task not found or title is invalid
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        task.update(title, description)
        return task

    def delete(self, task_id: str) -> Task:
        """Delete a task by ID.

        Args:
            task_id: Full UUID or first 8 characters

        Returns:
            Deleted task

        Raises:
            ValueError: If task not found
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        del self._tasks[task.id]
        return task

    def toggle_complete(self, task_id: str) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: Full UUID or first 8 characters

        Returns:
            Updated task

        Raises:
            ValueError: If task not found
        """
        task = self.get(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        task.toggle_complete()
        return task

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)

    def count_complete(self) -> int:
        """Return number of completed tasks."""
        return sum(1 for task in self._tasks.values() if task.is_complete)

    def count_pending(self) -> int:
        """Return number of pending tasks."""
        return sum(1 for task in self._tasks.values() if not task.is_complete)

    def validate_title(self, title: str) -> bool:
        """Validate task title.

        Args:
            title: Title to validate

        Returns:
            True if valid, False otherwise
        """
        return bool(title and title.strip())

    def exists(self, task_id: str) -> bool:
        """Check if a task exists.

        Args:
            task_id: Full UUID or first 8 characters

        Returns:
            True if task exists, False otherwise
        """
        return self.get(task_id) is not None
