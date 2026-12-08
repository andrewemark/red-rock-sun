# Tasks: the feature list

One markdown file per feature or fix in this folder, with its own checklist and work log. Git branches show who is
working on what. There is no server and no GitHub: just files and branches. The skill
[`.claude/skills/worklist/SKILL.md`](../../.claude/skills/worklist/SKILL.md) is the step-by-step for agents.

```bash
python3 scripts/tasks.py            # the board: in progress, awaiting review, ready, blocked, parked, done
python3 scripts/tasks.py next       # what to pick up next (-i <initiative> for one initiative's next)
python3 scripts/tasks.py initiative # initiatives and their progress; add a slug for one initiative's tasks
python3 scripts/tasks.py check      # validate the task and initiative files
```

[BOARD.md](BOARD.md) is a snapshot of the board, regenerated on `main` after merges. Never edit it by hand.

## A task file

`docs/tasks/<slug>.md`, where the slug is lowercase words joined by `-` (for example `lit-terrain-reflection`). Create
one with `python3 scripts/tasks.py new <slug> "Title" -p 2 -d other-slug -a area`.

```markdown
---
title: Reflected light only from terrain in view that is lit
status: todo        # todo | parked | done
priority: 2         # 1 = first; Ready tasks are ordered by this, then by created
depends: [other-slug]
area: sun-model     # sun-model, viewer, routes, pipeline, deploy, docs, tests, validation
kind: build         # build (default) | explore: answers questions, writes findings, ships no site changes
initiative: photo-topos   # optional: the initiative this task is part of
created: 2026-12-08
done:               # date it was finished
waiting:            # parked only: what the user needs to decide or do
user: check         # check: runs alone and ends with a staged check | hands-on: needs the user throughout
checked:            # date the user approved the finished work
---
## Why          the problem for someone using the site
## Done when    checkboxes; all ticked before status: done
## Notes        design, links, open questions
## How to check filled in at the finish: minutes, numbered steps (a link plus what should be seen), evidence, not checked
## Work log     ### YYYY-MM-DD headings, newest last: what changed, decisions and why, numbers, what's not verified
```

## The user's check
A finished task waits for the user's check before it merges. `python3 scripts/review.py` (launch entry `review`,
http://localhost:8020) shows every waiting task with its "How to check" ready to follow, and Approve and Send back
buttons; `python3 scripts/tasks.py review` prints the same list. The decision is kept outside the working tree
(in the git folder, shared by all worktrees), holds only for the commit it was made on, and shows on the board.
Approve means merge and deploy. The task's session waits on `tasks.py review --wait <slug>`, is woken by the
decision, and closes the task out: merge, deploy, tidy up; or fixes what a send-back note says.

A finished task's last log entry carries review notes that end with **What this changes** (what it answered, what
it makes unnecessary, what it makes worth doing next). The order of the board follows the coordinator's picture of
what matters (`/Users/andrewmark/local-projects/red_rock_sun/docs/coordinator/`, not in git); the coordinator sets `priority:` on main and
records each change in its journal.

## Initiatives: a large feature made of several tasks

When a request is too big for one branch (several tasks that only together give the user what they asked for), it
becomes an initiative: `docs/tasks/initiatives/<slug>.md`, made with
`python3 scripts/tasks.py initiative new <slug> "Title" -p 1`. Tasks join it with `initiative: <slug>` (or
`tasks.py new … -i <slug>`); the initiative doesn't list its tasks by hand, `tasks.py initiative <slug>` does.

```markdown
---
title: Walls and routes placed from photos
status: active      # active | parked | done
priority: 1
created: 2026-12-08
done:
waiting:            # parked only
---
## Goal         what the user gets when all of it is finished
## Done when    outcomes for the whole initiative, not a copy of the tasks' boxes
## Plan         order the tasks land in and why (which can run in parallel, which touch the same files); out of scope
## Decisions    choices that span several tasks, dated
## Work log     ### YYYY-MM-DD: merges, re-plans, tasks added or dropped
```

An initiative is never claimed or branched: its tasks are. Its file is edited on main, like the board: when a task of
it merges, tick the initiative's boxes that became true and add a line to its work log. It is `done` when its Done when
boxes are ticked and every task in it is done (`tasks.py check` enforces the second). A task belongs to at most one
initiative; small standalone tasks have none.

## Exploratory tasks (`kind: explore`)

For "go and find out" work: a new data source, a method to try, a question to answer before planning the build.
The board marks them `(explore)`. Same branch, claim and review flow as any task, but:

- **Why** says what decision the findings feed. **Done when** is a list of questions, each answered (or "can't tell,
  because…") in the findings, plus a recommendation and the follow-up tasks it implies.
- **Findings** go in `docs/ideas/<topic>.md` (so build tasks can link them); the work log keeps the trail: what was
  tried, commands, numbers, dead ends.
- **No site changes:** don't touch `web/`, `pipeline/` (code and the configuration in `region.json` and `canyons/`) or generated data. Throwaway code goes in the
  session's scratch space; a tool worth keeping goes in `tools/` with a usage line.
- Downloaded data stays in a gitignored folder under `data/`; note its source and licence in the findings.
- Finish by creating the follow-up build tasks (`tasks.py new … -i <initiative>`). Changes the findings imply for
  other existing tasks go in the findings as recommendations; they are applied on main at merge (a branch only edits
  its own task file).

## Lifecycle

| State on the board | What makes it so |
| --- | --- |
| Ready | `status: todo` on main, all `depends` done, no task branch |
| Blocked | `status: todo` with a dependency not done |
| In progress | a branch named `task/<slug>` (or containing `task-<slug>`) exists and isn't merged |
| Awaiting review | that branch's copy of the file says `status: done` |
| Done | `status: done` on main, i.e. the branch was merged |
| Parked | `status: parked`: waiting on the user (a decision, an account, a photo) |

1. **Pick:** the top of Ready (`tasks.py next`), unless the user says otherwise.
2. **Claim:** create the branch `task/<slug>` from `main`, in its own worktree so sessions don't share files. The
   branch is the claim, so nobody else picks the same task.
3. **Work:** commit on the branch. Keep the task's work log as you go and tick its Done when boxes.
4. **Finish:** all boxes ticked, `status: done`, `done:` date, a last work log entry with what to look at in review.
5. **Review:** the user reviews `git diff main...task/<slug>` and asks for changes or a merge.
6. **Merge, on main:** `git merge --no-ff task/<slug>`, rebuild any generated data that conflicted, then
   `python3 scripts/tasks.py board --write`, a line in the [daily log](../implementation-log/), and deploy if asked.
   Delete the branch afterwards.

## Rules that keep parallel branches mergeable

- On a task branch, change only that task's file in `docs/tasks/` (adding new task files for follow-ups is fine).
  Don't edit BOARD.md or the daily log there; they are written on main.
- Don't edit an initiative file on a task branch: decisions that span tasks go in your task's work log, and are
  copied into the initiative on main at merge time. New follow-up tasks may name the initiative.
- Generated data (`web/walls/*.json`, `data/build_stats.json`, `web/walls/overview.json`) conflicts easily. If two
  branches rebuilt it, resolve by rebuilding on main after the merge, not by hand.
- Deploy only from main.
