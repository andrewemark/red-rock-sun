---
name: worklist
description: The feature list and workflow for this repo (Red Rock wall sun) in docs/tasks/, one file per feature with a checklist and its own work log, git branches task/<slug> as claims, and initiatives in docs/tasks/initiatives/ that group several tasks into one large feature. Use it whenever the user asks what to work on next, to pick up / continue / start / finish / review / merge a task or feature, to add something to the list or backlog, what's in progress or done, or to "keep developing", and when a session starts work on a feature here, even if they never say "task" or "worklist". Also when splitting work across parallel sessions, when a request is too big for one task (plan it as an initiative), or when the user asks how an initiative / epic / large feature is going.
---

# Worklist

The feature list lives in `docs/tasks/`: one file per feature. Read [docs/tasks/README.md](../../../docs/tasks/README.md)
for the file format and lifecycle; this skill is the step-by-step. One session works on one task, on its own branch,
so several sessions can run in parallel and each branch can be reviewed on its own.

## Where things stand

```bash
python3 scripts/tasks.py         # board: in progress, awaiting review, ready, blocked, parked, done
python3 scripts/tasks.py next    # top of Ready
python3 scripts/tasks.py initiative [slug]   # large features: progress, or one initiative's tasks by state
python3 scripts/tasks.py next -i <slug>      # next ready task within one initiative
```

Read the coordinator's status first, if it exists: `/Users/andrewmark/local-projects/red_rock_sun/docs/coordinator/STATUS.md` (full path: the folder is not
in git). It says what matters now and which lines of work are running; the board's order follows it. If the two
disagree, say so to the user and go by the status.

