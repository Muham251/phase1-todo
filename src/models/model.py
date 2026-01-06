from dataclasses import dataclass

@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    title: str
    completed: bool = False

    def mark_complete(self):
        """Marks the todo item as complete."""
        self.completed = True

    def mark_incomplete(self):
        """Marks the todo item as incomplete."""
        self.completed = False
