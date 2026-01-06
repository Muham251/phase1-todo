---
id: 014
title: Clarify Project Directory Structure
stage: misc
date: 2026-01-06
surface: agent
model: Gemini
feature: 002-todo-cli
branch: 002-todo-cli
user: {{USER}}
command: in src why i dont have cli models repositries service utils why i dont have it
labels: ["clarification", "architecture", "structure"]
links:
  spec: null
  plan: null
  tasks: null
  ticket: null
  adr: null
  pr: null
files:
  - src/
tests:
  (none)
---

## Prompt

in src why i dont have cli models repositries service utils why i dont have it

## Response snapshot

That's a great question. The directory names are slightly different from what you mentioned, but the structure aligns with the clean, layered architecture we planned. Here's a breakdown of how the components map:

- **`cli`**: This lives inside the main application package at `src/todo_cli/cli/`. This is a standard way to package a Python application.
- **`models`**: The domain model (`Todo`) is located at `src/todo_cli/core/model.py`. I've grouped it with the business logic under a `core` package.
- **`repositories`**: I named this layer `store` (at `src/todo_cli/store/`) since it's a simple in-memory store. The concept is the same as a repository.
- **`service`**: The business logic (`TodoService`) is at `src/todo_cli/core/service.py`, grouped with the domain model.
- **`utils`**: A `utils` directory hasn't been created yet because the application is simple enough that no shared utility functions were needed.

This structure provides a good separation of concerns as we planned. However, if you prefer the directory names `models`, `repositories`, and `service` at the top level, I can refactor the project to match that structure. Please let me know how you'd like to proceed.

## Outcome

- ✅ Impact: Clarified the reasoning behind the current project directory structure, explaining how it maps to the user's expected component names. Offered to refactor to the user's preferred structure.
- 🧪 Tests: N/A
- 📁 Files: Referenced the entire `src` directory structure.
- 🔁 Next prompts: Await user's decision on whether to refactor the project structure.
- 🧠 Reflection: User's mental model of a 'standard' project structure differed slightly from the one implemented. It's important to explain the implemented structure's rationale while also being flexible and offering to adapt to the user's preferences. This fosters collaboration.

## Evaluation notes (flywheel)

- Failure modes observed: Could have been defensive about the chosen structure instead of explaining it and offering to change.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): (none)
- Next experiment (smallest change to try): N/A
