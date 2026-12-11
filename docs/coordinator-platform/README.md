# Coordinator platform: planning

Planning for the thing that replaces the coordinator in `docs/coordinator/` and
`.claude/skills/coordinator/`: a coordinator with a memory that outlives any session, defined flows, and
one web page where the owner sees it and answers it. Started 2026-12-09.

**Moved (2026-12-10): the full design, prompts, templates and build plan now live in their own repo at
`/Users/andrewmark/local-projects/coordinator`. That repo is the current version; this folder is the
earlier working copy.**

This folder lives in red_rock_sun for now because the planning happened here. The platform is for every
project the owner runs agents on, so it moves to its own repo when the first slice is built. Nothing here
is built yet.

| File | What it holds |
|---|---|
| [DESIGN.md](DESIGN.md) | Why the current setup is weak, what is being built, how a day works |
| [spikes/01-starting-workers.md](spikes/01-starting-workers.md) | Test: can work be started outside the desktop app and opened in it (yes) |
| [spikes/02-hooks-resume-handback.md](spikes/02-hooks-resume-handback.md) | Test: hooks from a background worker (yes), stop and resume mid-task (yes), back to the background after desktop (yes, once desktop lets go) |

## Decisions (the owner's, 2026-12-09)
- **Scope:** all the owner's projects, one coordinator per project, one inbox across them. Red Rock first.
- **Away mode:** "prepare only for now, but the 'start safe work' is where we are headed for sure."
- **Where it runs:** "mac plus phone; but running the agents and the webapp in the cloud would clearly
  be superior long term."
- **Build size:** a thin slice in days, then use it on Red Rock.
- **Context:** the coordinator "will run out of context, so we want to be able to start it anew, or have
  a very specific compaction scheme that makes sense for this application."
- **Structure:** "the goal is to not have the setup be *overly structured* it's good to encourage the
  agent to *think* holistically; but there need to be defined flows for rules to start work items, how to
  coordinate, how to clean up, definitions of done, etc."
- **Workers stay in Claude desktop** where the owner can help them along and see rendered output; the
  coordinator need not be in the app.
- **Planning without executing** is a real need: features are banked thin and fleshed out with the owner
  before anything runs.
- **The pinned launcher session is not acceptable** as the way to start work ("this sounds pretty bad").
  See the spike.

- **Owners (2026-12-10):** "we can start with one owner to simplify but hopefully eventually a team."
  So: one owner per project now. Keep "who decided" on every decision and "who is asked" on every ask
  from the start, so a team can be added without reshaping the record.

- **Attaching to a project (2026-12-10):** "ideally we could spin this up on a new one or existing in
  new or existing codebase", and not be "burdened by a lot of existing scaffolding". So: the platform
  is its own repo; a project is attached, not converted; the record lives outside the project's
  codebase; nothing in the platform depends on Red Rock's task files, skills or review page.

## Open questions
1. What does the `site` project track its work in?
2. Phone: is a private link (Tailscale or similar) acceptable, and what should pushes come through?
3. May the coordinator's memory live in its own private git repo per project?
4. How work is started from the web page: see the spike's result.

## The thin slice (not started)
1. The record and the briefing, with Red Rock's coordinator folder moved in; every wake starts fresh.
2. The inbox: reviews, questions, "what next?" and sessions waiting on the owner, answered in place.
3. The direction board: ranked ideas with the owner's reactions.
4. Banked, shaping, ready as states of a work item, with a brief that grows.
5. The six flows in one file, with code only where prose has already failed.

Not in it: the coordinator starting work by itself, the cloud, a second project.

Judged by: when Red Rock's next piece lands, "what next?" reaches the phone within a minute; and a
restart of the coordinator loses nothing. Capped at a week.
