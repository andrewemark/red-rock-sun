---
title: Add walls for shortlist routes outside our 8 walls
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: [confirm-trad-shortlist]   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Add walls for shortlist routes outside our 8 walls

## Why
Some routes on the proposed big-trad shortlist are on rock we don't model: Cat in the Hat (Mescalito's Southeast
Buttress), and, if the user wants them, Jet Stream Wall's 4-star routes. A route can only get sun numbers on a wall.

## Done when
- [ ] Each confirmed shortlist route that isn't on one of our walls has a wall in `walls.json` (anchor from a precise
      start or photo, extent checked on `data/overview.png`), built and shown on the canyon map.
- [ ] "Validating changes" passes; overview rebuilt.

## Notes
- Depends on [confirm-trad-shortlist](confirm-trad-shortlist.md).
- Jet Stream Wall has the best whole-wall photos in Red Rock Beta's set (`data/photos/rrb/jet-stream-wall/05.jpg`,
  `06.jpg`, lines drawn), a good first test of [photo-registration](photo-registration.md) on a new wall.
- Cat in the Hat's start (36.121952, −115.493321, OpenBeta-seeded) is 38 m from our Mescalito East cells, at the top of
  its gully; check it on a render before using it as an anchor.

- 2026-12-08 (user): these are big trad walls, so each is added the detailed way (registered photos, traced lines,
  front view), not the quick way used for Funk Rock. Steps: [area-procedure](area-procedure.md).

## Work log
