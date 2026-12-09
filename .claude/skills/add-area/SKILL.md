---
name: add-area
description: Add a climbing wall or area to this repo (Red Rock wall sun), or put routes on one, or upgrade a rough draft. Use whenever the user asks to add, build, place, register, trace or redo a wall, crag, area or its routes, mentions a photo topo to extract routes from, asks which wall to do next, or says a route line looks off, even if they never say "area". Covers both ways: the detailed way (photo registered to the lidar, traced lines with pitch marks) and the quick way (rough draft).
---

# Adding an area

The procedure is [docs/adding-an-area.md](../../../docs/adding-an-area.md): read it first, all of it. It is rewritten
after every wall; this file only says how to use it and how to leave it better. Work is tracked as a task
(worklist skill), on its own branch.

## Before anything else
1. Which way: detailed for big, popular multi-pitch trad walls, quick for sport crags. Unsure: ask the owner.
2. Detailed way: **check the view** (two minutes). Draw the lidar from where the photo was taken and put it beside
   the photo. From across a valley it works; from the foot of a steep wall looking up it does not, however good the
   topo is. Stop there and say so (Dark Shadows Wall, 2026-12-09).

## The detailed way, as it stands after three walls
1. Trace the lines (`autotrace.py`, then by hand what it misses; belays by hand).
2. The owner clicks two or three sure pairs on `pick.py --colour`. No more: pairs on steep rock are good to 5 m at best.
3. `posgrid.py --cliffs` for the standpoint; `edgefit.py` for the camera (edges, far skyline, bushes; no pairs);
   `spread.py` for how far the lines move between equally good cameras.
4. A closer photo from the same standpoint: `photo2photo.py`, no registration of its own.
5. `cast.py`; compare pitch lengths and the total with the published ones.
6. `control.py` on every route that follows a corner, chimney or arete; `--turn` what it finds; cast again.
7. Canyon file, build, map; look at the page: every line on coloured rock, every line ending in a dot.
8. The owner's check, with the topo beside the page. They know the wall: what looks "a hair off" to them has been
   right every time so far.

## Accuracy
The owner's standard is accuracy before coverage: show only lines you would stand behind, leave out what cannot be
placed, and say in the route's `src` and in "Not checked" what the evidence is and is not. Never name a source on
the site.

## Leave it better
Each wall must make the next one faster or more accurate. Before finishing:
- Time the steps by the machine's clock and add a row or a column to the tables in the procedure.
- Whatever you did by hand twice becomes a tool in `tools/route_match/` with a docstring that says how to run it.
- Whatever surprised you or the owner becomes a step, a check or a line under "What goes wrong" in the procedure,
  with the wall's name and the number that shows it.
- What you tried that failed goes in too: it saves the next session the same half hour.
