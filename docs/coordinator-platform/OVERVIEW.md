# The Coordinator Project

Design brief, 9 December 2026. Status: designed and spiked. Nothing is built yet.
Published as a page: https://claude.ai/artifact/2m73rJN6RsLrfLPY5LotxC

One person can now direct a dozen AI coding sessions at once. Nothing holds the whole picture except
that person. This project builds the second holder: a coordinator with a memory, a point of view, and
one screen where its owner sees everything and answers it.

## The problem

On the project where this started, one person ran eleven agent sessions in five hours. Each session
sees its own task and keeps going. Building a feature took minutes. Deciding what to build, checking
it, and remembering what had been decided took the person's whole day.

The first attempt at a coordinator was a prompt plus a folder of notes, run inside one long chat
session. A day of use showed where that breaks:

- **It has no body.** It exists only while someone is talking to it. One afternoon the main piece of
  work landed and nothing ran for four and a half hours, because the question "what next?" had nobody
  awake to ask it.
- **Its mind is prose that a model rewrites.** After one day its standing view held three stacked
  versions of the central question, and each status rewrite erased the last one's recommendations.
- **There is no ideas layer.** An idea was either a bullet that got overwritten or a task file. Fifty
  task files appeared in a day.
- **The owner's decisions are not a thing.** They sat in six different places. The coordinator's two
  worst mistakes were both failing to find a decision already made.
- **A model is being used as the workflow engine.** The steps for starting, reviewing, landing and
  cleaning up work were instructions it had to remember to follow.
- **The owner has no single surface.** What needed them was split across a notes file, a review page,
  a sidebar and a terminal.
- **It runs out of context.** A long-lived chat fills up, and a restart loses the thread.

## Intent

The coordinator is closer to a chief of staff than to a monitor. It should:

1. Keep the project's mind outside any session: what it is for, the central open question, positions
   held, and every decision the owner has made.
2. Always have a ranked, argued view of what to do next, and say where it disagrees with the owner.
3. Run the machine: start work, follow it through review and landing, close loops, clean up. It does
   this inside limits the owner sets.
4. Bring the owner only decisions, in a form that takes seconds to answer, and never forget the answer.
5. Be visible in one place, on the desk and on the phone.

### The guiding principle: loose mind, firm rails

The owner's instruction: do not over-structure it, because the value is an agent that thinks about the
whole. But how work starts, how it is coordinated, what "done" means and how it is cleaned up must be
defined. So structure goes in exactly two places.

| | What | How |
|---|---|---|
| Stays as prose | The picture of the project, the coordinator's read, the reasoning behind an idea, its side of an argument, its lessons | Written however it thinks best |
| Gets a thin envelope | Ideas, asks, decisions, work items, runs | An id, a state, an owner and dates. The body is still prose. The envelope lets the screen list them and lets the owner answer in place |
| Is a defined flow | Start, coordinate, done, land, clean up, absorb | Written once per project. Code enforces the steps where prose has already failed |

## Architecture

The earlier design fused three things into one chat session: a memory, a set of rails, and a mind.
This design separates them. The coordinator is the only part that is a language model thinking, and it
is the only part that is short-lived.

```
                         HUB · always on · plain code, no model
                       ┌─────────────────────────────────────────┐
 ┌────────────┐  taps  │  ┌────────────┐        ┌─────────────┐  │
 │  Web page  │ ─────▶ │  │ The record │        │ Wake rules  │  │
 │ Mac, phone │ ◀───── │  │ files      │        │ thinking    │  │
 └────────────┘  asks, │  └─────┬──────┘        │ needed?     │  │
                 push  │        │ reads briefing └──────┬──────┘  │
                       │        │ writes back           │ wakes   │
                       │        ▼                       ▼         │
                       │      ┌───────────────────────────┐       │
                       │      │ COORDINATOR               │       │
                       │      │ fresh agent, minutes      │       │
                       │      └───────────────────────────┘       │
                       └───────┬──────────────────────▲───────────┘
                 start, stop,  │                      │ hooks: turn ended,
                 clean up      ▼                      │ waiting on you
 ┌────────────────┐      ┌───────────┐  runs   ┌──────┴──────┐ commits ┌────────────────┐
 │ Claude desktop │      │  Runner   │ ──────▶ │   Workers   │ ──────▶ │ Git repository │
 │ you, hands-on  │      │ beside    │         │ background  │         │ one worktree   │
 └───────┬────────┘      │ the code  │         │ sessions    │         │ each           │
         │               └───────────┘         └──────▲──────┘         └────────────────┘
         └────────────────────────────────────────────┘
           hand-over: a worker is held by the hub or by you, never both
```

