---
title: Ice Box Canyon on its own terrain: Frigid Air Buttress and La Cierta Edad from the photo topos, the detailed way
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-16
done: 2026-12-16
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-16 # date the user approved the finished work
---
# Ice Box Canyon on its own terrain: Frigid Air Buttress and La Cierta Edad from the photo topos, the detailed way

## Why
Icebox Canyon is the shady canyon next to Pine Creek, and none of it was on the site. The owner asked for it on 2026-12-16, to work from a climber's
published photo topos. There are two: Frigid Air Buttress and La Cierta Edad. The owner chose both.

## Done when
- [x] Icebox Canyon has its own terrain square (`icebox`) in `pipeline/region.json`; Pine Creek's numbers do not change.
- [x] Frigid Air Buttress has a page, its line cast from the registered topo, with proof pictures.
- [x] La Cierta Edad is registered from the owner's pairs and has a page, or the reason it cannot be is written down.
- [x] Checks from CLAUDE.md "Validating changes" pass for what is built; no calculation changed.
- [x] The owner has checked the pages.
- [x] A wall with a carefully mapped topo line is marked "Detailed", with or without pitch marks.

## Notes
- Terrain: `fetch_dem.py 36.1437 -115.4950 2300 data/ib_local.tif data/ib_far.tif` (19 s). Both walls were 86 to 119 m inside the north edge of
  Pine Creek's square. The square also holds Buffalo Wall and Bridge Mountain.
- Photos: `icebox/red-rocks-2016/005` (Frigid Air Buttress, `ib-fab-005`), `pine-creek/red-rocks-2015-2/007` (La Cierta Edad, `ib-lce-007`). No
  lens data in either. Same-trip photos are from a camera whose widest view is about 63 degrees upright.
- My choices, the owner's to change: the canyon's id `icebox` and name "Icebox Canyon" (the route database and the topos; the owner writes "ice box").
- Not placed, no topo from the same source: Linda's Route, Middle Earth, Swing Shift, Cold Standard, Unfinished Symphony, Breakaway.

## How to check
Frigid Air Buttress (approved, see below). About 2 minutes.
1. [The page, flat, Jun 21 09:30](http://localhost:8007/icebox/frigid-air-buttress?date=2026-06-21&time=09:30&3d=0): the line up the buttress to its summit, 99 % in sun.
2. [The same in 3D](http://localhost:8007/icebox/frigid-air-buttress?date=2026-06-21&time=09:30): turn it and compare with the topo.
3. [The canyon's map](http://localhost:8007/icebox?date=2026-06-21&time=09:30): two walls.
- Proof pictures (they show the photo, so not in git): `data/quick/ib-fab-005-proof-route.jpg` and `-whole.jpg`.
- Numbers: 975 cells, facing 61 degrees; 8.4 h of sun on Jun 21, 0.0 h on Dec 21. Line 269 m; published 244 m, 940 ft (287 m) on the topo.
- Approved by the owner, 2026-12-16 06:44: "frigid arie looks great and is done IMO".
- Not checked: belays (the topo marks none, so the page gives none).

La Cierta Edad. About 2 minutes.
1. [The page, flat, Jun 21 08:30](http://localhost:8007/icebox/la-cierta-edad?date=2026-06-21&time=08:30&3d=0): the line up the corner with five dots, 72 % in sun.
2. [The same in 3D](http://localhost:8007/icebox/la-cierta-edad?date=2026-06-21&time=08:30): compare the corner and the ledge of belay 1 with the topo.
- Proof pictures: `data/quick/ib-lce-007-proof-whole.jpg` and `-route.jpg`.
- Numbers: 391 cells, facing 12 degrees; 6.4 h of sun on Jun 21, 0.0 h on Dec 21.
- Approved by the owner, 2026-12-16: "Yes, deploy both".
- Not checked: each belay; why the cast line is shorter than printed (148 m against 162 m, pitches 2 to 5 by 8 to 22 %); the route database's
  "in the shade all day" against our summer mornings in sun.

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
- 06:49 the owner clicked three more pairs on the steeper view ("2 im pretty sure of, 3 and 4, less so but might help").
- **La Cierta Edad registered.** All four pairs first agreed on a standpoint 35 m out with the corner and the ledge in place, but the far towers at the photo's
  left edge were 80 to 150 px off, hidden by a cap of 60 px in the skyline score. Counted up to 200 px: 635313, 4000974, looking up 45 degrees, field of
  view 40, roll 1 degree; skyline 4 px median on 37 columns, pairs 2, 3, 4 at 8, 0, 4 px. Pair 1 (the base) is held out. With no pairs the
  skyline alone lands within 4 m. The earlier note that 15 to 26 px "is not good enough" was right for the wrong reason: a pixel is 5 cm here.
- Line: the trace redone by hand from a 2.5x crop. Six best cameras: 0.6 to 1.2 m mean, 3.6 m at most. 148 m; pitches 43, 28, 20, 38, 19 raw,
  33, 27, 20, 38, 17 smoothed (used for the dots); printed 34, 30, 24, 49, 24. `control.py`: a corner 1.4 m right of the line on pitches 2 to 4 (median;
  quartiles 0.7 to 2.6), not used in the fit and not applied: about what 1 m lidar can tell.
- Page named for the route, as Refried Brains. Rock more than 5 m below the foot left out (`below`: 435 cells to 391, 6.8 h to 6.4 h on Jun 21).
- The owner approved both ("Yes, deploy both"), then: "we should mark fridig air as detailed. anything with a carefully mapped topo line is! taht's the
  rule to encode it". `model.detailed()` asked for pitch marks as well as a traced line; it now asks for the line only. Two walls gain the
  mark: Frigid Air Buttress and Resolution Arete (Mt. Wilson), whose topo line was traced without pitch marks. Rule in CLAUDE.md and README.
  The owner, to be exact about it: "a line is only detailed with a carefully traced topo line. a rough draft page like funk rock probably doesnt meet
  that bar". It does not: its lines are fall lines (`fit` "approx") and it is a rough draft; nor do the other quick-way crags.
- Full rebuild of every canyon: see the review notes.

**Review notes**
- Changed: the `icebox` terrain square and canyon with two pages; the rule for "Detailed"; lessons in `docs/adding-an-area.md`; scratch tools.
- Checked: `check_sun.py`, `check_skyline_table.py`; full rebuild, every other wall's `.json`, `.plan.json` and `.3d.json` byte-identical, only Resolution
  Arete's `detailed` mark new in `index.json` and Mt. Wilson's `overview.json`; pages flat, in 3D and at 375 px, no console errors.
- Left: the two casts that run short (La Cierta Edad's pitches 2 to 5); Linda's Route, Middle Earth, Swing Shift, Cold Standard, Unfinished Symphony
  and Breakaway have no topo we hold.
- **What this changes.** Answered: a topo looking up 45 degrees from 45 m can be registered, with three pairs on the skyline (4 px, line good to about
  1 m, 3.6 m at most). Unnecessary: nothing. Worth doing next: try Sour Mash and the route Cloud Tower's upper pitches again with the skyline error
  counted in full and a picking view tilted up like the photo, if their photos show sky.
