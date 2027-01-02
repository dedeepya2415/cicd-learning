
from app.task_manager import TaskManager


def test_add_task():
    manager = TaskManager()

    result = manager.add_task("Learn Git")

    assert result == "Task added successfully"
    assert len(manager.view_tasks()) == 1


def test_empty_task():
    manager = TaskManager()

    result = manager.add_task("")

    assert result == "Task cannot be empty"
    assert len(manager.view_tasks()) == 0


def test_complete_task():
    manager = TaskManager()
    manager.add_task("Learn Git")

    result = manager.complete_task(0)

    assert result == "Task completed successfully"
    assert manager.view_tasks()[0]["completed"] is True


def test_delete_task():
    manager = TaskManager()
    manager.add_task("Learn Git")

    result = manager.delete_task(0)

    assert result == "Task deleted successfully"
    assert len(manager.view_tasks()) == 0