The hub and the record are permanent. The coordinator is started by the hub, reads a briefing built
from the record, thinks, writes back and exits. Workers report to the hub by themselves, so nothing
needs to be polled or scraped.

| Part | Lifetime | What it is |
|---|---|---|
| Hub and web page | Always on | Ordinary code with no model in it. Serves the page, keeps the record, receives events, and decides when the coordinator needs to think. Idle, it costs nothing |
| The record | Permanent | Files: the picture, decisions, open asks, ideas, work items, the log, and the last coordinator's note to the next |
| Coordinator | Minutes | A fresh agent each time. Its continuity comes entirely from the record |
| Runner | Always on | Sits on the machine that has the code. Starts and stops workers and does the mechanical clean-up |
| Workers | One task | Agent sessions, each in its own git worktree. They run in the background and can be handed to the desktop app |

The hub and the runner are separate from the first day. Both run on the owner's Mac now, with the
phone reaching the hub over a private link. Later the hub moves to the cloud and runners sit wherever
workers run, with no other change.

## A day

The page is long-running. The thinking is not.

```
                    06:00            12:00            18:00            24:00
Hub and web page    ████████████████████████████████████████████████████████   always on
Coordinator         ▌ ▌    ▌                                            ▌       minutes at a time
Workers                ████  ████  ███                                          as long as a task
You                   ● ●  ●  ●     ●                                           taps and answers
```

Between the coordinator's ticks no model is running, and the page still works because it is drawn from
the record.

| Time | What happens | Who acts |
|---|---|---|
| 06:10 | Morning read. The coordinator wakes, re-ranks what to do next, writes its read and exits | coordinator |
| 07:30 | On the phone, the owner taps through four asks. Two are mechanical and the hub just does them. One changes direction, so the hub wakes the coordinator to finish that item's brief | you, code |
| 08:00 | The owner taps Start. The runner starts a worker in a fresh worktree with the brief | you, code |
| 09:10 | A worker stops with a question. Its hook tells the hub. The question is in the inbox and on the phone in seconds. No model ran | code |
| 10:40 | A worker finishes and its check appears in the inbox. The owner approves. It merges and deploys, and the hub confirms it is live. The coordinator wakes, reads what the work changed, updates the picture, and asks "what next?" with its pick | you, code, coordinator |
| 14:00 | The owner disagrees with the pick and argues it out. Where the argument lands is written onto the idea, with the owner's view recorded as theirs | you, coordinator |
| 23:00 | Nightly pass. The coordinator rewrites the picture from scratch within its size cap | coordinator |

Most events need no thinking at all. The hub wakes the coordinator only when judgement is needed: work
landed, an answer changed direction, nothing is running on the main line, or the two scheduled passes.
That comes to six to ten wakes a day.

## Memory: every wake is a cold start

A coordinator that lives in one conversation will run out of context. This one never has a long
conversation to lose. Each wake is a new agent that reads a briefing of fixed size and picks up where
the last one stopped, like a shift handover: the next shift reads the chart and the note, it does not
replay the last shift.

### What the briefing holds
- The role and the flows.
- The picture, current version only, about two pages.
- The owner's decisions in force, in the owner's own words.
- Everything open, in full: asks, ideas in play, running work.
- What happened since the last wake.
- A note from the previous instance: what it was thinking and about to do.
- Ten lines of lessons about its own mistakes.

### The compaction rules
- Open things are carried whole. Closed things collapse to one line of outcome.
- Beliefs are replaced, not stacked. The old version goes to history.
- The owner's words are never summarised.
- Compaction happens at the end of every wake, not when a window fills. A session can die at any
  moment and lose one wake at most.
