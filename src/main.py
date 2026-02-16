"""Entry point for the Todo In-Memory Console App.

Wires dependencies: TaskStore -> TaskService -> CLIHandler -> run()
Run via: uv run python -m src.main
"""

from src.models.task import TaskStore
from src.services.task_service import TaskService
from src.cli.handlers import CLIHandler


def main() -> None:
    """Initialize and run the Todo CLI application."""
    store = TaskStore()
    service = TaskService(store)
    cli = CLIHandler(service)
    cli.run()


if __name__ == "__main__":
    main()
