---
title: The Rainbow Wall (Original Route and Bird Hunter Buttress), the detailed way
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# The Rainbow Wall (Original Route and Bird Hunter Buttress), the detailed way

## Why
Owner, 2026-12-11: "try rainbow wall, ideally more than one route". The Rainbow Wall is the biggest wall in Juniper
Canyon and was the best unused material among the photo topos on disk: The Original Route on a close topo from the
slabs below, Bird Hunter Buttress on a whole-wall topo and on a closer one with its twelve belays.

## Done when
- [x] Bird Hunter Buttress placed from a registered photo, with pitch marks, proof pictures and independent checks.
- [ ] The Original Route placed to the same standard, or left out with the reason on record. (Not placed yet: its photo
      is not registered; see the log.)
- [ ] The owner has decided what the page covers while only one route is placed (a 73 m strip on the right-end buttress).
- [ ] The page looked at: every line on coloured rock and ending in a dot; phone width; map updated.
- [ ] Checks from CLAUDE.md "Validating changes" pass; the procedure in docs/adding-an-area.md updated with what this wall taught.

## Notes
- Photos (private, not in git): whole wall from below Brownstone Wall (`rw-010`), the closer topo from about the same
  place (`rw-009`), The Original Route from the slabs below (`rw-004`).
- Wall point in the route database: 635386, 3997189 (UTM 11N), 740 m inside the south edge of Pine Creek's terrain square.

## How to check
Not finished: see the open boxes.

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
