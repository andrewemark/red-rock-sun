---
title: The Original Route on the Rainbow Wall: register its topo with two or three clicked pairs
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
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
# The Original Route on the Rainbow Wall: register its topo with two or three clicked pairs

## Why
Owner, 2026-12-11, on publishing the Rainbow Wall with Bird Hunter Buttress alone: "we can depoy and revisit rainbow
original route". The page covers only the buttress at the wall's right end; The Original Route up the central corner
is the wall's classic and would bring the main wall onto the page.

## Done when
- [ ] The photo `rw-004` registered so that the traced foot lands on the base bench (about 1797 m), the top at the rim
      (about 2095 m), and the corner of pitches 2 to 6 lies on the line.
- [ ] The line cast foot to top with its thirteen belays, pitch lengths compared with the published ones, drawn into
      `rw-010` as a cross-check, proof pictures shown, the owner's check.
- [ ] The Rainbow Wall's page rebuilt with both routes; `unplaced` and CLAUDE.md's validation line updated.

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
Filled in when the work is finished: see the worklist skill, "Finish".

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
