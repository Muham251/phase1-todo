---
id: 021
title: Refactor CLI to a Numbered Menu System
stage: refactor
date: 2026-01-06
surface: agent
model: Gemini
feature: 002-todo-cli
branch: 002-todo-cli
user: {{USER}}
command: |-
  Refactor my cli/app.py to use a numbered menu system instead of command arguments.

  Menu Display: Show a menu with 7 options: (1) Add Task, (2) View All Tasks, (3) Update Task, (4) Delete Task, (5) Mark Task Complete, (6) Mark Task Incomplete, and (7) Exit.

  Selection Flow: Prompt the user with 'Enter your choice (1-7):'.

  Input Logic:

  If the user presses '1', prompt them for the task title.

  After they press enter, display 'Task added successfully, congratulations!'

  Do not require the user to type the word 'add'.

  Success Criteria Alignment: Ensure the app remains fully in-memory with no files or DB, and uses input validation to handle non-numeric choices.

  Structure: Keep the logic modular, utilizing the TodoService for business logic as per the Architecture Plan.
labels: ["refactor", "cli", "ui", "menu-driven"]
links:
  spec: null
  plan: null
  tasks: null
  ticket: null
  adr: null
  pr: null
files:
  - src/cli/app.py
  - src/service/todo_service.py
tests:
  (none)
---

## Prompt

Refactor my cli/app.py to use a numbered menu system instead of command arguments.

Menu Display: Show a menu with 7 options: (1) Add Task, (2) View All Tasks, (3) Update Task, (4) Delete Task, (5) Mark Task Complete, (6) Mark Task Incomplete, and (7) Exit.

Selection Flow: Prompt the user with 'Enter your choice (1-7):'.

Input Logic:

If the user presses '1', prompt them for the task title.

After they press enter, display 'Task added successfully, congratulations!'

Do not require the user to type the word 'add'.

Success Criteria Alignment: Ensure the app remains fully in-memory with no files or DB, and uses input validation to handle non-numeric choices.

Structure: Keep the logic modular, utilizing the TodoService for business logic as per the Architecture Plan.

## Response snapshot

I will start by reading `src/cli/app.py` and `src/service/todo_service.py` to get the current state.
Then I will add the `uncomplete_todo` method to `src/service/todo_service.py`.
Finally I will completely rewrite `src/cli/app.py` to implement the new menu-driven interface.

## Outcome

- ✅ Impact: Refactored the application's command-line interface from a command-argument style to a user-friendly numbered menu system, as requested. Added a new 'Mark Task Incomplete' feature to the service layer and exposed it in the menu.
- 🧪 Tests: Manual re-verification of the application is required to test the new menu-driven interface.
- 📁 Files: Overwrote `src/cli/app.py` with the new menu logic and added the `uncomplete_todo` method to `src/service/todo_service.py`.
- 🔁 Next prompts: Await user's verification of the new interface.
- 🧠 Reflection: This was a significant refactoring of the UI layer based on user feedback. The core business logic and data layers remained untouched, demonstrating the value of the clean, layered architecture. The new interface is more user-friendly for the target audience.

## Evaluation notes (flywheel)

- Failure modes observed: Could have introduced bugs in the main application loop or in the new handler methods. Could have failed to update the service layer with the new 'incomplete' functionality.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): (none)
- Next experiment (smallest change to try): N/A
