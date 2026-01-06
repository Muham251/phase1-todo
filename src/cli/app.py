import sys
from service.todo_service import TodoService
from repositories.in_memory_repository import InMemoryTodoStore

class TodoApp:
    """The command-line interface for the Todo application."""

    def __init__(self):
        self.service = TodoService(InMemoryTodoStore())
        self.menu = {
            "1": ("Add Task", self._add_task),
            "2": ("View All Tasks", self._view_tasks),
            "3": ("Update Task", self._update_task),
            "4": ("Delete Task", self._delete_task),
            "5": ("Mark Task Complete", self._mark_complete),
            "6": ("Mark Task Incomplete", self._mark_incomplete),
            "7": ("Exit", self._exit),
        }

    def _display_menu(self):
        print("\n--- Todo Menu ---")
        for key, (text, _) in self.menu.items():
            print(f"({key}) {text}")
        print("-----------------")

    def run(self):
        """Runs the main application loop."""
        print("--- In-Memory Python Todo App ---")
        while True:
            self._display_menu()
            choice = input("Enter your choice (1-7): ").strip()
            
            action_tuple = self.menu.get(choice)
            if action_tuple:
                _, action_method = action_tuple
                try:
                    action_method()
                except (ValueError, IndexError) as e:
                    print(f"\nError: {e}")
            else:
                print("\nError: Invalid choice. Please enter a number between 1 and 7.")

    def _add_task(self):
        title = input("Enter the task title: ").strip()
        if not title:
            raise ValueError("Task title cannot be empty.")
        self.service.add_todo(title)
        print("\nTask added successfully, congratulations!")

    def _view_tasks(self):
        todos = self.service.view_todos()
        print("\n--- All Tasks ---")
        if not todos:
            print("No tasks yet!")
        else:
            for todo in todos:
                status_icon = "✓" if todo.completed else "✗"
                print(f"[{status_icon}] ID: {todo.id} - {todo.title}")
        print("-----------------")

    def _get_task_id(self):
        """Helper to get a valid task ID from the user."""
        try:
            task_id_str = input("Enter the task ID: ").strip()
            return int(task_id_str)
        except ValueError:
            raise ValueError("Invalid ID. Please enter a number.")

    def _update_task(self):
        task_id = self._get_task_id()
        new_title = input("Enter the new task title: ").strip()
        if not new_title:
            raise ValueError("New task title cannot be empty.")
        try:
            self.service.update_todo(task_id, new_title)
            print(f"\nTask {task_id} updated successfully.")
        except ValueError:
            print(f"\nError: ID {task_id} not found.")
            self._view_tasks()

    def _delete_task(self):
        task_id = self._get_task_id()
        try:
            self.service.delete_todo(task_id)
            print(f"\nTask {task_id} deleted successfully.")
        except ValueError:
            print(f"\nError: ID {task_id} not found.")
            self._view_tasks()

    def _mark_complete(self):
        task_id = self._get_task_id()
        try:
            self.service.complete_todo(task_id)
            print(f"\nTask {task_id} marked as complete.")
        except ValueError:
            print(f"\nError: ID {task_id} not found.")
            self._view_tasks()

    def _mark_incomplete(self):
        task_id = self._get_task_id()
        try:
            self.service.uncomplete_todo(task_id)
            print(f"\nTask {task_id} marked as incomplete.")
        except ValueError:
            print(f"\nError: ID {task_id} not found.")
            self._view_tasks()

    def _exit(self):
        print("\nGoodbye!")
        sys.exit(0)