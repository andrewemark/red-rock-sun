---
title: Landing page for all of Red Rock, with a page per canyon
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [red-rock-index]   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Landing page for all of Red Rock, with a page per canyon

## Why
The site opens on Pine Creek's map. With more canyons, a visitor needs to start from all of Red Rock: see the
canyons, and get to the list of walls and routes that can be sorted and filtered across them
([red-rock-wide](initiatives/red-rock-wide.md), [wall-sort-filter](wall-sort-filter.md)).

## Done when
- [ ] `/` shows Red Rock: a map with each canyon that has walls, and the list of all walls from the index
      ([red-rock-index](red-rock-index.md)), grouped or filterable by canyon. A canyon with nothing verified yet isn't
      shown.
- [ ] `/<canyon>` shows that canyon's map and walls as the landing page does today for Pine Creek. Links to walls
      and the back link work; the date and time stay in the address when moving between levels.
- [ ] Old links to `/` still make sense (it used to be Pine Creek's map), and titles and the "All Pine Creek walls"
      link say the right canyon.
- [ ] Readable on a phone. No console errors. `web/how-it-works.html` updated where it describes the map.

## Notes
- Edits the wall list in `web/index.html`, like wall-sun-pattern-icons and wall-sort-filter: one at a time.
- With two canyons that share one trailhead and one lidar square, the Red Rock map can start simple (two outlines
  on a hillshade); it earns its keep at four or five canyons.

## Work log
