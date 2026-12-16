---
name: implementation-log
description: Keep a daily implementation log for this repo (Red Rock wall sun) in docs/implementation-log/YYYY-MM-DD.md. Use it whenever you change code, wall or route data, the viewer, the pipeline or the deployment here, finish a piece of work, commit or deploy, and whenever the user asks what was done, why something is the way it is, or how to do a task (rebuild walls, place a route, deploy), even if they never say "log". Append to today's file, creating it if missing, before you end a working session. On a task branch (task/<slug>, see the worklist skill) write the log in that task's file instead; the daily log is written on main.
---

# Daily implementation log

The log is the project's memory between sessions: what changed, why, what was decided, and how to repeat the
tricky procedures. Git history says *what* changed; the log says *why* and *how*, which is what a later session
(or the user, months from now) needs to pick the work back up without re-deriving it.

## Where and when

- **On a task branch** (`task/<slug>`, see the worklist skill), write the log in that task's file under
  `## Work log` instead, same style. Parallel branches appending to the same daily file would conflict.
  The daily log is written on main: merges (one line per task, linking its file), deploys, and work done directly on main.

- One file per day: `docs/implementation-log/YYYY-MM-DD.md`, dated in America/Los_Angeles (the project's time zone).
- Append to today's file as work lands: after each finished task, before a commit, and after a deploy. Don't
  wait for the end of a long session, since context summaries lose detail.
- Never rewrite a previous day's file. If something there turned out wrong, say so in today's file and link back.
- Keep `docs/implementation-log/README.md` as an index: one line per day, newest first, with a short summary.

## What goes in

Use this shape; drop empty sections.

```markdown
# YYYY-MM-DD

## Summary
Two or three sentences: what moved forward today and where it stands.

## Changes
- **Short title** (`abc1234`, or "uncommitted"): what changed and why, with relative links to the files.

## Decisions
- The decision, who made it (the user or you), and the reason. Include rejected options when the reason matters.

## How to
Procedures worth repeating, as exact commands from the repo root. Link to an existing how-to instead of copying it.

## Data and sources
New or changed external sources and what they may be used for (licence or terms), and anything learned about
their accuracy.

## Open items
- What is not done, not verified, or waiting on the user.
```

The public method page `web/how-it-works.html` is kept conceptual and short (CLAUDE.md, "Keep in sync"): edit it only
when the work made a sentence on it wrong or changed the idea of the method or one of its limits, and say so in the
log then. Parameters, numbers and feature details belong here in the log and in README, not on that page.

## Style

- Facts over narrative. Name files, commands, wall ids, route names, numbers (sun hours, positions with error bars).
- Record the reason for each decision; that is the part nobody can recover from the diff.
- Keep it honest: say what was not checked, and what broke and how it was fixed.
- Write commands so they run as-is from the repo root.

## Leave out

- Secrets: tokens, keys, `.env` contents, login codes.
- Personal details: email addresses, account names beyond what the repo already shows, anything about people other
  than public data sources. Don't name individual climbers or topo authors (user's decision, 2026-12-08); say "a climber's
  published photo topo" instead.
- Nothing here about Mountain Project any more: it may be named in this repo's notes and `src` fields, never on the site itself
  (user, 2026-12-16, relaxing the 2026-12-07 rule; CLAUDE.md, "Never on the site").
