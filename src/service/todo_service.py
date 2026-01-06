from typing import List, Optional

from models.model import Todo
from repositories.in_memory_repository import InMemoryTodoStore


class TodoService:
    """Core application logic for managing todos."""

    def __init__(self, store: InMemoryTodoStore):
        self._store = store

    def add_todo(self, title: str) -> Todo:
        """Adds a new todo."""
        if not title:
            raise ValueError("Title cannot be empty.")
        return self._store.add(title)

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """Gets a single todo."""
        return self._store.get(todo_id)

    def view_todos(self) -> List[Todo]:
        """Returns all todos."""
        return self._store.get_all()

    def update_todo(self, todo_id: int, new_title: str) -> Todo:
        """Updates a todo's title."""
        if not new_title:
            raise ValueError("New title cannot be empty.")
        
        todo = self._store.get(todo_id)
        if not todo:
            raise ValueError(f"Todo with ID {todo_id} not found.")
        
        todo.title = new_title
        return todo

    def complete_todo(self, todo_id: int) -> Todo:
        """Marks a todo as complete."""
        todo = self.get_todo(todo_id)
        if not todo:
            raise ValueError(f"Todo with ID {todo_id} not found.")
        
        todo.mark_complete()
        return todo

    def uncomplete_todo(self, todo_id: int) -> Todo:
        """Marks a todo as incomplete."""
        todo = self.get_todo(todo_id)
        if not todo:
            raise ValueError(f"Todo with ID {todo_id} not found.")
        
        todo.mark_incomplete()
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """Deletes a todo."""
        deleted = self._store.delete(todo_id)
        if not deleted:
            raise ValueError(f"Todo with ID {todo_id} not found.")
        return deleted
