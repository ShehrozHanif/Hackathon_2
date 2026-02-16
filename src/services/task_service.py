"""Business logic layer for task management.

Provides TaskService with CRUD operations, validation, and status toggling.
Delegates storage to TaskStore. Raises ValueError for validation failures.
Returns None for not-found cases.
"""

from src.models.task import Task, TaskStore


class TaskService:
    """Service layer for task operations.

    Args:
        store: The TaskStore instance for data persistence.
    """

    def __init__(self, store: TaskStore) -> None:
        self._store = store

    def add_task(self, title: str, description: str = "") -> Task:
        """Create a new task with validated title.

        Args:
            title: Task title (must be non-empty after stripping whitespace).
            description: Optional task description.

        Returns:
            The newly created Task.

        Raises:
            ValueError: If title is empty after stripping whitespace.
        """
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        return self._store.add(title, description)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks in insertion order.
        """
        return self._store.get_all()

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a single task by ID.

        Args:
            task_id: The ID of the task to find.

        Returns:
            The matching Task, or None if not found.
        """
        return self._store.get_by_id(task_id)

    def update_task(self, task_id: int, title: str = "", description: str = "") -> Task | None:
        """Update a task's title and/or description.

        Empty strings for title or description mean "keep existing value."
        Whitespace-only title is treated as "keep existing" (not a validation error).

        Args:
            task_id: The ID of the task to update.
            title: New title (empty = keep existing).
            description: New description (empty = keep existing).

        Returns:
            The updated Task, or None if not found.
        """
        task = self._store.get_by_id(task_id)
        if task is None:
            return None
        fields: dict[str, str] = {}
        stripped_title = title.strip()
        if stripped_title:
            fields["title"] = stripped_title
        if description:
            fields["description"] = description
        if fields:
            return self._store.update(task_id, **fields)
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if deleted, False if not found.
        """
        return self._store.delete(task_id)

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle a task's completion status.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated Task, or None if not found.
        """
        task = self._store.get_by_id(task_id)
        if task is None:
            return None
        return self._store.update(task_id, completed=not task.completed)
