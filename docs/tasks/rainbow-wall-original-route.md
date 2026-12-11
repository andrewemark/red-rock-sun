---
title: The Original Route on the Rainbow Wall: register its topo with two or three clicked pairs
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11           # date the user approved the finished work
---
# The Original Route on the Rainbow Wall: register its topo with two or three clicked pairs

## Why
Owner, 2026-12-11, on publishing the Rainbow Wall with Bird Hunter Buttress alone: "we can depoy and revisit rainbow
original route". The page covers only the buttress at the wall's right end; The Original Route up the central corner
is the wall's classic and would bring the main wall onto the page.

## Done when
- [x] The photo `rw-004` registered so that the traced foot lands on the base bench (about 1797 m) and the top at the rim
      (about 2095 m). (Was also: the corner of pitches 2 to 6 on the line. `control.py` finds no steady corner from this
      camera; taken out as a condition, said in the route's `src`.)
- [x] The line cast foot to top with its thirteen belays, pitch lengths compared with the published ones, drawn into
      `rw-010` as a cross-check, proof pictures shown, the owner's check.
- [x] The Rainbow Wall's page rebuilt with both routes; `unplaced` and CLAUDE.md's validation line updated.

## Notes
- Everything tried is in [rainbow-wall.md](rainbow-wall.md) (2026-12-11) and in `pipeline/photos/rw-004.json` (`error`).
  The trace and thirteen belays are saved there; do not cast from its `p`.
- Start: the owner clicks two or three sure pairs on `pick.py --colour`, then `posgrid.py --cliffs` with the lens data's
  33.4 degrees held. Candidates for pairs seen in both photos: the left end of the big roof arch right of the route,
  the notch on the skyline at belay 13, the tree at belay 7.
- The procedure's section "A topo from below a big wall" has the two checks that caught the wrong camera.
- On disk for picking this up: the trace and belays (`pipeline/photos/rw-004.json`, in git); the two fits' best six
  cameras each (`data/photos/scratch/rw-004-f1.json` with the field of view free, `rw-004-f2.json` with it held at 33;
  not in git, on this machine only); the photo (`data/photos/trip-reports/juniper/rainbow-wall/004_overlay-rainbow-wall-1.jpg`,
  not in git); `tools/route_match/scratch/rw004_score_cameras.py`, which scores any list of cameras by pitch lengths and
  the corner. The registered whole-wall photo to cross-check against is `rw-010` (`proof.py <photo 010> rw-010 <out> --lines rw-004`).
- Commands that gave the candidates: `standpoint.py <photo> rw-004 635455,3997285,635530,3997345 3 --foot 2073,4567 --near
  635385,3997188,10 --fov 32.8,33.6 --pitch 44,48,52`; `farfit.py <photo> rw-004 <out> 635500,3997320,222,47,1,33.2
  635400,3997220,635560,3997400 10 --fov 32.8,33.4 --each --jump 8 --cliffs --mask 117,3930,1693,5115 --mask 156,274,919,860
  --mask 2600,58,3492,536 --mask 1200,5350,2500,5472`.

## How to check
About 2 minutes. Checked by the owner on 2026-12-11.
1. [The Rainbow Wall on Jun 21 at 9:00](http://localhost:8004/juniper/rainbow-wall?date=2026-06-21&time=09:00): two routes;
   route 2, The Original Route, runs from the wall's base up the middle to the rim, with a jog right along the ledges
   two thirds of the way up, and thirteen dots.
2. [The same, flat](http://localhost:8004/juniper/rainbow-wall?date=2026-06-21&time=09:00&3d=0): both lines on coloured rock;
   the table gives The Original Route 7.0 h and Bird Hunter Buttress 9.2 h on Jun 21.

- Proof pictures shown in the conversation (they show the photo, so they are in `data/quick/`, not in git): the topo
  photo with the lidar and the cast line on it, and the line drawn into the whole-wall photo.
- Foot at 1800 m (base bench about 1797 m), top at 2090 m (rim about 2095 m). Pitches 1 to 6: 39, 23, 28, 27, 16, 21 m
  against 43, 24, 21, 40 for two, 21 published; 10 to 13: 27, 15, 20, 19 against 21, 18, 24, 27.
- The line moves 1.1 to 2.1 m on average between the six best cameras, 5 to 10 m at most.
- The wall: 4518 cells, facing 63 degrees, 8.1 h on Jun 21, 0.2 h on Dec 21 (the buttress alone: 1348, 74, 8.8, 0.5).
- Not checked: the ledges of pitches 7 to 9 (no published lengths, the rock lies back from the camera); the corner of
  pitches 2 to 6 (`control.py` finds no steady corner); phone width.
- Accepted along the way, in the owner's words: "the last one i dropped wasnt confident in" (pair 4, held out, 13:2x);
  "Passes, merge it" (the line and the page, with the proof pictures).

## Work log

### 2026-12-11
- Picked up. Plan: the owner clicks two or three sure pairs on the picking page; `posgrid.py --cliffs` with the field of
  view held at the lens data's 33.4 degrees; then the two checks for a topo from below (foot on the base bench at about
  1797 m, the line drawn into `rw-010`); `pathcast.py`; proof pictures; the owner's check.
- Picking page: launch entry `pick-rw4` (port 8014, `--colour`), run from this worktree. It starts from the best camera
  of the fit with the field of view held (`rw-004-f2`: 635490, 3997330, 33.2 degrees), written into `rw-004.json` `p`
  in place of the 26 degree camera, because a saved `p` wins over `--cam`.
- `pick.py` fix: a note written by hand into `<id>.json` `error` (ours says why the photo is not registered) was handed
  to the page as a solve's error and its pair list threw on load. A string there is now kept as a note and written back
  until a solve replaces it.
- Waiting for the owner's pairs.
- The owner's first two pairs (both on the rim: photo 2110,154 and 714,83) did not fit: with the field of view held at
  32.8 to 33.6 degrees `posgrid.py` found no position within 40 px (the lidar points are 40 m apart; from 180 m out and
  300 m below they would need to be about 60 m apart), and with it free the fits wanted 17 to 26 degrees. The owner:
  "i might have done it badly and chose different features". Pairs cleared; clicking again.
- `posgrid.py --fov lo,hi` added: holds the field of view (and frees roll with two pairs).
- The owner's second two pairs: the route's top (photo 1908,309: 635351, 3997160, 2080 m) and the rim above it
  (2116,154: 635341, 3997164, 2103 m). They fit (0 to 7 px) but lie 26 m apart at the top of the wall: with the field
  of view at 33.4 degrees, 389 of about 600 positions on a 10 m grid fit them, and the roll they give (5 to 10 degrees)
  is not to be trusted (5 m of click error over 260 px is 8 degrees).
- Two scratch searches, neither picks a camera. `scratch/rw004_pairs_grid.py` (both pairs, then foot and belays cast):
  pitch chords are stable for pitches 2 to 6 (22, 21, 24, 14, 17 against 24, 21, 40 for two, 21 published) but the foot
  lands anywhere from 1764 to 1807 m. `scratch/rw004_anchor_grid.py` (top pair holds the aim, roll from the skyline,
  foot kept at 1785 to 1810 m): 213 positions, skyline 8 to 19 px over a patch 100 m across, the cast foot between
  635341,3997214 and 635380,3997189 (45 m), pitch error 19 to 31 %. Still not registered.
- What is missing is anything low on the wall. Asked the owner for one or two pairs there.
- The owner: "lower down was obstructed on the lidar". From the close camera the near ground fills the bottom third of the
  lidar view. A pair is a photo pixel and a point on the ground, so the lidar view need not be the photo's: the page now
  shows the lidar from `rw-010`'s standpoint (440 m out, whole wall from rim to base bench). `p` in `rw-004.json` is that
  viewing camera for now, not a fit: do not cast from it. (The "farther" button moves the saved camera itself.)
- The owner clicked again on a lidar view from `rw-010`'s standpoint: pair 3 at the right end of the ledge by belay 8
  (photo 2691,980: 635338, 3997195, 2002 m) and pair 4 low on the line (2077,4277: 1802 m), of which they said "the last
  one i dropped wasnt confident in". Pair 4 is 200 to 900 px off from every position that fits the other three: held out.
- `scratch/rw004_pairs_grid.py 5 33.0 635510,3997330,635600,3997410 1,2,3 45`: aim, tilt and roll fitted to pairs 1 to
  3 at each position, ranked by pairs plus skyline. One cluster, 635550 to 635565, 3997370 to 3997390: pairs 25 to 35 px
  (a pixel is 4 cm on the wall: about 1 m), skyline 11 to 21 px, foot at 1794 to 1802 m. Best: 635555, 3997375, yaw
  221.5, pitch 40.4, roll -1.9, field of view 33.0 (`rw-004.json` `p`; the six best in `data/photos/scratch/rw-004-f3.json`).
  This is where the first session's 26 degree camera stood (635550, 3997360): with the field of view held the foot comes
  down from 1843 m to the bench.
- `cast.py` from the six best: pitches 1 to 6 are 36 to 39, 24, 25 to 28, 28, 16, 17 to 24 m against 43, 24, 21, 40 for
  two, 21 published; 10 to 13 are 25, 15 to 18, 19, 25 against 21, 18, 24, 27. Pitches 7 to 9 (the ledges) jump between
  cameras (86 to 158 m for pitch 7). `control.py`: no steady corner beside pitches 2 to 6.
- `pathcast.py ... --width 25` (25 px is 1 m): one path, 0 px from the trace on average, foot 635381, 3997187, 1800 m,
  top 2090 m, 398 m along the lidar's steps; pitches 39, 23, 28, 27, 16, 21, 66, 56, 40, 27, 15, 20, 19.
  `spread.py` over the six: 1.1 to 2.1 m mean, 4.7 to 9.9 m at most (the foot and the ledges).
- Cross-check in `rw-010` (`proof.py <010> rw-010 <out> --lines rw-004`): the line starts at the wall's base where the
  slabs meet it and ends at the rim, left of the red central patch. Looked at; picture in `data/quick/rainbow-wall-rw-010-with-rw-004.jpg`.
- Canyon file: The Original Route added (5.12a, `top_belay`, pitches along the smoothed line: 35, 23, 27, 27, 16, 18, 48,
  36, 26, 26, 14, 19, 17 = 332 m, thirteen dots on the page), `unplaced` rewritten. The face is now the rock from The
  Original Route to Bird Hunter Buttress: 4518 cells (was 1348), 274 m wide, facing 63 degrees (was 74), Jun 21 8.1 h
  (was 8.8), Dec 21 0.2 h (was 0.5). Routes on Jun 21: The Original Route 7.0 h, Bird Hunter Buttress 9.2 h.
  `build_walls.py juniper` leaves the other four Juniper walls unchanged; `build_overview.py juniper` rerun.
- Page looked at flat (`/juniper/rainbow-wall?date=2026-06-21&time=09:00&3d=0`, launch entry `viewer-rw4`, port 8004): both lines on
  coloured rock, thirteen dots, no console errors. Not looked at: 3D, phone width.
- Proof pictures: `data/quick/rainbow-wall-rw-004-proof-whole.jpg` and `-route.jpg`. Shown to the owner with the check.
- Not checked: the ledges of pitches 7 to 9 (no published lengths; the rock lies back from this camera); the corner.
- Procedure updated (docs/adding-an-area.md, "A topo from below a big wall"); CLAUDE.md's validation line.
- The owner's check: "Passes, merge it".

**Review notes.** The Original Route is on the Rainbow Wall's page, placed from the topo taken below the wall with three
of the owner's four pairs and the field of view held; the face now runs from it to Bird Hunter Buttress. Checked by the
foot and top heights, pitch lengths, the spread between the six best cameras, and the line drawn into `rw-010`. Changed:
`pipeline/canyons/juniper.json`, `pipeline/photos/rw-004.json` and `rw-004-lines.json`, the wall's files under
`web/walls/juniper/`, `index.json`, `overview.json`, `data/build_stats.json` (generated data is committed: rebuild on a
conflict); `pick.py` (a written note in `error`), `posgrid.py --fov`, two scratch scripts; CLAUDE.md, the procedure.
Left open: the ledges of pitches 7 to 9; the grid search is still a scratch script, not a tool.

**What this changes**
- Answered: can a topo from below a big wall be registered with a few pairs? Yes, with three spread over 100 m of
  height, clicked on a lidar view from another standpoint: 1 to 2 m between the six best cameras.
- Makes unnecessary: nothing.
- Makes worth doing next: turning `scratch/rw004_pairs_grid.py` into a tool (pairs plus skyline with the field of view
  held, each pair left out in turn); the picking page's lidar view chosen apart from the photo's camera.
