# Docs: start here

Coming back to the project? Read this page, then run `python3 scripts/tasks.py` to see where things stand.

| Where | What it holds | Updated |
| --- | --- | --- |
| [../README.md](../README.md) | What the project is, quick start, data format, deploy | when commands or formats change |
| [../CLAUDE.md](../CLAUDE.md) | Conventions, files that must stay in sync, traps, how to validate a change | when a new rule or trap turns up |
| [tasks/](tasks/README.md) | **The feature list.** One file per feature: why, done-when checklist, notes, its own work log. [BOARD.md](tasks/BOARD.md) is the snapshot | on every task branch |
| [tasks/initiatives/](tasks/README.md#initiatives-a-large-feature-made-of-several-tasks) | **Large features** that group several tasks: goal, outcomes, order, cross-task decisions | on main, at each merge |
| [implementation-log/](implementation-log/README.md) | **What landed on main, day by day:** merges, deploys, decisions, procedures worth repeating | on main |
| [ideas/](ideas/) | Longer design notes that tasks link to; [prior-art.md](ideas/prior-art.md) lists similar tools | when thinking ahead |
| [../web/how-it-works.html](../web/how-it-works.html) | The public method page (`/how-it-works`): the physics, the basic computation, the limits; kept short | only when a change makes it wrong |
| [HOW_IT_WORKS.md](HOW_IT_WORKS.md) | Engineer tour, held uncommitted (see task `how-it-works-md`) | |

## Working on it

- **What's next:** `python3 scripts/tasks.py next`, or the Ready list on the board.
- **Doing a task:** follow [tasks/README.md](tasks/README.md), or ask Claude to "pick up the next task" (skill:
  `worklist`). Each task gets its own branch `task/<slug>`, so several sessions can work in parallel.
- **Adding an idea:** `python3 scripts/tasks.py new <slug> "Title" -p 3`, then fill in Why and Done when.
- **A large feature:** `python3 scripts/tasks.py initiative new <slug> "Title"`, then tasks with `-i <slug>`;
  `python3 scripts/tasks.py initiative <slug>` shows how far it got.
- **Reviewing:** `git diff main...task/<slug>`, and read the task's work log for what to look at.
