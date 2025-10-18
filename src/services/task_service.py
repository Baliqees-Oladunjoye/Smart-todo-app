from src.models.task import Task
from src.services.storage_service import StorageService


class TaskService:
    def __init__(self, storage: StorageService):
        self.storage = storage
        self.tasks = self.storage.load_tasks()

    def add_task(self, title: str):
        task = Task(title)
        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)
        return task

    def list_tasks(self):
        return self.tasks

    def complete_task(self, index: int):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            self.storage.save_tasks(self.tasks)
            return True
        return False
