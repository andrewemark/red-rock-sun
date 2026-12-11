---
title: The Rainbow Wall (Original Route and Bird Hunter Buttress), the detailed way
status: done        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# The Rainbow Wall (Original Route and Bird Hunter Buttress), the detailed way

## Why
Owner, 2026-12-11: "try rainbow wall, ideally more than one route". The Rainbow Wall is the biggest wall in Juniper
Canyon and was the best unused material among the photo topos on disk: The Original Route on a close topo from the
slabs below, Bird Hunter Buttress on a whole-wall topo and on a closer one with its twelve belays.

## Done when
- [x] Bird Hunter Buttress placed from a registered photo, foot to summit as the topo draws it, with pitch marks, proof pictures and independent checks.
- [x] The Original Route placed to the same standard, or left out with the reason on record. (Left out: its photo is
      not registered; the reason is in the log and in `rw-004.json`; follow-up task `rainbow-wall-original-route`.)
- [x] The owner has decided what the page covers while only one route is placed: publish the buttress with Bird Hunter
      Buttress now ("bird hunter looks great. we can depoy and revisit rainbow original route").
- [x] The page looked at: the line on coloured rock from its numbered foot to the summit with thirteen dots; flat and 3D; phone width; map updated.
- [x] Checks from CLAUDE.md "Validating changes" pass; the procedure in docs/adding-an-area.md updated with what this wall taught.

## Notes
- Photos (private, not in git): whole wall from below Brownstone Wall (`rw-010`), the closer topo from about the same
  place (`rw-009`), The Original Route from the slabs below (`rw-004`).
- Wall point in the route database: 635386, 3997189 (UTM 11N), 740 m inside the south edge of Pine Creek's terrain square.

## How to check
About 2 minutes. The owner looked at the branch's page and approved it for deploying on 2026-12-11.
1. [The Rainbow Wall, Jun 21 at 9:00, flat](http://localhost:8003/juniper/rainbow-wall?date=2026-06-21&time=09:00&3d=0)
   (branch server `viewer-rainbow-wall`): one line from the numbered foot to the summit, on coloured rock, thirteen dots.
2. The proof picture `data/quick/rainbow-wall-rw-010-proof-route.jpg` (not in git; shown to the owner three times):
   the cast line lies on the topo's line from foot to summit.
- The owner on the line, 2026-12-11: first "not super happy with the birdhunter line not going to the top and not
  matching stephs photo that well"; then "looks great except for the first pitch or two"; then "Yes, it passes".
- Pitches 1 to 9: 39, 14, 35, 21, 19, 20, 11, 28, 30 m against 40, 15, 34, 24, 27, 21, 9, 37, 37 published.
- Not checked: a real phone; `control.py` on this route.

## Work log

### 2026-12-11
- Started 12:11. Chose `rw-010` (whole wall, sky across the frame) to register first, `rw-009` for the belays, `rw-004`
  for The Original Route.
- **`rw-010` registered with no pairs, 12:13 to 12:17.** `standpoint.py` (25 m, 441 positions, with the faster tools):
  one position, 635550, 3997750, skyline 2 px on 71 columns. `farfit.py --each --cliffs --jump 8`, 5 m: 635545, 3997750,
  looking 199, up 20.6, field of view 45.7; skyline 2.5 px, rock edges 4.5 px median (a camera 1 degree off: 8.0); the
  ten best cameras within 15 m; 87 s. The edges picture shows the lidar's edges on the buttress, the foreground slabs
  and Brownstone Wall's edge. `localshift.py` gave shifts of tens of pixels in different directions on boxes of 120 to
  680 edge pixels: the photo's strong shadow edge crosses the wall and its boxes hold few lidar edges; not used.
- **`rw-009` could not be registered.** Its sky is a pale haze the tools do not read (no skyline columns), and
  `farfit.py` then scored nan. `farfit.py` now fits the rock edges alone in that case and says so; that fit did not fix
  the camera (edges 2.8 px at positions across the whole box). Matching the photo to `rw-010` patch by patch failed
  too (other light: 6 patches within 6 px). What worked: new `line2line.py`, which lays the closer topo's drawn line
  on the registered photo's drawn line (a turn, a zoom, a shift; the size held near each of several guesses, or a line
  shrunk onto a straight piece fits anything: first try gave 0.27) and carries the belays over: 0.836 x, 2.8 px median,
  4.8 at 90 %, 15 px at belay 12. Belays 1, 6, 9b and 11 were set by hand from enlargements; `autotrace.py --bridge 25`
  found the other nine.
