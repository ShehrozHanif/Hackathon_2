"""Tests for TaskService business logic layer."""

import pytest

from src.models.task import TaskStore
from src.services.task_service import TaskService


def _make_service() -> TaskService:
    """Create a TaskService with a fresh TaskStore."""
    return TaskService(TaskStore())


# --- Phase 4: US1 Add Task Tests ---


class TestAddTask:
    """Test TaskService.add_task with validation."""

    def test_add_task_returns_task_with_auto_id(self):
        service = _make_service()
        task = service.add_task("Buy groceries", "Milk, eggs")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs"
        assert task.completed is False

    def test_add_task_empty_description_defaults(self):
        service = _make_service()
        task = service.add_task("Test task")
        assert task.description == ""

    def test_add_task_empty_title_raises_value_error(self):
        service = _make_service()
        with pytest.raises(ValueError):
            service.add_task("")

    def test_add_task_whitespace_only_title_raises_value_error(self):
        service = _make_service()
        with pytest.raises(ValueError):
            service.add_task("   ")

    def test_add_task_strips_whitespace_from_title(self):
        service = _make_service()
        task = service.add_task("  Buy groceries  ", "")
        assert task.title == "Buy groceries"

    def test_sequential_adds_produce_incrementing_ids(self):
        service = _make_service()
        t1 = service.add_task("Task 1")
        t2 = service.add_task("Task 2")
        t3 = service.add_task("Task 3")
        assert t1.id == 1
        assert t2.id == 2
        assert t3.id == 3


# --- Phase 5: US2 View Tasks Tests ---


class TestGetAllTasks:
    """Test TaskService.get_all_tasks."""

    def test_returns_empty_list_when_no_tasks(self):
        service = _make_service()
        assert service.get_all_tasks() == []

    def test_returns_all_tasks_after_adding(self):
        service = _make_service()
        service.add_task("Task 1")
        service.add_task("Task 2")
        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"


# --- Phase 6: US3 Mark Complete Tests ---


class TestToggleComplete:
    """Test TaskService.toggle_complete."""

    def test_toggles_incomplete_to_complete(self):
        service = _make_service()
        service.add_task("Task")
        result = service.toggle_complete(1)
        assert result is not None
        assert result.completed is True

    def test_toggles_complete_back_to_incomplete(self):
        service = _make_service()
        service.add_task("Task")
        service.toggle_complete(1)
        result = service.toggle_complete(1)
        assert result is not None
        assert result.completed is False

    def test_returns_none_for_nonexistent_id(self):
        service = _make_service()
        assert service.toggle_complete(99) is None


# --- Phase 7: US4 Update Task Tests ---


class TestUpdateTask:
    """Test TaskService.update_task."""

    def test_updates_both_title_and_description(self):
        service = _make_service()
        service.add_task("Old", "Old Desc")
        result = service.update_task(1, "New", "New Desc")
        assert result is not None
        assert result.title == "New"
        assert result.description == "New Desc"

    def test_empty_title_keeps_existing(self):
        service = _make_service()
        service.add_task("Keep This", "Desc")
        result = service.update_task(1, "", "New Desc")
        assert result.title == "Keep This"

    def test_empty_description_keeps_existing(self):
        service = _make_service()
        service.add_task("Title", "Keep This Desc")
        result = service.update_task(1, "New Title", "")
        assert result.description == "Keep This Desc"

    def test_preserves_completed_status(self):
        service = _make_service()
        service.add_task("Task")
        service.toggle_complete(1)
        result = service.update_task(1, "Updated")
        assert result.completed is True

    def test_returns_none_for_nonexistent_id(self):
        service = _make_service()
        assert service.update_task(99, "Title") is None

    def test_whitespace_only_title_keeps_existing(self):
        service = _make_service()
        service.add_task("Keep This", "Desc")
        result = service.update_task(1, "   ", "")
        assert result.title == "Keep This"


# --- Phase 8: US5 Delete Task Tests ---


class TestDeleteTask:
    """Test TaskService.delete_task."""

    def test_deletes_existing_task(self):
        service = _make_service()
        service.add_task("Task")
        assert service.delete_task(1) is True

    def test_returns_false_for_nonexistent_id(self):
        service = _make_service()
        assert service.delete_task(99) is False

    def test_deleted_task_not_in_get_all(self):
        service = _make_service()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.delete_task(1)
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 2
