
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        if not task.strip():
            return "Task cannot be empty"

        self.tasks.append({
            "title": task,
            "completed": False
        })

        return "Task added successfully"

    def view_tasks(self):
        return self.tasks

    def complete_task(self, index):
        if index < 0 or index >= len(self.tasks):
            return "Invalid task number"

        self.tasks[index]["completed"] = True
        return "Task completed successfully"

    def delete_task(self, index):
        if index < 0 or index >= len(self.tasks):
            return "Invalid task number"

        self.tasks.pop(index)
        return "Task deleted successfully"
