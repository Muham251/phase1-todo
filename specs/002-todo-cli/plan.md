# Architectural Plan: Phase I - In-Memory Python Console Todo App

## Architecture:
- **Layered design**: CLI interface → application logic → in-memory store
- **Core todo logic**: Isolated from input/output to ensure separation of concerns.
- **Runtime**: Single process, no external dependencies.

## Component structure:
- `cli/`: Handles command parsing, user prompts, and output formatting.
- `core/`: Contains the todo item data model and the core CRUD (Create, Read, Update, Delete) and "Mark Complete" business logic.
- `store/`: Manages the in-memory collection of tasks and their state.
- `main.py`: The main entrypoint that wires all components together and starts the application loop.

## Key decisions:
- **Storage**: Use simple Python data structures (e.g., a list of dictionaries) for the in-memory store. This is sufficient for the non-persistent requirement.
- **Identification**: Identify each todo item by a unique, incrementally assigned integer ID. This provides a simple way for users to reference specific tasks.
- **Interaction Model**: Use explicit commands (e.g., `add`, `update`, `delete`) rather than free-text input to ensure predictable behavior and a clear user interface.

## Workflow:
1.  Define the spec-compliant behavior for each command based on `spec.md`.
2.  Break down the implementation into discrete agent tasks corresponding to the features: Add, Update, Delete, View, and Mark Complete.
3.  Implement each feature strictly following the spec and plan.
4.  Perform a manual review after each major feature implementation to ensure quality and adherence to the plan.

## Validation strategy:
- **Functional Testing**: Manually execute console workflows for all 5 core features to ensure they work as expected.
- **Persistence Test**: Verify that no data persists across application restarts, confirming the "in-memory" requirement.
- **Code Review**: Confirm a clean separation of concerns between the `cli`, `core`, and `store` components and ensure the code is readable and maintainable.
