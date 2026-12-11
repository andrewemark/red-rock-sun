# Notes from the owner's session with a colleague, and a response

2026-12-10. Exploratory: the aim is to firm up the design, then do a proof of concept. Part 1 is the
notes as given. Part 2 is Claude's response. Nothing in part 2 is decided until the owner says so;
[DESIGN.md](../DESIGN.md) is unchanged.

## Part 1: the notes, as given

**Coordinator for a project**
- Goal: manage project end to end - chief of staff
- coordinator is concerned with high level goals, and process
- Allows us to scale parallel work - provides steering
- We keep the project's mind outside any session. Only pertinent context is shared with underlings
- Coordinator always can propose what to do next and can state when it disagrees with the owners constraints.
- Bring the owner decisions from below in a form that have enough context to answer easily, or to dive in
- We always start by requiring the project intent. We understand the intent can evolve, but not too loosely.

**Work items**
- Work items can be initiative with nested work items
- Does the coordinator nudge you to do planning and make the work items?
- Must kick off some kind of planning process, alignment work item?
- States: banked, shaping, ready, running, in review, landed, cleaned up, absorbed (as in the overview)
- are they mutable? what if things change when running - this happens a lot! maybe allow it to be
  mutable so the structure is not too rigid; changes just need to be reflected back
- deviations should just be logged
- Shaping can also end in "do not do this", "split it" or "merge it into another".
- Coordinator must know the definition of done.
- Is there another level down? Do we need an agent to manage the agents working on a work item? Maybe
  just start with the top level one.

**Ideas: a standing view of what is next** (as in the overview)

**What is the runner model:**
- task oriented - many agents under the task as needed?
- less prescriptive about steps that need doing?
- Maybe the workers aren't all super automated; the key thing is the high level work status and
  questions are relayed back.

**Known cruxes:**
- how will coordinator context be managed?
- rules around context for the subagents? hopefully workers are getting tightly scoped work from
  parent workers (not the coordinator)

We definitely want to be able to monitor usage across all this.

**Coordinator responds to events**
- User asks q to coordinator
- Worker surfaces to inbox
- But when does it reason about the state of the world?
  - Work is done. - this could request more planning from owner, fork off new work items, etc

Simple tasks: just tell the coordinator its simple and surely it will deal with the process to quickly
get it done.

## Part 2: response

### What the notes add to the design
1. **Intent comes first and is governed.** New. A project cannot start without a stated intent.
2. **Work items change while running.** New, and it loosens the lifecycle in the overview.
3. **The worker is a black box with a small contract.** New framing of the runner.
4. **Usage monitoring.** New requirement.
5. **A fast lane for simple tasks.** New.
6. **Initiatives.** Already in the first project's task system; missing from the overview.

### Positions on each open question

**Intent: how it evolves "but not too loosely".**
- Intent is the top of the picture and the one part of it the coordinator may not rewrite by itself.
- The coordinator may propose an amendment as an ask, with what prompted it. The owner accepts or not.
  Each accepted change is dated and the old wording kept.
- Everything below intent (the central question, positions, ranking) the coordinator rewrites freely.
- A new project's first item is an alignment item: an interview with the owner that produces the
  intent, a first ranked set of ideas, and two or three shaped items. Nothing else starts before it.

**Does the coordinator nudge planning?** Yes, by three rules, so it is not left to mood:
- Planning is a work item of its own kind. It has a brief and a done ("a plan the owner approved").
- When the shelf of ready items runs thin (say fewer than two), it raises "this needs shaping" with
  its pick of what to shape.
- When an accepted idea has no items under it after a day, it says so.

**Initiatives and nesting.** One level only: an initiative holds items. An initiative is never run;
it has outcomes for "done" and its progress is read from its items. No deeper nesting until one level
has been shown to be too few.

**Are items mutable while running?** Yes. The rule is change it and log it.
- The brief and the definition of done may be edited while the item runs, by the worker or the owner.
- Every edit leaves a deviation line: what changed, why, who agreed.
- Two classes. A change inside the item's scope is only logged, and the coordinator reads it when it
  absorbs the item. A change to what is delivered, or one that reaches into another item's area, also
  raises an ask.
