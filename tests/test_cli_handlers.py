"""Tests for CLIHandler presentation layer. Uses monkeypatch for input, capsys for output."""

from src.models.task import TaskStore
from src.services.task_service import TaskService
from src.cli.handlers import CLIHandler


def _make_cli() -> CLIHandler:
    """Create a CLIHandler with fresh dependencies."""
    store = TaskStore()
    service = TaskService(store)
    return CLIHandler(service)


# --- Phase 3: US6 Menu Tests ---


class TestDisplayMenu:
    """Test menu display output."""

    def test_displays_all_six_options(self, capsys):
        cli = _make_cli()
        cli.display_menu()
        output = capsys.readouterr().out
        assert "1. Add Task" in output
        assert "2. View Tasks" in output
        assert "3. Update Task" in output
        assert "4. Delete Task" in output
        assert "5. Mark Complete" in output
        assert "6. Exit" in output


class TestMenuRun:
    """Test the main menu loop behavior."""

    def test_exit_on_choice_6(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "6")
        cli.run()
        output = capsys.readouterr().out
        assert "goodbye" in output.lower() or "bye" in output.lower()

    def test_invalid_choice_shows_error(self, monkeypatch, capsys):
        inputs = iter(["7", "6"])
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.run()
        output = capsys.readouterr().out
        assert "Invalid choice" in output

    def test_non_numeric_choice_shows_error(self, monkeypatch, capsys):
        inputs = iter(["abc", "6"])
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.run()
        output = capsys.readouterr().out
        assert "Invalid choice" in output

    def test_empty_choice_shows_error(self, monkeypatch, capsys):
        inputs = iter(["", "6"])
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.run()
        output = capsys.readouterr().out
        assert "Invalid choice" in output


# --- Phase 4: US1 Add Task CLI Tests ---


class TestHandleAdd:
    """Test CLIHandler.handle_add flow."""

    def test_add_task_shows_confirmation_with_id(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Buy groceries", "Milk, eggs"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        output = capsys.readouterr().out
        assert "Task added" in output
        assert "ID: 1" in output

    def test_add_task_accepts_empty_description(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Buy groceries", ""])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        output = capsys.readouterr().out
        assert "Task added" in output

    def test_add_task_empty_title_shows_error(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["", "Description"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        output = capsys.readouterr().out
        assert "Title cannot be empty" in output

    def test_add_task_whitespace_title_shows_error(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["   ", "Description"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        output = capsys.readouterr().out
        assert "Title cannot be empty" in output


# --- Phase 5: US2 View Tasks CLI Tests ---


class TestHandleView:
    """Test CLIHandler.handle_view flow."""

    def test_view_empty_list_shows_message(self, capsys):
        cli = _make_cli()
        cli.handle_view()
        output = capsys.readouterr().out
        assert "No tasks found" in output

    def test_view_shows_incomplete_task_with_bracket(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Test task", "Description"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()  # clear add output
        cli.handle_view()
        output = capsys.readouterr().out
        assert "[ ]" in output
        assert "ID: 1" in output
        assert "Test task" in output

    def test_view_shows_complete_task_with_x(self, monkeypatch, capsys):
        cli = _make_cli()
        # Add a task
        inputs = iter(["Test task", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        # Mark it complete
        monkeypatch.setattr("builtins.input", lambda _="": "1")
        cli.handle_mark_complete()
        capsys.readouterr()  # clear previous output
        cli.handle_view()
        output = capsys.readouterr().out
        assert "[X]" in output

    def test_view_shows_id_title_description(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["My Task", "My Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        cli.handle_view()
        output = capsys.readouterr().out
        assert "ID: 1" in output
        assert "My Task" in output
        assert "My Desc" in output


# --- Phase 6: US3 Mark Complete CLI Tests ---


class TestHandleMarkComplete:
    """Test CLIHandler.handle_mark_complete flow."""

    def test_toggle_incomplete_to_complete(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Task", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        monkeypatch.setattr("builtins.input", lambda _="": "1")
        cli.handle_mark_complete()
        output = capsys.readouterr().out
        assert "complete" in output.lower()

    def test_toggle_complete_back_to_incomplete(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Task", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        monkeypatch.setattr("builtins.input", lambda _="": "1")
        cli.handle_mark_complete()
        capsys.readouterr()
        monkeypatch.setattr("builtins.input", lambda _="": "1")
        cli.handle_mark_complete()
        output = capsys.readouterr().out
        assert "incomplete" in output.lower()

    def test_mark_nonexistent_id_shows_not_found(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "99")
        cli.handle_mark_complete()
        output = capsys.readouterr().out
        assert "Task with ID 99 not found" in output

    def test_mark_non_numeric_shows_error(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "abc")
        cli.handle_mark_complete()
        output = capsys.readouterr().out
        assert "Please enter a valid number" in output


# --- Phase 7: US4 Update Task CLI Tests ---


class TestHandleUpdate:
    """Test CLIHandler.handle_update flow."""

    def test_update_title_and_description(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Old Title", "Old Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "New Title", "New Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_update()
        output = capsys.readouterr().out
        assert "Current title: Old Title" in output
        assert "Task updated" in output

    def test_update_empty_input_keeps_existing(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Keep This", "Keep Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "", ""])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_update()
        capsys.readouterr()
        cli.handle_view()
        output = capsys.readouterr().out
        assert "Keep This" in output
        assert "Keep Desc" in output

    def test_update_nonexistent_id_shows_not_found(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "50")
        cli.handle_update()
        output = capsys.readouterr().out
        assert "Task with ID 50 not found" in output

    def test_update_non_numeric_shows_error(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "abc")
        cli.handle_update()
        output = capsys.readouterr().out
        assert "Please enter a valid number" in output

    def test_update_shows_current_values(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["My Title", "My Description"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "Updated", "Updated Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_update()
        output = capsys.readouterr().out
        assert "Current title: My Title" in output
        assert "Current description: My Description" in output


# --- Phase 8: US5 Delete Task CLI Tests ---


class TestHandleDelete:
    """Test CLIHandler.handle_delete flow."""

    def test_delete_with_confirmation(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Task to delete", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "y"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_delete()
        output = capsys.readouterr().out
        assert "deleted" in output.lower()

    def test_delete_cancelled_on_n(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Task", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "n"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_delete()
        output = capsys.readouterr().out
        assert "cancelled" in output.lower()

    def test_delete_case_insensitive_Y(self, monkeypatch, capsys):
        cli = _make_cli()
        inputs = iter(["Task", "Desc"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_add()
        capsys.readouterr()
        inputs = iter(["1", "Y"])
        monkeypatch.setattr("builtins.input", lambda _="": next(inputs))
        cli.handle_delete()
        output = capsys.readouterr().out
        assert "deleted" in output.lower()

    def test_delete_nonexistent_id_shows_not_found(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "99")
        cli.handle_delete()
        output = capsys.readouterr().out
        assert "Task with ID 99 not found" in output

    def test_delete_non_numeric_shows_error(self, monkeypatch, capsys):
        cli = _make_cli()
        monkeypatch.setattr("builtins.input", lambda _="": "abc")
        cli.handle_delete()
        output = capsys.readouterr().out
        assert "Please enter a valid number" in output
