---
title: Ice Box Canyon on its own terrain: Frigid Air Buttress and La Cierta Edad from the photo topos, the detailed way
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-16
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Ice Box Canyon on its own terrain: Frigid Air Buttress and La Cierta Edad from the photo topos, the detailed way

## Why
Icebox Canyon is the shady canyon next to Pine Creek, and none of it was on the site. The owner, 2026-12-16: "let's do ice box canyon next; steph
should have a few great topos to work from!" She has two: Frigid Air Buttress and La Cierta Edad. The owner chose both.

## Done when
- [x] Icebox Canyon has its own terrain square (`icebox`) in `pipeline/region.json`; Pine Creek's numbers do not change.
- [x] Frigid Air Buttress has a page, its line cast from the registered topo, with proof pictures.
- [ ] La Cierta Edad is registered from the owner's pairs and has a page (Refrigerator Wall), or the reason it cannot be is written down.
- [x] Checks from CLAUDE.md "Validating changes" pass for what is built; no calculation changed.
- [ ] The owner has checked the pages.

## Notes
- Terrain: `fetch_dem.py 36.1437 -115.4950 2300 data/ib_local.tif data/ib_far.tif` (19 s). Both walls were 86 to 119 m inside the north edge of
  Pine Creek's square. The square also holds Buffalo Wall and Bridge Mountain.
- Photos: `icebox/red-rocks-2016/005` (Frigid Air Buttress, `ib-fab-005`), `pine-creek/red-rocks-2015-2/007` (La Cierta Edad, `ib-lce-007`). No
  lens data in either. Same-trip photos are from a camera whose widest view is about 63 degrees upright.
- My choices, the owner's to change: the canyon's id `icebox` and name "Icebox Canyon" (the route database and the topos; the owner writes "ice box").
- Not placed, no topo from the same source: Linda's Route, Middle Earth, Swing Shift, Cold Standard, Unfinished Symphony, Breakaway.

## How to check
Frigid Air Buttress only (La Cierta Edad is not built). About 2 minutes.
1. [The page, flat, Jun 21 09:30](http://localhost:8007/icebox/frigid-air-buttress?date=2026-06-21&time=09:30&3d=0): the line up the buttress to its summit, 99 % in sun.
2. [The same in 3D](http://localhost:8007/icebox/frigid-air-buttress?date=2026-06-21&time=09:30): turn it and compare with the topo.
3. [The canyon's map](http://localhost:8007/icebox?date=2026-06-21&time=09:30): one wall.
- Proof pictures (they show the photo, so not in git): `data/quick/ib-fab-005-proof-route.jpg` and `-whole.jpg`.
- Numbers: 975 cells, facing 61 degrees; 8.4 h of sun on Jun 21, 0.0 h on Dec 21. Line 269 m; published 244 m, 940 ft (287 m) on the topo.
- Approved by the owner, 2026-12-16 06:44: "frigid arie looks great and is done IMO".
- Not checked: belays (the topo marks none, so the page gives none).

## Work log

### 2026-12-16
- 06:02 worktree, terrain, the 2016 page fetched with `tools/fetch_topo_photos.py icebox`.
- **Frigid Air Buttress.** The tools read no sky (too pale): repainted on a copy. `standpoint.py` 50 m then 20 m grid: one cluster, skyline 3 to 4 px.
  `farfit.py --each --jump 8` on 5 m: camera 635790, 4001210, skyline 3.0 px, edges 4.1 px; `--crop` leaves the centre at zero. `cast.py` pulled the line
  onto the pillar in front; `pathcast.py --width 4` follows the drawing. Other five best cameras: 0.8 to 3.9 m mean, 6.1 m at most. `localshift.py` is not
  usable here (parallel pillars: best shifts of 50 to 100 px with flat scores). `control.py` found no corner near the line (the step it reports is
  30 m away) and wants +24 px, which is the pillar in front; not applied: in the proof picture the line lies beside the same pillars in both.
  Face from its one route. Page looked at flat, 3D, at 375 px wide; no console errors.
- **La Cierta Edad, not registered.** Skyline fits put the line on rock where every pitch is about twice its printed length. Searches on skyline plus
  printed lengths, then plus the corner (the owner, mid-work: "a lot of this route is a crack in a corner"), favour the corner near 635295, 4000905,
  at the right end of the wall, where the route database also has it (just left of Unfinished Symphony). Best cameras 635286 to 635316, 4000950 to 4001025,
  skyline 15 to 26 px off: not good enough for a line. Trace and belays by hand are in `ib-lce-007.json`; the trace sits up to 6 px right of the
  drawn line's centre and needs redoing before a cast. Next: the owner's two or three pairs on the picking page (launch entry `pick-lce`, port 8019), spread in height.
- Checks: `check_sun.py`, `check_skyline_table.py` (all five squares) pass; Dark Shadows rebuilds unchanged; only `icebox` files, `index.json` and
  `build_stats.json` changed. The other walls were not rebuilt (no code changed).
- 06:44 the owner approved Frigid Air Buttress ("looks great and is done IMO") and clicked one pair for La Cierta Edad, the route's base: 635298, 4000931,
  1426 m, 10 to 15 m higher than the foot the searches had used. With that pair fixing the aim, only roll and zoom are searched (`scratch/lce_pair.py`):
  still no camera (best skyline 11 px median on a position at the box's north edge, with no corner on the line; closer in, 20 px and up).
- The owner: "the angle is steep and looks up the wall, so maybe a bit of camera adjustment would allow me to do better picking points on the skyline".
  The page's lidar view moved from 635306, 4001012 looking up 28 degrees to 635311, 4000985 looking up 36, the searched standpoint whose skyline
  steps most like the photo's. It is a view to click on, not a registration.
