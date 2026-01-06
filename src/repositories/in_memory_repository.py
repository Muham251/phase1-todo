from typing import List, Optional

from models.model import Todo


class InMemoryTodoStore:
    """Manages a collection of Todo items in memory."""

    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id = 1

    def add(self, title: str) -> Todo:
        """Adds a new todo item."""
        todo = Todo(id=self._next_id, title=title)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get(self, todo_id: int) -> Optional[Todo]:
        """Gets a single todo item by its ID."""
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def get_all(self) -> List[Todo]:
        """Gets all todo items."""
        return self._todos

    def delete(self, todo_id: int) -> bool:
        """Deletes a todo item by its ID."""
        todo = self.get(todo_id)
        if todo:
            self._todos.remove(todo)
            return True
        return False