- A nightly pass rewrites the picture from scratch within its cap.

The test: a fresh instance holding only the briefing must be able to say what the project is for, the
central question, what is running, what needs the owner, what it would do next, and which decisions
bind it. If it cannot, the record is missing something. "Start it anew" becomes a button.

Conversations are scoped the same way. There is no single endless coordinator chat. A conversation is
attached to one thing (an idea, a work item, a review) and its result is written onto that thing.

## The life of a work item

Features are often noted down long before they are understood well enough to build. The old setup had
one state for all of that, so half-formed items were sharpened inside the session that was about to
build them. One was agreed from a description, built, and sent back the moment the owner saw it. The
new lifecycle gives planning its own stages.

| # | State | Who | What it means |
|---|---|---|---|
| 1 | Banked | anyone | A title and a sentence. Cheap and plentiful. Not scheduled |
| 2 | Shaping | coordinator, you | Open questions, options, a sketch, a brief that grows. No code. Can sit for days |
| 3 | Ready | the start rule | Says what it delivers, what done means, what it will ask of you, and collides with nothing running |
| 4 | Running | worker | Its own session and worktree. Questions go to the inbox. One writer per area |
| 5 | In review | you | A staged check with evidence and one yes-or-no question. Approval is tied to a commit |
| 6 | Landed | code | Merged, deployed, and verified live by comparing versions |
| 7 | Cleaned up | code | Nothing unmerged or unsaved. Session archived, worktree and branch removed |
| 8 | Absorbed | coordinator | What did this change? The picture is updated, ideas re-ranked, "what next?" raised |

The coordinator's judgement sits at the two ends: is this the right thing to start, and what did it
teach us. Code carries the middle, which is where the old setup kept dropping steps.

### Three ways to shape
- **The coordinator alone.** It reads the code, earlier findings and the owner's decisions, drafts the
  brief, and brings back only the questions it could not answer.
- **With the owner.** A few questions at a time on the item, answerable from the phone.
- **A planning session.** For big items: design and sketch only, ending in a check of the plan instead
  of the code.

Shaping can also end in "do not do this", "split it" or "merge it into another". Ready is not a
promise to start. A shaped item can wait on the shelf.

### Definition of done, by kind of work
- **Build:** checks pass, the check is staged with evidence, and a short note says what this changes.
- **Explore:** each question is answered or marked "cannot tell, because", with a recommendation and
  follow-ups filed.
- **Hands-on:** what the owner accepted along the way, in their words.

## Ideas: a standing view of what is next

Between why (the picture) and what (work items) there is a layer the old setup lacked: a ranked set of
directions the coordinator would take, kept alive between wakes.

- An idea is a paragraph: what, why now, what it buys, what it costs the owner in minutes, and what
  would make it wrong.
