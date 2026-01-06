---
id: 020
title: Clarify CLI Interaction Model
stage: misc
date: 2026-01-06
surface: agent
model: Gemini
feature: 002-todo-cli
branch: 002-todo-cli
user: {{USER}}
command: |-
  \armish\work\ai\hackathon 2\phase1-todo> cd src
  PS D:\armish\work\ai\hackathon 2\phase1-todo\src> python main.py
  --- In-Memory Python Todo App ---

  Available commands:
    add <title>       - Add a new todo
    view              - View all todos
    update <id> <new_title> - Update a todo's title
    complete <id>     - Mark a todo as complete
    delete <id>       - Delete a todo
    help              - Show this help message
    exit              - Exit the application

  >
  > its not asking for my choice please do correction
labels: ["clarification", "user-guidance", "cli"]
links:
  spec: null
  plan: null
  tasks: null
  ticket: null
  adr: null
  pr: null
files:
  - src/cli/app.py
tests:
  (none)
---

## Prompt

\armish\work\ai\hackathon 2\phase1-todo> cd src
PS D:\armish\work\ai\hackathon 2\phase1-todo\src> python main.py
--- In-Memory Python Todo App ---

Available commands:
  add <title>       - Add a new todo
  view              - View all todos
  update <id> <new_title> - Update a todo's title
  complete <id>     - Mark a todo as complete
  delete <id>       - Delete a todo
  help              - Show this help message
  exit              - Exit the application

>
> its not asking for my choice please do correction

## Response snapshot

Great news, the application is running perfectly! The `>` symbol is the prompt waiting for your command.

This is a command-line interface, not a menu where you select a number. You need to type the command you want to run directly into the prompt.

For example, to add a new todo item, type this and press Enter:

**`add Go to the gym`**

After you do that, you can type **`view`** to see your new todo item in the list.

Try typing a few commands like `add`, `view`, and `exit` to get a feel for it!

## Outcome

- ✅ Impact: Guided the user on how to interact with the command-line interface after they successfully ran the application but misunderstood the input mechanism. This clarification prevents unnecessary code changes.
- 🧪 Tests: N/A
- 📁 Files: Referenced `src/cli/app.py` to understand the application's input loop.
- 🔁 Next prompts: Await user's confirmation that they can now interact with the application.
- 🧠 Reflection: The user successfully ran the application but had a different mental model for the interface (menu vs. CLI). This highlights the importance of providing clear, explicit usage instructions, even for standard interaction patterns like a CLI. It's a reminder that what's obvious to a developer might not be to a user.

## Evaluation notes (flywheel)

- Failure modes observed: Could have misinterpreted the user's request as a bug report and attempted to change the code to a menu-driven system, which would have contradicted the project's specification.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): (none)
- Next experiment (smallest change to try): N/A
