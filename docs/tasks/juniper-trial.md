---
title: Trial Juniper Canyon: one verified route start and a checked wall per area
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: explore         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Trial Juniper Canyon: one verified route start and a checked wall per area

## Why
Before the site is rebuilt around several canyons ([red-rock-wide](initiatives/red-rock-wide.md)), find out what it
really takes to put one area on solid footing: one route start that is verified, and shading of the rock climbers
actually mean by the area's name. Juniper Canyon is the place to try: it lies inside the lidar already downloaded,
and it has more checkable route starts than any other canyon. The answer decides how many areas are worth
attempting, which tools are missing, and whether the evidence standard is achievable.

This is exploratory (`kind: explore`): answer the questions, write findings, recommend. No site changes.

## Done when
- [ ] **Areas:** six areas tried, unless the user names others
      ([juniper-local-knowledge](juniper-local-knowledge.md)): Ginger Buttress, Cloud Tower, Rainbow Wall,
      Brownstone Wall, Jackrabbit Buttress, Rose Tower. For each, the routes Red Rock Beta lists, and the anchor
      route chosen (well known, starts from the ground, distinctive start).
- [ ] **Route start, per area:** the anchor route's start as a point on the lidar, with every source found for it
      and how far apart they are. Verified (two independent sources within 20 m, at the foot of steep rock) or
      "couldn't verify", with what is missing. Sources and their ranking:
      [verification-standard](verification-standard.md), Notes.
- [ ] **Wall, per area:** how many faces the area has and which way each faces; a proposed extent for the face that
      holds the anchor route, drawn over the aerial image and compared by eye with a photo; its height against the
      longest route's length. Say plainly where the automatic selection (`select()` in `build_walls.py`) takes in
      rock that isn't the wall or misses rock that is.
- [ ] **Sun numbers, per area:** built in scratch space with the existing pipeline (a scratch copy of the
      configuration; nothing in `pipeline/` or `web/` changes): hours of sun on Dec 21, Mar 20 and Jun 21, for the
      face and for the anchor route. Compared with any independent statement found (a guidebook line, a trip report
      that mentions sun or shade with a date and time, Red Rock Beta's note for Rainbow Wall, which is the only one
      in Juniper marked verified).
- [ ] **Edge of the terrain:** Rainbow Wall is about 740 m from the south edge of the 1 m lidar. Its skyline to the
      south compared with one built from more 1 m terrain, or shown not to matter (the far 30 m terrain takes over
      there).
- [ ] **Cost:** time per area, and what was slow or impossible by hand.
- [ ] **Findings** in `docs/ideas/juniper-trial.md`: a table (area, anchor route, start status, wall status, sun
      numbers, evidence), images for each area, and a recommendation: which areas to publish
      ([juniper-publish](juniper-publish.md)), what to change in the standard, which tool to build first.
- [ ] **Follow-ups** as task files.

## Notes
- First look (2026-12-08, from Red Rock Beta's cached bundle and `data/pc_local.tif`): all 12 Juniper areas are
  inside the lidar square. 15 routes have coordinates not marked `approx`; 8 were set by hand (an edit to
  `coordinates` by a person): six on Ginger Buttress, The Original Route on Rainbow Wall, Smooth Operator on
  Jackrabbit Buttress. All 15 land on or within 10 m of rock steeper than 50°, with 50–245 m of rock above.
- Ginger Buttress agrees with itself: the text puts Power Failure uphill of Ginger Cracks and The Life Aquatic
  uphill of Power Failure, and the points' elevations are 1531, 1607 and 1616 m. Along the base, their order
  (4, 5, 9, 14, 15) runs left to right. But Ginger Cracks' start is on rock facing about 19° and the others on rock
  facing about 75°: the buttress wraps a corner, so it is two faces. Like Tears in Rain and Blade Runner start
  140–190 m above the base (from a notch).
- Weak spots already known: Cloud Tower's only precise start (Crimson Chrysalis) and Brownstone Wall's three are
  seed data never edited by hand, 26 m from the area pin in Crimson Chrysalis's case: treat as a weak source. Rose
  Tower has no precise route start at all. These need a photo
  ([topo-photos-from-trip-reports](topo-photos-from-trip-reports.md) has a linked page for every one of the six
  areas).
- Red Rock Beta's sun notes for Juniper are marked modelled and unverified except Rainbow Wall's, so they are not
  the independent check they were in Pine Creek.
- Tools: `tools/route_match/facade.py` (a point's position along a wall), `persp.py` and `drape.py` (renders to
  compare with photos), `pipeline/overview_map.py`. Procedure used for Birdland: 2026-12-07 log, "Place a route
  start from a photo topo".
- Starts on climbers' route databases are sometimes precise but can't be depended on (user, 2026-12-08): record
  them when found, as a weak source.
- Raptor closures: Red Rock Beta lists seasonal closures per area (`effectiveClosures`); note any on these six, as
  the site will want to show them.

## Work log