Tell the user the board in a few lines (active initiatives with progress, what's in progress, awaiting review, the
top 3 ready) before starting anything, unless they already named the task. If they name an initiative ("keep going on
the photo topos"), pick from `next -i <slug>` and follow the order in its Plan.

## Pick up a task

1. Choose: the task the user named, else `tasks.py next`. Skip anything In progress (someone has the branch) or
   Parked (waiting on the user: ask them instead).
2. Read the task file and anything its Notes link to. If Why or Done when is vague, sharpen it with the user first.
   Look at `user:` in its front matter. `hands-on` means the user is in the loop throughout: show them things and
   ask as you go. `check` (the default) means run on your own as far as you can and end with a staged check; you
   may still stop and ask when a decision is really theirs. If the task was sent back, `tasks.py review <slug>`
   and the board show the user's note: start from it.
3. Claim it by creating its branch from `main`, in its own worktree:
   - In the Claude desktop app, start the work as its own session with `use_worktree: true` and
     `branch_name: task-<slug>`, so the branch name contains `task-<slug>`.
   - Otherwise: `git worktree add ../red_rock_sun-<slug> -b task/<slug> main`.
   The branch is the claim: `tasks.py` shows it as In progress for every other session.
4. Add a first work log entry: today's date heading and the plan in a few bullets.

## While working (on the branch)

- Commit on the branch as pieces land. Never commit to main from a task.
- Keep the task's `## Work log` as you go, under `### YYYY-MM-DD` headings, newest last: what changed (files),
  decisions and why, numbers before/after, commands worth repeating, and what is not verified. Same style as the
  implementation-log skill. This is the record a reviewer and a later session read.
- Tick `## Done when` boxes as they become true. If the scope changes, edit the boxes and say why in the log.
- Follow CLAUDE.md: keep `web/sun.js` and the inline copy in sync, keep `web/how-it-works.html` true but conceptual (edit it only
  when a change makes it wrong; details go in README and the log), run "Validating changes".
- Touch only this task's file in `docs/tasks/`. Follow-ups you discover become new task files
  (`tasks.py new <slug> "Title"`), which don't conflict. Don't edit `BOARD.md` or `docs/implementation-log/` on a branch.
- If you rebuild generated data (`web/walls/*.json`, `data/build_stats.json`, overview), commit it, and say so in the
  log so the merge can rebuild instead of hand-merging.
- Don't deploy from a branch.

## Finish

1. All Done when boxes ticked (or removed with a reason in the log), checks pass, `python3 scripts/tasks.py check` OK.
2. In the task file: `status: done`, `done: YYYY-MM-DD`, and a last log entry with **Review notes**: what changed,
   how it was checked, what to look at, anything left as a new task. End the notes with **What this changes**,
   three short lines: what question this answered (with the number that answers it), what it makes unnecessary
   (tasks that can be dropped, shrunk or re-ordered), and what it makes worth doing next. "Nothing" is an
   allowed answer to each. The coordinator reads these lines to keep the project's picture current.
3. Fill in the task file's `## How to check` section (above the work log). It is what the user sees on the
   review page, so write it for someone who has two minutes and has not read the log:
   - First line: how long it takes ("About 2 minutes").
   - Three to five numbered steps. Each is a link that opens the thing at the exact state to look at (the site's
     addresses carry the wall, date and time) plus one sentence saying what they should see. Never "run the
     tests": that is evidence you report, not a step for them.
   - The evidence you already captured, as bullets: before and after pictures or recordings, and the numbers.
     Commit pictures under `docs/tasks/checks/<slug>/` and link them as `![what](checks/<slug>/name.png)`. Nothing
     private (no photos that must stay out of git).
   - "Not checked:" what you did not verify, plainly.
   - On a `hands-on` task, also list what the user accepted along the way, in their words, with the time.
4. Commit. The board now shows the task as Awaiting review, and it appears on the review page
   (`python3 scripts/review.py`, launch entry `review`, http://localhost:8020; as text: `tasks.py review`).
5. Stage the check before you end your turn: have the thing running and open at the first step's state, show the
   pictures in the conversation, give the steps, and ask one yes-or-no question (does it pass?). Tell the user the
   branch name and that the same check is on the review page. Don't merge unless the user says yes.
   If they say no, write what was wrong as a dated log line, set `status: todo` on the branch and carry on.
6. Wait for the decision without holding the turn: start `python3 scripts/tasks.py review --wait <slug>` as a
   background command and end your turn. It exits when the user presses Approve or Send back on the review page
   for your current commit, and you are woken with the decision and its note. Then act on it at once: approved
   with no note, merge as below; approved with a note, do what the note asks first (if that changes the branch,
   stage the check and wait again); sent back, fix what the note says, then stage and wait again. If the user
   answers in the conversation instead, that is the same decision: stop the background wait.

## Merge and deploy (on main, when the user says so)

The user says so either in the conversation or by pressing Approve on the review page, which means "merge it and
deploy it": the board then shows the task as `APPROVED by the user`. Close the task out in one go, without asking
again: merge, checks, board, daily log, deploy if the task changed anything the site serves (run `scripts/deploy.sh` in the main checkout, never in a
worktree: only the main checkout is linked to the site's Vercel project; look at the live page afterwards). End your turn with one line
that states it plainly: merged at which commit, deployed or not and when, anything left open. The coordinator
reads that line. An approval holds only for the commit it was given on. If it carries a note, the note is a
condition or a request: read it, do what it asks first, and if that changes the branch the task goes back to
waiting for the user's check. Before
merging, set `checked: YYYY-MM-DD` in the task file on the branch. `SENT BACK` is the opposite: do not merge;
the note says what to fix.

```bash
git merge --no-ff <branch>                      # rebuild generated data instead of hand-merging conflicts in it
python3 scripts/tasks.py check
python3 scripts/tasks.py board --write          # refresh docs/tasks/BOARD.md
```

If the task has an `initiative:`, update `docs/tasks/initiatives/<slug>.md` too (boxes, work log, Plan); when all its
tasks are done and its boxes ticked, set it `status: done` with a `done:` date.

Then a short entry in today's daily log (implementation-log skill) linking the task file, commit and deploy
(`scripts/deploy.sh`, from main only; an approval covers it, see above; an explore task ships nothing). Tidying up (archiving the session, removing the worktree, deleting the merged branch) is the coordinator's job,
because a session cannot remove the worktree it runs in: say in your last line what you left behind (worktree,
branch, any server still running, anything ignored by git that exists only in your worktree). If no coordinator
is in use, remove what you can (`git worktree remove …`, `git branch -d …`) and tell the user the rest.

## Plan a large feature (initiative)

When a request needs several tasks (more than one branch, or parts that land in a set order), group them:

1. `python3 scripts/tasks.py initiative new <slug> "Title" -p <1-5>`, then fill in `docs/tasks/initiatives/<slug>.md`:
   Goal (what the user gets), Done when (outcomes for the whole thing), Plan (order, what can run in parallel, which
   tasks touch the same files, out of scope), Decisions.
2. Create each task with `-i <slug>` (or add `initiative: <slug>` to an existing task), with `depends` for real
   ordering constraints. Each task still has to be reviewable and mergeable on its own.
3. Things only the user can provide (photos, a choice, an account) become a parked task in the initiative.
4. `tasks.py check`, and `board --write` on main. Tell the user the initiative and its tasks in order.

The initiative file is edited on main only. On merge of one of its tasks: tick the initiative's boxes that became
true, add a work log line (task, commit), and revise the Plan if the work showed it was wrong.

## Exploratory tasks

A task with `kind: explore` (board shows `(explore)`) answers questions instead of shipping a change. Read
"Exploratory tasks" in docs/tasks/README.md. In short: work through the Done when questions in order, write the answers
with evidence (numbers, example records, images) in the findings file the task names under `docs/ideas/`, keep the
trail in the work log, leave `web/`, `pipeline/` (code and the configuration in `region.json` and `canyons/`) and generated data alone, and finish with a
recommendation plus new follow-up task files. Show the user anything surprising early rather than at the end:
explorations change plans. Being thorough matters more than being fast here; check claims against the data rather
than one page.

## Add a task

`python3 scripts/tasks.py new <slug> "Title" -p <1-5> [-d dep-slug,…] [-a area] [-i initiative] [-k explore]`, then fill in Why (the problem for
someone using the site) and Done when (checkable outcomes, not steps). Use `status: parked` with a `waiting:` line for
things only the user can do. Adding task files is fine on any branch; on main, refresh the board.

## Running several in parallel

Pick tasks from Ready that touch different areas (the `area` field helps; two `viewer` tasks will both edit
`web/index.html` and conflict). Start each as its own session with its own worktree and `task-<slug>` branch, and keep
the merge order in mind: smaller and test-only tasks first.
