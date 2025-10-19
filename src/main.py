from src.models.task import Task
from src.models.todo_list import TodoList

def display_menu():
    print("\n--- SMART TODO APP ---")
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Mark a task as completed")
    print("4. Update a task description")
    print("5. Delete a task")
    print("6. Search for a task")
    print("7. Exit")

def main():
    todo = TodoList()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1–7): ").strip()

        if choice == "1":
            tasks = todo.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✅" if task.completed else "❌"
                    print(f"{i}. {task.title} - {task.description} ({status})")

        elif choice == "2":
            title = input("Enter task title: ").strip()
            description = input("Enter task description: ").strip()
            new_task = Task(title=title, description=description)
            todo.add_task(new_task)
            print(f"Task '{title}' added successfully.")

        elif choice == "3":
            title = input("Enter the title of the task to mark as completed: ").strip()
            message = todo.task_completed(title)
            print(message)

        elif choice == "4":
            title = input("Enter the title of the task to update: ").strip()
            new_description = input("Enter new description: ").strip()
            updated = todo.update_task(title, description=new_description)
            if updated:
                print(f"Task '{title}' updated successfully.")
            else:
                print(f"Task '{title}' not found.")

        elif choice == "5":
            title = input("Enter the title of the task to delete: ").strip()
            todo.remove_task(title)
            print(f"Task '{title}' removed (if it existed).")

        elif choice == "6":
            keyword = input("Enter a keyword to search for: ").strip()
            matches = todo.search_task(keyword)
            if matches:
                print("\nSearch Results:")
                for task in matches:
                    status = "✅" if task.completed else "❌"
                    print(f"- {task.title}: {task.description} ({status})")
            else:
                print("No matching tasks found.")

        elif choice == "7":
            print("Goodbye 👋🏽")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
