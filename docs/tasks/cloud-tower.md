---
title: Cloud Tower (Crimson Chrysalis, then the route Cloud Tower), the detailed way
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# Cloud Tower (Crimson Chrysalis, then the route Cloud Tower), the detailed way

## Why
Cloud Tower in Juniper Canyon holds Crimson Chrysalis (5.8+, nine pitches), one of the most climbed long routes at Red
Rock, and the route Cloud Tower (5.12a, seven pitches). Crimson Chrysalis is on the tower's north side and is known as
a shade route; when it gets sun, pitch by pitch, is what people ask. The tower is not on the site. Photo topos of both
routes are in the trip-report index (`pipeline/photos/trip-reports.json`, area "Cloud Tower"). Owner, 2026-12-11: "if
steph abegg has cloud tower and topos for the other 5.8+ thats popular up there we can run the co-reg pipline!"

Two stages. Stage 1: Crimson Chrysalis from the photo taken from in front. Stage 2: the route Cloud Tower, whose photo
looks up from the boulders below, only if it passes the view check.

## Done when
- [x] Crimson Chrysalis's photo is registered to the lidar with no clicked pairs, or with at most three, and the
      error bar (`spread.py`) and proof pictures are in the log and shown to the owner.
- [x] Crimson Chrysalis is on a Cloud Tower page in Juniper Canyon as a traced line with pitch marks, its cast pitch
      lengths compared with the published ones.
- [x] The route Cloud Tower: either on the site the same way (its own face if its rock faces another way), or the
      view check's result written down with the reason it was left out.
- [x] The owner has checked the page against the topo.
- [x] Checks from CLAUDE.md "Validating changes" pass; `docs/adding-an-area.md` has this wall's times and surprises.

## Notes
- Photos: `juniper/crimson-chrysalis/003` (the same file as `pine-creek/red-rocks-2015-2/005`), id `cc-003`;
  `juniper/red-rocks-2024/003`, id `ct-003`.
- Juniper Canyon is on Pine Creek's terrain square: the tools' default.

