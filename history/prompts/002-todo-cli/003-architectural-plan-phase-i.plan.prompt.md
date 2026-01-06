---
id: 003
title: Architectural Plan for Phase I Todo App
stage: plan
date: 2026-01-06
surface: agent
model: Gemini
feature: 002-todo-cli
branch: 002-todo-cli
user: {{USER}}
command: |-
  ``` for sp.plan Phase I: In-Memory Python Console Todo App

  Architecture:
  - Layered design: CLI interface → application logic → in-memory store
  - Core todo logic isolated from input/output
  - Single runtime process, no external dependencies

  Component structure:
  - cli/: command parsing, user prompts, output formatting
  - core/: todo model and CRUD operations
  - store/: in-memory task collection and state management
  - main entrypoint to wire components together

  Key decisions:
  - Use simple Python data structures (list/dict) for storage
  - Identify todos by incremental ID
  - Explicit commands over free-text input for predictability

  Workflow:
  - Define spec-compliant behavior for each command
  - Break features into agent tasks (Add, Update, Delete, View, Complete)
  - Implement strictly via Claude Code
  - Manual review after each iteration

  Validation strategy:
  - Run console flows for all 5 features
  - Verify no persistence across restarts
  - Confirm clean separation of concerns and readable code
  ```
labels: ["planning", "phase-i", "architecture"]
links:
  spec: specs/002-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-todo-cli/plan.md
tests:
  (none)
---

## Prompt

``` for sp.plan Phase I: In-Memory Python Console Todo App



Architecture:

- Layered design: CLI interface → application logic → in-memory store

- Core todo logic isolated from input/output

- Single runtime process, no external dependencies



Component structure:

- cli/: command parsing, user prompts, output formatting

- core/: todo model and CRUD operations

- store/: in-memory task collection and state management

- main entrypoint to wire components together



Key decisions:

- Use simple Python data structures (list/dict) for storage

- Identify todos by incremental ID

- Explicit commands over free-text input for predictability



Workflow:

- Define spec-compliant behavior for each command

- Break features into agent tasks (Add, Update, Delete, View, Complete)

- Implement strictly via Claude Code

- Manual review after each iteration



Validation strategy:

- Run console flows for all 5 features

- Verify no persistence across restarts

- Confirm clean separation of concerns and readable code

```

## Response snapshot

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

## Outcome

- ✅ Impact: Created the architectural plan document for the In-Memory Python Console Todo App, detailing the layered design, component structure, key decisions, workflow, and validation strategy for Phase I.
- 🧪 Tests: N/A
- 📁 Files: Created `specs/002-todo-cli/plan.md`.
- 🔁 Next prompts: Proceed to define implementation tasks (sp.task).
- 🧠 Reflection: The user provided a comprehensive plan directly, which streamlined the planning phase. This indicates a clear vision for the project.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): (none)
- Next experiment (smallest change to try): N/A
