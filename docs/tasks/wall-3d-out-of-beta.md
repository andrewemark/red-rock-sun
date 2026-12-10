---
title: Take the 3D view out of beta
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: [wall-3d-view]   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Take the 3D view out of beta

## Why
The 3D view went on the wall page as a switch marked "beta" (task `wall-3d-view`). It is useful as it is, but a
few things keep the label on: the rock round the wall is shaded by a rougher method than the wall, routes without
a line on the ground show only as a 30 m stub, and it has had one owner's phone and no slow phone.

## Done when
- [ ] Tried on at least one older or slower phone: it turns smoothly, or the view lowers its own detail until it does.
- [ ] Decided with the owner whether one finger should turn the model (now) or scroll the page, from use on a phone.
- [ ] Routes that have only a place along the wall are drawn from a position on the ground (after `world-anchored-routes`),
      or the 3D view says plainly that it shows their start only.
- [ ] Decided whether the rock round the wall should use the wall's far skyline so the two never disagree, or stay
      "context only" with the page saying so.
- [ ] The seam where the 1 m patch meets the 4 m square is gone or no longer visible.
- [ ] The "beta" label and the "still being tried out" sentence are removed; `web/how-it-works.html` and README updated.
- [ ] Checks from CLAUDE.md "Validating changes" pass.

## Notes
- Everything about how the view works and what was seen is in [wall-3d-view](wall-3d-view.md).
- The outline in the 3D view shows holes and ragged edges in several walls' extents (Dark Shadows most). That is
  for `face-outline-control` and `wall-outline-from-photos`, not this task.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
