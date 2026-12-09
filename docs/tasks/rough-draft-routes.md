---
title: Rough-draft areas: what to show for routes, so the page earns trust
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on        # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Rough-draft areas: what to show for routes, so the page earns trust

## Why
Three areas are live as rough drafts: Funk Rock, Running Man Wall and the Great Red Book area. The owner's
judgement after seeing all three (2026-12-09):
- The area outlines are "fantastically useful".
- Funk Rock's route lines were "pretty good" because its routes run straight up a slab.
- On the two bigger areas the route lines "are probably pretty wrong": the areas are larger, good photos were
  used less, and a fall line is a poor guess for a route that wanders.
- So: rough-draft route lines, as opposed to lines put through the photo registration pipeline for trad routes,
  are "pretty bad". They are worth having as drafts, and when we come back to rough-draft areas "we should
  consider what makes for most user trust and best ux".

Today a rough-draft page draws those lines much as a detailed page draws traced ones, and gives each route its
own sun numbers from a band round its line. A climber cannot tell which part of the page to believe. The wall's
outline and its sun are sound; the individual lines and the per-route numbers built on them are not.

The standard, in the owner's words the same morning: "i want this site to have fantastic accuracy, and not just
spray bad info. i love what we've done with the big routes, and we just need to find the right disclaimers or
improvements for the sport crags to get them out of draft, and even the draft areas we should think."

## Done when
- [ ] Written down what takes a sport crag out of draft: what has to be true of its outline, its routes and its
      numbers, how that is checked, and how long it takes. A sport crag should not need the full detailed way.
- [ ] Decided with the owner what a rough-draft area shows for its routes, from options tried on the three live
      drafts and looked at on a phone. At least: no lines (a list of routes on a wall whose outline is right);
      starts only, as numbered marks with no line; a wide soft zone per route or per group of routes; lines as
      now but visibly provisional. For each: what the page claims, and whether the claim is true.
- [ ] Decided what numbers a rough-draft route gets: its own (from a poor line), the wall's, a range across the
      wall, or none, and how the route table says so.
- [ ] The rough-draft banner says in plain words what can be trusted on the page (the outline and its sun) and
      what cannot (where each route goes), without saying how anything was sourced or checked.
- [ ] Built in the viewer and the build, applied to Funk Rock, Running Man Wall and the Great Red Book area, and
      `docs/adding-an-area.md` (the quick way) changed to match: if lines are not shown, the quick way no longer
      spends time placing them beyond what the outline needs.
- [ ] `web/how-it-works.html` and README data format updated; checks from CLAUDE.md "Validating changes" pass.

## Notes
- The face is made from its routes, so the outline depends on roughly where the routes are, not on each line being
  right. Find out how little route placement the outline needs: the two ends of the crag and its height may do.
- A rough draft becomes a detailed area by registering a photo (about half an hour, `docs/adding-an-area.md`).
  The page could say nothing about that, or the route list could simply get lines when they exist.
- Related: the band used for rough lines' numbers stays at 12 m (owner, 2026-12-08); neighbouring routes on a
  crowded crag then share most of their points, which is another reason per-route numbers there mean little.
- Not now: the owner banked this for when we come back to the rough-draft areas. It should be settled before
  many more are added, since each new draft gets lines that this task may remove.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