- States are not one-way. Running may go back to shaping, and an item may be split mid-run.
- Not mutable by any agent: the intent, and the owner's recorded decisions.

**Definition of done.** Every item carries one from the moment it is ready. It is what the review
checks. It may change under the rule above, and the review shows the original and the changes.

**Another level down, an agent managing agents?** Do not build one.
- The worker on an item is that item's lead. It may use as many helpers as it likes; the tools already
  do this. The coordinator never talks to the helpers and does not know they exist.
- So context flows down in two hops, each one narrowing: the coordinator gives the lead a brief; the
  lead gives its helpers tightly scoped pieces. This is the notes' "from parent workers, not the
  coordinator".

**The runner model: a contract, not a procedure.** Agree with all three bullets. What passes between
the coordinator and an item is small and the same for every item:

| Direction | What |
|---|---|
| Down | The brief: what to deliver, the definition of done, the decisions that bind it, what it may touch |
| Up | State: running, blocked, done |
| Up | Questions, with enough context to answer cold |
| Up | Deviations |
| Up | Done: the evidence, and what this changed |

How the work happens inside is the lead's business: one agent, many, or a person at the keyboard. A
hands-on item and a fully automatic one look the same from above. The steps in the overview's
lifecycle (review, land, clean up) stay as rails around the item, not instructions inside it.

**Context for the coordinator.** The design's answer is the fixed-size briefing with a fresh start on
every wake (DESIGN.md, "Context"). It is unproven: nobody has yet seen whether a cold-started
coordinator reads a real project well. This should be the first thing the proof of concept tests.

**Context for workers.** Push little, allow pull. The brief carries only what binds this item. A lead
that needs more asks for it (a question up), or reads the record itself if allowed. It never receives
the whole picture by default.

**When does it reason about the state of the world?** Two kinds of wake, kept apart:
- **React:** narrow, about one thing. A question arrived, an ask was answered, a deviation was logged.
  Often no model is needed at all.
- **Reflect:** the whole world. On work landing (the main one, as the notes say: it may ask for more
  planning or fork new items); once a day; when the owner asks; when nothing has moved for some hours;
  when a deviation changes what is being delivered; when an intent amendment is accepted.

**Simple tasks.** A fast lane. Telling the coordinator "this is simple" takes an item from banked to
ready in one step with a one-line brief and a default done ("it works and the owner looked"). The
rails scale with the size of the item. Even on the fast lane: it is logged, it has one writer per
area, and it reports the same four things up.

**Usage.** Wanted per item, per coordinator wake and per day, and it is what budgets on the autonomy
dial would be measured in. Not yet known: where the numbers come from for a background worker. The
turn-end hook tested on 12-09 did not carry them. To check in the proof of concept.

### Where I would push back
- **"Concerned with high level goals, and process."** Keep process out of the coordinator's head
  wherever code can carry it. On the first project, process took about half its attention and crowded
  out the thinking about goals.
- **"Deviations should just be logged."** True for most. A deviation that changes what is delivered
  should also reach the owner, or the review becomes the first time they hear of it.
- **Many agents under a task.** Fine, but it makes usage monitoring more urgent, since the coordinator
  cannot see them.

### What a proof of concept should answer, in order
1. Does a cold-started coordinator, given only a briefing built from a real project, produce a read
   the owner agrees with?
2. Does the contract work end to end with one background worker: brief down; state, a question, a
   deviation and done coming back?
3. Can the owner answer that question from a phone and have the worker continue?
4. Can usage be captured per item?

### Questions for the owner
1. The notes say "owners". Is this now for a team (two or more people answering one inbox), or still
   one owner per project?
2. Who writes the intent: the owner alone, or the alignment interview with the coordinator?
3. Is the proof of concept run on Red Rock, or on a fresh small project where the intent step can be
   tried from the start?