- There is always a ranked few, including one thing to stop and one contrarian ("if I am wrong about
  the central question, do this instead").
- The owner accepts, defers or declines. The reason is kept. A "no" is not brought back unless what it
  rested on has changed, and then the coordinator says so.
- Arguing is expected. The coordinator holds a position until given a reason, and records what changed
  its mind.

## Autonomy: a dial, per project

The owner's position: prepare only for now, with starting safe work as the clear destination. So
autonomy is a setting that moves, not a rewrite.

| Level | Name | What it may do |
|---|---|---|
| 0 (now) | Prepare only | Observe, absorb, rank, shape items to ready, raise asks, relay the owner's decisions. Starts nothing |
| 1 | Mechanical clean-up | Tidy merged work and keep the board in order without asking, with a note |
| 2 | Start safe work | Start items that run alone, inside a direction the owner already accepted, within a budget. The owner is told and can stop it |
| 3 | Explore its own ideas | Small spikes within a budget, so an idea arrives with evidence |

**Never, at any level:** override a decision of the owner's, open a new direction, publish, or change
its own limits.

## The screen

One page replaces the notes file, the review page, the session sidebar and the terminal board. In the
first version it is for seeing, tapping and short answers. It is not a chat application.

The Today screen, top to bottom (the published page has a mock):
- **Header:** project switcher, the autonomy level ("Prepare only"), time of the last thought.
- **The read:** two or three sentences in the coordinator's voice on where things stand.
- **Four tiles:** on the main line (yes or no, idle time), waiting on you (count and minutes), running
  (lines of work in use), backlog.
- **Needs you:** each ask with its answer buttons in place ("What is next?", a yes / partly / no
  observation, "Clean up").
- **Direction:** the ranked ideas with Accept, Not now and Argue, and what is parked and why.
- **Work:** each item, where it is in its life, and a link to open its worker.

Other screens: Inbox, Direction, Picture and decisions, Work, Log, and Coordinator (its lessons, its
settings, and "start fresh").

## What we tested

The design depends on a process outside the Claude desktop app being able to start, watch and hand
over agent sessions. We tested that on the owner's Mac with throwaway workers before committing to it.

| Question | Result | What it means |
|---|---|---|
| Start a worker from outside | yes | One command (`claude --bg`) starts a background session in a worktree and returns its id at once. "Start" on the web page can be a real button, from the phone too |
| See every session's state | yes | One command lists all live sessions on the machine, desktop ones included, with working, blocked or done. No transcript scraping |
| Hear from workers | yes | Hooks post to a local address when a turn ends (with the worker's closing reply) and when it stops at a permission prompt. The session-start hook never arrived, so the design does not rely on it |
| Stop mid-task and resume | yes | A worker stopped after two of five steps resumed under the same id and finished without redoing anything |
| Answer a blocked worker | yes | Stop it, then resume the same id with the answer as the message. A permission prompt cannot be approved in place from outside |
| Open a worker in desktop | yes | After stopping it in the background, one command opens it in the desktop app with the same id and history |
| Send it back afterwards | yes | Once desktop lets go, the same id returns to the background and carries on |

```
 ┌───────────────────┐   stop, then open in desktop    ┌───────────────────┐
 │ In the background │ ──────────────────────────────▶ │ In Claude desktop │
 │ the hub holds it  │ ◀────────────────────────────── │ you hold it       │
 └───────────────────┘  release in desktop, then resume └───────────────────┘
                one id · one history · one holder at a time
```

If the hub resumes a session someone else is holding, the tool quietly starts a copy under a new id,
so the hub must check who holds a worker first.

### Constraints the tests exposed
- **Permissions are the practical limit on background work.** What a worker may do is fixed when it
  starts. Anything outside that stops it, and its options cannot be changed later without forking it.
  Our test worker stopped because it ran `ls`, which had not been allowed. The allowed set per kind of
  work needs designing.
- **If the hub is down, workers carry on** and their events are missed. The hub catches up from the
  session list when it starts.
- **The command-line tool needs its own sign-in.** Sessions inside the desktop app borrow the app's
  sign-in; sessions started from outside do not.

## The first build

The design is large on purpose and the first build is small on purpose. It is capped at a week and
used on one real project straight away.

1. **The record and the briefing.** The existing coordinator notes move in, and every wake starts fresh.
2. **The inbox.** Reviews, questions, "what next?" and blocked workers in one list, answered in place.
3. **The direction board.** Ranked ideas with the owner's reactions.
4. **Banked, shaping, ready** as states of a work item, with a brief that grows.
5. **The six flows in one file,** with code only where prose has already failed: clean-up, the live
   check, and decisions nobody acted on.

**Not in it:** the coordinator starting work by itself, the cloud, a second project.

**How we will judge it:** when the next piece of work lands, "what next?" reaches the owner's phone
within a minute, and restarting the coordinator loses nothing.

### Still open
- What a background worker is allowed to do, per kind of work.
- How the phone reaches the hub, and what carries the push.
- Where the record lives so it has history and a backup. The leading option is its own private git
  repository per project.
- How a second project with a different task tracker plugs in.
- What the hub sees when a worker asks a real question, as opposed to hitting a permission prompt.

---
Written from the design sessions of 9 December 2026. Everything described as tested was run on one Mac
with the Claude Code command-line tool, version 2.1.340. Details: [DESIGN.md](DESIGN.md),
[spikes/01-starting-workers.md](spikes/01-starting-workers.md),
[spikes/02-hooks-resume-handback.md](spikes/02-hooks-resume-handback.md).
