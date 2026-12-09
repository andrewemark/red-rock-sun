---
title: Brownstone Wall, the detailed way
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on        # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Brownstone Wall, the detailed way

## Why
Brownstone Wall (Juniper Canyon) is not on the site. It holds some of the canyon's best-known long routes (Armatron,
The Nightcrawler, Time's Up, Sweet Thin, Black Dagger) and faces south-east, so when it is in sun matters. The owner
picked it on 2026-12-09 after Dark Shadows Wall's topos turned out not to be usable
([dark-shadows-routes](dark-shadows-routes.md)): here the topos look across the canyon at the wall, square on.

## Done when
- [ ] Brownstone Wall has a page (`/juniper/brownstone-wall`), made the detailed way: its face from its routes, a
      front view, `"made": "detailed"`.
- [ ] Armatron, The Nightcrawler and Time's Up are traced lines with pitch marks from a registration with about 3 m
      leave-one-out error and no pair worse than about 5 m. Sweet Thin too if its photo registers as well; left out
      with the reason if not.
- [ ] Routes with no line on any photo are listed as unplaced, not guessed.
- [ ] Juniper's map shows the wall; CLAUDE.md "Validating changes" passes with every other wall's files unchanged.
- [ ] Timings and lessons added to `docs/adding-an-area.md` (the third wall done the detailed way).

## Notes
- Photos (under `data/photos/trip-reports/juniper/`, not in git, never on the site):
  `armatron-nightcrawler/003` the whole wall from high on Cloud Tower, Armatron with six belays, start in frame;
  `armatron-nightcrawler/004` a telephoto strip of the Hourglass from the same standpoint, Time's Up and The
  Nightcrawler with belays, both starts in frame; `pine-creek/red-rocks-2019/003` the right side from the slabs
  below, Sweet Thin with seven belays (and the tops of Requiem for a Tadpole and Mayday Malefactor named).
- The route database gives hand-set starts for The Nightcrawler and Time's Up (independent checks for the cast
  lines) and one approximate pin for the other 29 routes.
- `src` in the canyon file is our record; the site names no source.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
### 2026-12-09
- 13:52 start (branch and worktree made, data linked). Plan: view check; traces; the owner's pairs on photo 003;
  solve and hold-out; photo 004 placed from the same standpoint; Sweet Thin's photo if it passes the view check;
  cast; face from routes; numbers; staged check.
- View check (the new step from Dark Shadows): the lidar drawn from high on Cloud Tower (635975, 3997480, 220 m
  above the ground there, looking 299 degrees, 34 degrees high) beside photo 003 shows the same two dark slots, the
  buttress between them, the skyline and Juniper Peak. Passes. 3 minutes, including finding the wall: it is the
  south-east-facing band from about (635300, 3997600) to (635600, 3998000).
- Armatron's trace: `autotrace.py` with `--box` got the middle 600 px (the yellow belay dots break the red line);
  the two ends and the six belays were added by hand from the picture.
- Picking page started on port 8014 from that first view (`pick.py ... brownstone-003 8014 --cam
  635975,3997480,299,-3,0,34,0,0,220`). Waiting for the owner's pairs.
