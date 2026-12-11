---
title: Cloud Tower (Crimson Chrysalis, then the route Cloud Tower), the detailed way
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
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
- [ ] Crimson Chrysalis's photo is registered to the lidar with no clicked pairs, or with at most three, and the
      error bar (`spread.py`) and proof pictures are in the log and shown to the owner.
- [ ] Crimson Chrysalis is on a Cloud Tower page in Juniper Canyon as a traced line with pitch marks, its cast pitch
      lengths compared with the published ones.
- [ ] The route Cloud Tower: either on the site the same way (its own face if its rock faces another way), or the
      view check's result written down with the reason it was left out.
- [ ] The owner has checked the page against the topo.
- [ ] Checks from CLAUDE.md "Validating changes" pass; `docs/adding-an-area.md` has this wall's times and surprises.

## Notes
- Photos: `juniper/crimson-chrysalis/003` (the same file as `pine-creek/red-rocks-2015-2/005`), id `cc-003`;
  `juniper/red-rocks-2024/003`, id `ct-003`.
- Juniper Canyon is on Pine Creek's terrain square: the tools' default.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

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