- **Cast (`cast.py --steps 8 --slip 5`).** 265 m from 1784 to 2004 m. Pitches 2 to 9: 16, 37, 22, 20, 18, 11, 25, 33 m
  against the published 15, 34, 24, 27, 21, 9, 37, 37. The lowest 78 px of the drawn line (pitch 1) land first on rock
  40 m behind, then cross the ledges on the approach pillar's top: left off. With the default `--slip 10` pitch 3 came
  out at 71 m: the line flips 7 m in and out of a chimney's edge.
- `spread.py`: the line moves 2 to 5 m between the six best cameras.
- **`rw-004` (The Original Route) is NOT registered, 12:25 to 12:47.** Traced with thirteen belays by hand (the autotrace
  cut the loop out to belay 8). First fit (`farfit.py --each`, field of view free): 240 m out, 26 degrees; `control.py`
  found the corner of pitches 2 to 6 a steady 0.5 m from the line and those pitches matched the published lengths, and
  the proof picture looked right. Drawing that line into `rw-010` showed it starting about 50 m above the wall's base,
  and the lidar agrees: under the cast foot (1843 m) the wall is vertical down to a bench at about 1797 m, and the rim is
  at about 2095 m (300 m, the published 1000 ft; the cast spanned 243 m). The photo is an uncropped frame whose lens
  data says 33.4 degrees. With that held, and the traced foot held on the bench (`standpoint.py --near`, which now takes
  a narrow `--fov`), the cameras stand 170 to 200 m out; one gives 89 m for the top four pitches against 90 published,
  but none finds the corner, and the cast changes wildly between positions 3 m apart (the upper wall lies back out of
  the lidar's sight from that close). Neither family is right everywhere. Left unregistered, with the reason in
  `pipeline/photos/rw-004.json` (`error`). Next: two or three pairs clicked by the owner, then `posgrid.py --cliffs`.
- **Trial build with Bird Hunter Buttress alone** (not for publishing before the owner decides): 972 points, 73 x 278 m,
  facing 70 degrees, 8.8 h of sun on Jun 21 and 0.3 h on Dec 21. Generated files committed with it
  (`web/walls/juniper/rainbow-wall*.json`, `index.json`, Juniper's `overview.json`, `data/build_stats.json`): rebuild
  them at the merge.
- Proof pictures (not in git): `data/quick/rainbow-wall-rw-010-proof-route.jpg` and `-whole.jpg`.
- Tools changed: `farfit.py` (a photo with no readable sky), `standpoint.py` (narrow `--fov`), new `line2line.py`.
- Not verified: the page itself (not looked at in a browser), phone width, `control.py` on Bird Hunter Buttress (it
  follows cracks and a chimney the lidar shows only in places), `tests/check_skyline_table.py` after the two tool edits.
- **Owner, on the first proof picture (13:00):** "not super happy with the birdhunter line not going to the top and not
  matching stephs photo that well"; "we seem to be off her line quite a lot in many spots? we did better other places".
  Both were mine, not the registration: the trace had a click every 25 px joined by straight pieces (it cut the bends,
  worst at the 9a to 9b step) and ran along the left edge of the red band, and I had cut the line at belay 12 and 6 m
  below belay 1.
- **New `pathcast.py`.** `--retrace red <box>` takes the centre of the drawn line pixel by pixel. The line is then put
  on the rock as one continuous path: at each 2 px step every pixel across the line within `--width` is a candidate,
  and one is chosen per step so the whole path is shortest on the rock, with the sideways offset changing slowly.
  Enlargements of the lidar's depth under the line showed why single sight lines failed at the foot: the line runs
  along the left edge of a pillar leaning on the wall, 55 m of depth apart at the bottom. Shifting the whole lower line
  sideways: 0 px gives pieces (35 m jump); 16 to 20 px left gives one pitch on the wall, 40 m (published 40). With
  `--width 20` (5 m here, the registration's spread) the path does that by itself: 331 m, 1781 to 2034 m, no jump but
  11 m under the summit; pitches 26, 10, 43, 24, 19, 20, 11, 27, 30, (36), 18, 26, 3 and 38 m to the summit against
  40, 15, 34, 24, 27, 21, 9, 37, 37, 27, 27, 27. `--width 5` to 12 kept the 35 m jump.
- The path leaves the drawn line in one place: up to 15 px (4 m) left of it below belay 2. The proof picture shows it.
  Belay 12 sits 3 m above belay 11 because the topo marks it there, though it writes 90 ft: dots follow the marks.
- Rebuilt: 1341 points, 92 x 294 m, facing 72 degrees, 8.8 h on Jun 21, 0.5 h on Dec 21. Page looked at on the branch
  (`viewer-rainbow-wall`, port 8003, flat view, Jun 21 9:00): line on coloured rock from the foot to the summit, 13 dots,
  no console errors; a small hook shows where the path rejoins the drawn line at belay 2.
  `tests/check_skyline_table.py` and `check_sun.py` pass.
- Not verified: 3D view, phone width, the map page, a full "Validating changes" run.
- **Owner, on the second proof picture (13:25):** "looks great except for the first pitch or two, where the lines dont
  match one another". The shift onto the wall behind the pillar was the wrong repair. The right one: `pathcast.py
  --width 5` from each of `farfit.py`'s six best cameras. From the third (635540, 3997750, 5 m west of the best; score
  24.0 against 23.7) and the fourth the line is continuous from its foot on its own centre, and from the third pitches
  1 to 3 measure 39, 14, 35 m against 40, 15, 34 published (the shifted path gave 26, 10, 43). The route starts beside
  the pillar, on the ramp along its left flank, not on the wall behind its edge. Camera changed in `rw-010.json`, with
  the reason in its `error`. Line: 333 m, 1766 to 2030 m, 0.7 px from the centre of the drawn line on average, 5 at
  most; one 21 m step under the summit. Lesson for the procedure: when a line breaks at an edge, try the other
  equally good cameras before moving the line.
- Rebuilt and the proof redrawn: the cast line lies on the drawn line from foot to summit.
- **Owner: "Yes, it passes" (the line, 13:40).** Then: page looked at in 3D (line and dots drawn, turns) and at 375 px
  (no sideways scrolling), Juniper's map shows five walls with the Rainbow Wall as number 5, no console errors.
  `build_walls.py juniper` and `dark-shadows`: every other wall's files unchanged, numbers as in CLAUDE.md (7.8/2.7,
  6.8/0.6, Brownstone 8.8/4.3 facing 131, Dark Shadows 10.1/0.1 with 6382 cells). The Rainbow Wall: 1348 points,
  103 x 301 m, facing 74 degrees, 8.8 h on Jun 21, 0.5 h on Dec 21.
- Procedure updated: two new sections in `docs/adding-an-area.md` (a line beside a pillar's edge with belays from a
  second topo; a topo from below a big wall), the add-area skill's steps 1 and 6a, README's tool list, CLAUDE.md's
  validation line. A launch entry `viewer-rainbow-wall` (port 8003) is in main's `.claude/launch.json`, uncommitted.
- Open: The Original Route (needs the owner's pairs), and whether to publish the page with one route.
- **Owner, after previewing the branch's page (14:05):** "bird hunter looks great. we can depoy and revisit rainbow
  original route". Follow-up task written: [rainbow-wall-original-route.md](rainbow-wall-original-route.md).

**Review notes.** Changed: `pipeline/canyons/juniper.json` (the Rainbow Wall, one route), `pipeline/photos/rw-004.json`,
`rw-009.json`, `rw-010.json`, `rw-010-lines.json`, the wall's three files under `web/walls/juniper/`, `index.json`,
Juniper's `overview.json`; tools `pathcast.py` and `line2line.py` (new), `farfit.py`, `standpoint.py`; the procedure, the
add-area skill, README, CLAUDE.md. Checked as in How to check and the log. Look at: the first pitch (the camera was
chosen among six equally good ones by it) and the top (belay 12 at the topo's mark, a 21 m step under the summit).

**What this changes.**
- Answered: can a route beside a pillar's edge and up a crest be placed with no pairs, on the drawn line? Yes: 0.7 px
  from its centre, pitches 1 to 3 at 39, 14, 35 m against 40, 15, 34.
- Makes unnecessary: nothing dropped; `cast.py` stays for lines on open faces.
- Worth doing next: The Original Route with the owner's pairs; `pathcast.py --retrace` on the older detailed walls,
  whose traces have a click every 25 px.