## How to check
About 4 minutes. Branch `task/cloud-tower`; the page is served from the worktree on port 8031.
1. [Cloud Tower, Jun 21, 7:30 am, flat](http://localhost:8031/juniper/cloud-tower?date=2026-06-21&time=07:30&3d=0):
   Crimson Chrysalis runs up the middle of the coloured buttress with nine belay dots, moving right at the seventh
   and back left to the top. Put the photo topo beside it.
2. [The same in 3D](http://localhost:8031/juniper/cloud-tower?date=2026-06-21&time=07:30): the line stays on the
   buttress front as you turn it.
3. [Dec 21, noon](http://localhost:8031/juniper/cloud-tower?date=2026-12-21&time=12:00&3d=0): in shade (0.2 h of sun that day).
4. [Juniper Canyon's map](http://localhost:8031/juniper): Cloud Tower's outline sits on the tower north of Rainbow Mountain's east peak.

- Proof pictures (the photo, the lidar laid on it, the lidar alone, with the cast line) were shown in the
  conversation; they hold the photo and are not in git.
- Fit: skyline 7 px, rock edges 2.2 px. Line moves 2 to 3 m near the top and 5 to 8 m in the lower half between
  equally good cameras. Pitches 2 to 9 cast 256 m against 244 m published.

Not checked: the lowest 15 to 20 m of the route, which the photo does not show (the line starts where the topo's
line meets the boulders); phone width; the line sideways against a feature (the corner found is not steady). The
route Cloud Tower is not on the page: its photo cannot be registered.

## Work log

### 2026-12-11
- Started 07:26. Plan: Crimson Chrysalis first (trace, `standpoint.py`, `gullyfit.py`, `localshift.py`, `spread.py`,
  `cast.py`, build, proof pictures), then the view check for the route Cloud Tower's photo.
- Looked for the "half done" Cloud Tower work the coordinator's status mentions (camera at about 6 m): no file,
  branch or command for it exists in the repo, `data/` or the session records. Started from nothing.
- `cc-003`: Canon compact at its wide end, taken 2012-04-09 10:15, 1743 x 2560 as published. Title painted out of a
  copy (`data/photos/scratch/cc-003-notitle.jpg`). `autotrace.py ... "Crimson Chrysalis=red" --box 780,400,1080,2380`:
  83 clicks, 2029 px, the whole line; its 29 "belays" include bolts, so belays are set by hand.
- `standpoint.py`, 30 m grid over 600 x 480 m north of the tower, the foot held within 60 m of the route's map point
  (635986, 3997498): one winner, skyline 14 px at 636090, 3997820 (340 m out, looking 202 degrees, up 24); the next
  best 54 px. 8 minutes for 320 positions.
- 10 m grid round it: 13 to 14 px at two positions 60 m apart. View check passed: the lidar from there shows the
  tower, its fluted pillars and the chimneys between them, as the photo does.
- `farfit.py --each` (15 m, then 5 m, `--jump 8`): skyline 12 px, edges 3.2 px. `localshift.py`: the top of the
  tower held (-12, 8 px), the middle and the foot not (about 100 px down). Its answer at the foot changed sign
  between two runs (boulders): not to be trusted alone there; I looked at the overlay as well.
- A nearer standpoint with the lens's full field of view (the published frame is a crop: 1743 x 2560 is not the
  sensor's shape) was searched and fits far worse (33 px and up). `farfit.py --crop` (new: fits the image centre
  too): edges 2.2 px median, centre moved under 1 % of the height. Not the cause.
- First cast: 180 m against 305 m published, the line running towards the camera in the air. The foot's ray meets
  the near edge of the bench in front of the wall (1546 to 1550 m), even with the trace started 100 px up, and
  `cast.py` then holds every later point at that distance. So the fitted camera is too low: seen from 50 m higher
  the wall is 5 % taller against its skyline width, which is the 100 px. The ground 50 m higher there is the steep
  rock of the formation north of the wash (1570 to 1620 m at 635980..636040, 3997870), which `standpoint.py` and
  `farfit.py` skip as cliffs. `farfit.py --cliffs` (new) run over it.
- The route Cloud Tower's photo (`ct-003`, taken 2015-09-09 from the boulders below, looking up): `autotrace.py
  --bridge 40` takes the line from the foot to belay 5 and wrongly bridges the dotted pitches 6 and 7, which the
  topo draws as hidden (through the tower and up its west face). Not yet fitted.
- `farfit.py --each --crop --cliffs`, 10 m then 5 m: best 636060, 3997820 (looking 198 degrees, up 21, field of view
  38, image centre 1.7 % right and 1.6 % down), skyline 7 px, edges 2.2 px median (a camera 1 degree off: 6.4). 10 min
  for the 10 m grid with the centre fitted (six numbers per position). From there the cast has no slipped points.
  The camera that works is 30 to 40 m from the earlier ones and lower, not on the high rock: what changed the answer
  was the image centre together with positions the ground-only search had skipped. My "50 m higher" reading of the
  geometry was wrong; the cast failing was the real evidence.
- `spread.py` over the six best: 2 to 3 m in the top third, 5 to 8 m in the lower half; two of the six put the foot
  on the bench (31 m), so the foot is the least certain part.
- `cast.py`: 282 m, foot 635963, 3997491 at 1561 m, top 635931, 3997443 at 1800 m. Raw pitches 26, 29, 27, 37, 26,
  39, 40, 29, 29 against published 43, 27, 30, 37, 34, 30, 40, 23, 23 (287 m). Pitches 2 to 9: 256 against 244.
  Pitch 1 is 17 m short: the bench and boulders hide the lowest part of the wall; nothing added. Along the smoothed
  line the page draws: 25, 26, 25, 36, 25, 25, 38, 26, 27 (253 m), used for `pitches` so the dots sit on the belays.
  The route database's point is 24 m east of the foot.
- `control.py` pitches 1 to 4: a corner 3.3 m right of the line, quartiles 2 to 5 m. Not turned.
- `localshift.py` at the end: top -8, 20 px; foot 48, -28 px at a clear minimum; middle 24, 100 px, where the edges
  are all vertical and a vertical shift is not held by them. Not resolved by a tool: the proof picture is the check.
- Canyon file: area `cloud-tower`, one face made from the one route (545 points, 68 x 273 m, facing 8 degrees),
  view from the photo's standpoint (bearing 17, 372 m). Sun: Jun 21 6.5 h, Dec 21 0.2 h; Crimson Chrysalis 7.4 h on
  Jun 21. Full `juniper` rebuild: the other three walls unchanged (7.8/2.7, 6.8/0.6, 8.8/4.3, 4407 cells);
  `check_sun.py` 1.53 W/m². Only this wall's files, `index.json`, Juniper's `overview.json` and `build_stats.json` changed.
- Page looked at flat and 3D at 900 px: line on coloured rock, nine dots, no console errors. Phone width not looked at.
- **The route Cloud Tower (`ct-003`): view check failed.** 20 skyline columns (clouds cover the rest), looking up
  45 to 57 degrees; `standpoint.py` gives 15 to 17 px at positions 130 m apart, no winner. Its last two pitches are
  drawn dotted (out of sight). Left out; `unplaced` on the page says so.
- Proof pictures: `data/quick/cloud-tower-cc-003-proof-route.jpg` and `-whole.jpg` (not in git), shown to the owner.
- Times: 07:26 start; 07:53 first cast (wrong); 08:12 the camera that works; 08:20 page built; 08:22 written up.
  56 minutes, of which about 40 went on the camera.
- A launch entry `viewer-cloud-tower` (port 8031) was added to `.claude/launch.json` in the main checkout, uncommitted.
- Owner, in the conversation, on the proof picture and the page: "Yeah merge it".
