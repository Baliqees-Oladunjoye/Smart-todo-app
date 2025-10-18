from datetime import datetime

class Task:
    def __init__(self, title, description="", priority="", email="", due_date=None, tags=None, completed=False, created_at=None, updated_at=None):
        # These are the details that describe a task
        self.title = title
        self.description = description
        self.priority = priority
        self.email = email
        self.due_date = due_date
        self.tags = tags or []
        self.completed = completed
        
        # This automatically track when the task was created or updated
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = updated_at or self.created_at

    def mark_completed(self):
        """Mark task as completed and update the timestamp"""
        self.completed = True
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def update_details(self, **kwargs):
        """Update one or more task fields and refresh updated_at"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def display(self):
        status = "completed" if self.completed else "Not completed"
        return (
            f"<Task: '{self.title}' | Status: {status} | "
            f"Created: {self.created_at} | Updated: {self.updated_at}>"
        )
