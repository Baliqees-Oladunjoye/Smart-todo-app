from src.services.storage_service import StorageService
from .task import Task


class TodoList:
    def __init__(self):
        # ✅ Create a storage handler instance
        self.storage = StorageService()

        # ✅ Load tasks from storage
        task_dicts = self.storage.read_from_json()
        self.tasks = [Task(**t) for t in task_dicts] if task_dicts else []

    def add_task(self, task):
        """Add a new task to the list"""
        # Check if a task with the same title already exists
        if any(t.title == task.title for t in self.tasks):
            print(f"⚠️ Task '{task.title}' already exists — skipping.")
            return
        self.tasks.append(task)
        self._save()

    def get_all_tasks(self):
        """Return all the tasks"""
        return self.tasks

    def remove_task(self, title):
        """Remove a task by its title"""
        self.tasks = [t for t in self.tasks if t.title != title]
        self._save()

    def search_task(self, keyword):
        """Return all tasks that contain the keyword in their title or description"""
        return [
            t for t in self.tasks
            if keyword.lower() in t.title.lower() or keyword.lower() in t.description.lower()
        ]

    def update_task(self, title, **kwargs):
        """Update task details"""
        for task in self.tasks:
            if task.title == title:
                for key, value in kwargs.items():
                    if hasattr(task, key):
                        setattr(task, key, value)
                self._save()
                return True
        return False

    def task_completed(self, title):
        """Mark a task as completed by its title"""
        for task in self.tasks:
            if task.title == title:
                task.completed = True
                self._save()
                return f"Task '{title}' marked as completed."
        return f"Task '{title}' not found."

    def _save(self):
        """Convert Task objects to dicts and save to JSON"""
        data = [task.__dict__ for task in self.tasks]
        self.storage.save_to_json(data)
