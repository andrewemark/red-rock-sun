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
   the photo. From across a valley it works; from the approach, 200 m out and looking up 30 degrees, it works too
   (Brass Wall, 2026-12-10); from 2 km out with a telephoto it works best of all (Mt. Wilson, 2026-12-10); from the foot of a steep wall looking up it does not, however good the topo is. Stop
   there and say so (Dark Shadows Wall, 2026-12-09).

## The detailed way, as it stands after five walls
1. Trace the lines (`autotrace.py`, then by hand what it misses; belays by hand; or `pathcast.py --retrace`, the centre of
   the drawn line pixel by pixel, which is what the owner compares the result with). Trace from the topo's foot to its top.
2. Try it with no pairs first. `standpoint.py` (skyline from every ground position, the route's foot held near the
   wall's map point) for a rough camera; then `gullyfit.py` if chimneys, corners or gullies run down the wall, or
   `edgefit.py` if the wall is seen from rock across a valley and shows rims against what is behind, or `farfit.py --each`
   for a telephoto from a kilometre or more. Then `localshift.py` low, middle and high on the wall: a camera can fit
   the skyline and be 30 m off at the foot (Mt. Wilson's second photo). Off Pine Creek's square every tool needs `--terrain <square>`.
3. Only if that leaves look-alikes: the owner clicks two or three sure pairs on `pick.py --colour`, then
   `posgrid.py --cliffs`. No more than three: pairs on steep rock are good to 5 m at best.
4. `spread.py` for how far the lines move between equally good cameras. Look at the fit's proof picture yourself,
   and show it to the owner: they will ask for it.
5. A closer photo from the same standpoint: `photo2photo.py`, no registration of its own.
6. `cast.py` (`--steps 8` for an arete or a ridge of towers, where the route keeps stepping onto rock behind); compare pitch lengths and the total with the published ones. A line much shorter than published is a
   question, not a licence to extend it: never add to a line what no photo shows (Inti Watana, 32 m added and taken
   out again). If the topo marks no belays on the line, say so: pitch numbers written beside it are not positions.
6a. A line beside a pillar's edge or along a crest: `pathcast.py` (one continuous path), and if it still breaks at an
   edge, cast it from each of the fit's best six cameras before moving the line (Bird Hunter Buttress). A topo taken from
   below a big wall: check the cast foot against the wall's base in the lidar and in a second registered photo (The
   Original Route: every check on the line passed with the foot 45 m too high).
6b. If a second photo from another place draws the same route, fit it too and project each cast line into the other
   photo, and compare along the whole line. A gap that grows down the wall is a camera, not a drawing (Mt. Wilson:
   first read as two drawings 15 to 37 m apart; it was the second camera, and refitted the lines agree to 1.5 m).
7. `control.py` on every route that follows a corner, chimney or arete; `--turn` what it finds; cast again.
8. Canyon file, build, map; look at the page: every line on coloured rock, every line ending in a dot.
9. **Proof pictures, always, before the check is staged:** `proof.py` for each registered photo (the photo, the lidar
   laid on it with the cast lines drawn back, the lidar alone with the lines; `--lines` a second photo's). Look at
   them yourself first, then show them with the check: only the lines that are on the page (a second photo's line
   beside it reads as a second route; show that comparison separately and say what each line is). The owner will not approve a placement on numbers alone.
10. The owner's check, with the topo beside the page. They know the wall: what looks "a hair off" to them has been
   right every time so far.

If a wall has only one or two routes placed, a face made from them is a strip of the wall. Put that to the owner with
the numbers (points, width, hours against the old selection) before building it (Brass Wall: 46 m of 240 m).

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
