---
title: Cactus Massacre (Calico Hills, First Pullout), the quick way
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-13
done: 2026-12-13
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-13 # date the user approved the finished work
---
# Cactus Massacre (Calico Hills, First Pullout), the quick way

## Why
The owner, 2026-12-13: "let's do a rough addition of cactus massacre (calico 1st pullout). pull photos and info from
mountain project as needed". A popular winter sport wall at the First Pullout, and the first First Pullout area on the site.

## Done when
- [x] The wall lies inside terrain on disk, with the distance to the edge stated (Calico Basin's square, 155 m from its edge).
- [x] Cactus Massacre has a page in the Calico Hills group and is on its map, with the routes left out named (first labelled a rough draft; the owner took the label off).
- [x] One picture shows the selected rock and the route starts for the owner to judge.
- [x] Checks from CLAUDE.md "Validating changes" pass; every other wall's files are byte-identical after a full rebuild; the
      page and the map show no console errors, and the page fits a phone. No calculation changed, so `web/how-it-works.html` is untouched.
- [x] What the written steps missed is added to `docs/adding-an-area.md`.

## Notes
- Address: `/calico-hills/cactus-massacre`. It went into the existing Calico Hills group (which already shares Calico Basin's
  square), so no new group was needed. The owner may prefer a "First Pullout" group later; the address would change.
- Routes are starts only, 19 of 22. Not labelled a rough draft (owner, 2026-12-13).

## How to check
About 2 minutes. The viewer is running from this branch on port 8006 (launch entry `viewer-cm`).

1. Look at the picture. Left: from above, north up. Right: from in front. Is the orange rock Cactus Massacre, with Cholla (1)
   at the left end by the corridor and End of the Cactus (19) at the right end?
   ![Selected rock in plan and from in front, routes numbered left to right](checks/cactus-massacre/selected-rock.png)
2. Open [Cactus Massacre today at 10 am](http://localhost:8006/calico-hills/cactus-massacre?date=2026-12-13&time=10:00):
   no rough-draft box, sun on at least a quarter of the wall from 8:45 am to 3:45 pm (6.4 h today). Does
   "sun from mid-morning on" match what you know of it?
3. Open [the same wall on Jun 21 at 1 pm](http://localhost:8006/calico-hills/cactus-massacre?date=2027-06-21&time=13:00):
   8.4 h of direct sun.
4. Open [the Calico Hills map](http://localhost:8006/calico-hills?date=2026-12-13&time=13:00): three walls, Cactus
   Massacre the south-eastern one, with no draft label.

Evidence:
- Build: 160 points, 71 x 30 m, faces 237 degrees, 8.4 h on Jun 21 and 6.5 h on Dec 21 (first selection: 441 points, 231 degrees, 8.3 and 6.2).
- Full rebuild of every wall and every map: `git status` shows only this wall's three files, `index.json`, Calico Hills'
  `overview.json`, `data/build_stats.json` and the canyon file. `tests/check_sun.py` passes (1.53 W/m2).
- Page flat and in 3D, the map, and the page at 375 px wide: no console errors, no sideways scroll.

Not checked:
- Nobody has stood at the wall with this. The band was chosen because End of the Cactus carries its own point, which
  sits on the foot of the band's right end (1.3 m from where the foot-finder put it), the band faces south-west, its foot
  is at 1183 to 1193 m (the area is given as 1195 m) and it is as long as 19 sport routes need (64 m).
- Every start but End of the Cactus is evenly spaced in the published left-to-right order: a guess, perhaps 10 m off
  along the wall. Two labelled photos of the wall show wider gaps (Peyote to Agave, Cactus Hugger to Cactus Pete) that
  were not measured.
- The left end is "a cleft taken to be Cactus Corridor".
- The outline is not perfect (the owner: "good enough, but still not perfect"): a short arm at the upper left, above routes 1 to 5, still has a stepped edge.
- The wall is said to overhang in its middle. Lidar cannot show an overhang; the model treats it as vertical.

## Work log
### 2026-12-13
Plan: the quick way as written, with `tools/quick_area.py`; Mountain Project looked at in the browser for the order and the facing.

- 14:40 `quick_area.py routes cactus-massacre`: 20 routes, one area point (36.146808, -115.427557, approximate), and
  End of the Cactus with a point of its own (36.146658, -115.427426). Calico Basin's square, 155 m from its edge.
- Mountain Project's area page (looked at, nothing saved): 21 routes, two more than the bundle at the left end (Ocotillo,
  Prick A Raw Paw); two labelled photos "looking NE at the wall", left half Cholla to Straight to the Point, right half
  Cactus Massacre to End of the Cactus, the same order as the bundle; "sun from mid morning on".
- `look` gave bearing 31 (the rock within 80 m faces 211). Starts along that bearing fell off the band on the left: the
  band itself runs north-north-west, so the viewer's bearing is 62. With origin at End of the Cactus's point, bearing 62
  and `--steep 45` (the left half reads under 55 degrees) all 19 starts landed on one foot at 1183 to 1193 m.
- First build stopped with an IndexError in `front_view`: the camera 300 m in front of the wall was 12 m outside the
  square. Tried 50, 70, 90, 120, 200 and 270 m: nearer cameras stand among the ribs in front and see 146 to 296 of the
  441 points; 270 m sees 323 and the whole wall. `"view": {"dist": 270}`.
- 14:45 page built. 14:46 to 14:48 full rebuild, clean. Generated data is committed (this wall's three files,
  `index.json`, `calico-hills/overview.json`, `build_stats.json`): rebuild on merge instead of hand-merging.
- `.claude/launch.json` in the main checkout got a `viewer-cm` entry (port 8006); not committed, as the other entries there.

- The owner, on the staged check, in four rounds: "there is a cliff above that we've included thats not really part of the
  crag, so we should refine the area"; "no need to mark as rough draft for this one"; "we have some far left and far right
  stuff on walls that have no routes so we can prob remove"; "there are still some patches off the main wall lit above...
  remove those"; "still some jagged edges on the teir above that show as a thin ismus in your top down image".
  - A smaller margin did nothing (margin 5: 1339 of 1412 plan cells left): in the lidar the wall leans back, so the cliff
    above is in the same plan strip. New `"above"` in `from_routes` (`select_routes`): no rock higher than the top of the
    nearest route's line plus this; each top is the median of its own and its two nearest neighbours' (Cactus Juice's fall line
    strayed onto the tier behind and ended 10 m too high), and the limit is smoothed over 8 m. `"above": 2`.
  - `select_routes` now honours `outline`, as `select` does. After either cut it drops necks narrower than 3 m and keeps only
    the pieces a route runs through. The outline here: 3 m beyond Cholla and End of the Cactus; its back edge along the wall's
    crest from lidar cross-sections (2 m behind End of the Cactus's start along most of the wall, 4 to 6 m at the left end).
    A first box 25 m deep, then 10 m, still held the flat top, the back of the formation and the corridor's wall.
  - Each change of outline moved the face's centre; the 270 m camera then stood 7 m outside the square. Now 250 m.
  - `"starts_only": true` on the area in place of `"rough": true` (`start_only`, `model.py`): no label on the page, the map
    or the wall list; routes stay starts.
  - Result: 160 points (was 441), faces 237, 8.4 h Jun 21, 6.5 h Dec 21. Full rebuild: every other wall byte-identical.
  - The owner, 15:0x: "i think this is good enough, but still not perfect. good neough to merge i suppose"; before that,
    "after you own review of the pages, ship it. deploy".

**Review notes.** One new area in `pipeline/canyons/calico-hills.json` and its built files; in `build_walls.py`, `above` and `outline` for faces made from routes and `starts_only` for an area (none used by any other wall: all byte-identical); lines added to
"What goes wrong" in `docs/adding-an-area.md`. Look at the picture above first. Left as it is: `front_view` still stops
with an IndexError when a camera falls outside the square (worked round with the distance).

**What this changes**
- Answered: a First Pullout wall fits on Calico Basin's square (155 m from the edge) and builds in about 5 minutes (6.5 h on Dec 21); getting the selection down to the crag itself took four more rounds with the owner.
- Makes unnecessary: nothing.
- Worth doing next: a way to draw a face's outline by hand on the plan picture (the outline here was typed from cross-sections); the other First Pullout walls near it are closer still to the square's edge; a batch there wants the square widened first.
