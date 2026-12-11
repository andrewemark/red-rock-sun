# Coordinator platform: design

Status: a sketch agreed in direction with the owner on 2026-12-09. Not built.

## What it is for
One person directs many agent sessions, is the only holder of the whole, and is the bottleneck. The
coordinator is a second holder of the whole that:
1. keeps the project's mind (purpose, crux, positions, the owner's decisions) outside any session;
2. always has a ranked, argued view of what to do next;
3. runs the machine (starting, lifecycle, closing loops) inside limits the owner sets;
4. brings the owner only decisions, in a form that takes seconds, and never forgets the answer;
5. is visible in one place.

## Why the 2026-12-08 setup is weak
- **No body.** It is a prompt that whichever session loads becomes. With no session open, nothing can
  wake it: "what next?" sat for 4.5 hours on 12-08.
- **Its mind is prose a model rewrites.** After one day PICTURE.md held three stacked versions of the
  crux; STATUS.md is rewritten each check-in, so yesterday's view is gone.
- **No ideas layer.** An idea is a bullet that is overwritten, or a task file (fifty in a day).
- **Autonomy is case law,** granted one exception at a time with the owner present.
- **The owner's decisions live in six places.** Its two worst mistakes were failing to find one.
- **A model is the workflow engine.** The lifecycle, ledger, tidy-up and limits are prose it must remember.
- **No surface.** Needs-you is a list in a markdown file; reviews, waiting sessions and the board are elsewhere.
- **Fragile plumbing.** Transcript scraping, wake-ups only for sessions its own session started, memory outside git.

Kept: the role (the eight questions, the crux, no "rabbit hole" without an alternative, the owner's
positions beside its own), "what would change my mind", the check flow, the proposal ledger, "What this
changes", the lessons.

## Principle: loose mind, firm rails
- **Prose, written however it thinks best:** the picture, the read, the reasoning behind an idea, its
  side of an argument, lessons.
- **A thin envelope only** (id, state, owner, dates; the body stays prose): ideas, asks, decisions, work
  items, runs. This is what lets the page list them and lets the owner answer in place.
- **Defined flows,** written once per project and enforced by code where prose has failed.

## The parts
| Part | Lifetime | What it is |
|---|---|---|
| Hub and web page | Always on | Plain code, no model. Serves the page, keeps the record, receives events, decides when thinking is needed |
| The record | Permanent | Files: the picture, decisions, asks, ideas, work items, the log, the last note |
| Coordinator thinking | Minutes | A fresh agent the hub starts. Reads the briefing, thinks, writes back, exits |
| Runner | Always on, beside the code | Reports events (hooks, git), does the mechanical steps |
| Workers | As long as a task | Agent sessions |

Hub and runner are separate from the start so the hub can move to the cloud later.

## Context: every wake is a cold start
The briefing has a fixed size and holds:
- the role and the flows;
- the picture, current version only, about two pages;
- the owner's decisions in force, in their words;
- everything open, in full: asks, ideas in play, running work;
- what happened since last time;
- a note from the previous instance: what it was thinking and about to do;
- ten lines of lessons.

Compaction rules:
- Open things are carried whole; closed things collapse to one line of outcome.
- Beliefs are replaced, not stacked; the old version goes to history.
- The owner's words are never summarised.
- It happens at the end of every wake, not when the window fills.
- A nightly pass rewrites the picture from scratch within its cap.
- Test: a fresh instance with only the briefing can say what this is for, the crux, what is running,
  what needs the owner, what it would do next, and which decisions bind it.

What wakes it: work landed; an answer changed direction; nothing on the main line; the morning read; the
nightly pass. Everything else (a turn ending, a question, a commit, a mechanical tap) the hub handles
without a model. Long conversations happen in an ordinary agent session that loads the same briefing;
where the talk lands is written back onto the thing it was about.

## The six flows
1. **Start:** tied to an accepted direction, states what it delivers and its done-when, hands-on or
   runs-alone, what it will ask of the owner, no collision with running work, within the limit.
2. **Coordinate:** one writer per area; sessions report at turn end; a session's question lands in the
   inbox; the owner's answer is routed back; the coordinator does not steer on its own view.
3. **Done,** per kind. Build: checks pass, the check is staged with evidence, "what this changes" is
   written. Explore: each question answered or "can't tell, because", a recommendation, follow-ups.
   Hands-on: what the owner accepted along the way, in their words.
4. **Land:** approval is tied to a commit; merge; deploy from the linked main checkout; verify live.
5. **Clean up:** nothing unmerged or unsaved; archive the session; remove worktree and branch; stop servers.
6. **Absorb:** read what it changed, update the picture, re-rank ideas, raise "what next?" with a pick.

The model judges 1 and does 6. Code carries 2 to 5.

## Before work runs: banked, shaping, ready
- **Banked:** a title and a sentence. Not scheduled.
- **Shaping:** open questions, options, a sketch, a brief that grows. No code. May sit for days.
- **Ready:** passes the start rule. Not a promise to start.

Shaping is done by the coordinator alone (desk work, brings only the questions), with the owner (a few
questions at a time), or in a planning session that ends in a check of the plan. It may end in "don't do
this", "split it" or "merge it".

## Ideas
A paragraph each: what, why now, what it buys, what it costs the owner, what would make it wrong. Always a
ranked few, including one thing to stop and one contrarian. The owner accepts, defers or declines; the
reason is kept and a "no" is not brought back unless what it rested on has changed.

## Autonomy: a dial per project
0. Prepare only (now): observe, absorb, rank, shape to ready, raise asks, relay the owner's decisions.
1. Mechanical clean-up without asking.
2. Start safe work: runs-alone items inside an accepted direction, within a budget.
3. Small explorations on its own ideas, within a budget.

Never: override the owner's decision, open a new direction, publish, or change its own limits.

## The web page
Today (across projects), Inbox, Direction, Picture and decisions, Work (banked, shaping, ready, running,
review, landed), Log, Coordinator (lessons, settings, start fresh). First version: see, tap, short
answers. Not a chat app.

## Facts checked (2026-12-09)
- Hooks fire in desktop sessions and can post to a local address. Turn end carries the last message; a
  notification carries its type (permission prompt, idle prompt).
- The transcript file format is internal and may change.
- No documented way for an outside process to start a desktop session with a prompt or to message one.
- See [spikes/01-starting-workers.md](spikes/01-starting-workers.md) for what was tried.
