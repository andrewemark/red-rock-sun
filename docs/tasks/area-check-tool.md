---
title: One command that draws an area's maps and measures its sources
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: tools
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# One command that draws an area's maps and measures its sources

## Why
Putting an area on solid footing means looking at the same few views again and again: where each candidate start
falls on the rock, which way the rock faces there, what the aerial image shows, and how far apart the sources are.
The Juniper trial ([findings](../ideas/juniper-trial.md)) did this with nine throwaway scripts; the map with points
on it was needed four or five times per area, and a render from in front of the wall reversed one wrong answer. With one kept tool, the next canyon costs minutes per area and
the evidence for each start is a picture the user can check.

## Done when
- [ ] `tools/area_check.py` (usage line at the top; run from the repo root) takes a box or a centre and half-width
      in UTM, any number of labelled points (lat/lon or UTM) and optionally a wall id, and writes one sheet with:
      the aerial image from a chosen flight, the facing-direction map of rock steeper than 50°, and a contour plan,
      all on the same grid with the points and the wall's selected cells drawn on them.
- [ ] It prints a table for the points: elevation, slope, distance to the nearest steep rock, facing of that rock,
      and the distance between every pair of points.
- [ ] Feature finders that worked in the trial are options, each printing a position that can be passed back in as
      a point: the lowest point of the edge where two facing directions meet (a toe or the foot of a corner), the
      highest ground along a wall's foot (a col), and bumps standing clear of the ground (boulders).
- [ ] A second view renders the lidar from any camera position toward any target, plain and draped with the aerial
      flight, with the points and a face's foot marked, and prints the ground position under any pixel asked for.
      This is what a photo topo is set beside. On Rainbow Wall from the cirque floor it shows the central corner's
      foot at 635374, 3997183 and the ledge in front of it.
- [ ] It warns when the chosen flight is dark over the box (mean brightness of the steep cells) and names the
      flights on disk that are brighter.
- [ ] Run on Ginger Buttress it reproduces the trial's numbers: toe at 636109, 3997360, 5 m from the hand-set Ginger
      Cracks point. Run on a Pine Creek wall it works without change.
- [ ] Mentioned in README "Layout" and in the "Place a route start" procedure.

## Notes
- Scratch scripts it replaces (not kept; described in [juniper-trial](juniper-trial.md)'s work log): a map with
  points and cells over aerial or facing direction, a contour plan, the edge between two faces, flat patches, the
  selection's facts. `tools/route_match/fetch_naip_flights.py` already fetches every flight.
- Read positions at the foot of the rock only: tall faces lean in the aerial images.
- What did not work and should not be promised: finding features on rock steeper than about 80° from plan views
  (Rainbow Wall's corner was put 20 m wrong that way; the render from in front got it), and telling a pillar 15 m
  wide from its neighbours (the Hourglass).
- No site changes: nothing in `web/` or `pipeline/`.

## Work log
