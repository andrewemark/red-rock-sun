---
title: Fit tools read the lidar once per ground position (about 20 times faster)
status: done        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: tools
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# Fit tools read the lidar once per ground position (about 20 times faster)

## Why
Owner, 2026-12-11: "the fit routine sure is slow"; "the goal is the set of tools is sped up with no major adverse
consequences ... our normal work fitting these routes much faster without much added risk to accuracy". In the Cloud Tower
session (129 minutes) the two searches took about 50 minutes of machine time: `standpoint.py` 20 and `farfit.py` 26.
Both cast rays over the lidar again for every trial camera, though at one ground position the view does not depend on
where the camera points or how far it zooms.

## Done when
- [x] `standpoint.py`, `farfit.py`, `gullyfit.py` and `linefit.py` run with the same arguments, the same search and the same
      score, and read the lidar once per ground position. The old way stays behind `ROUTE_MATCH_SLOW=1`.
- [x] On the four photos fitted with `farfit.py` so far (Crimson Chrysalis, Cloud Tower, both of Mt. Wilson's) the new
      run lands on the old run's ground position or the one beside it, with the route line within 1.5 m at the median.
- [x] The table agrees with cast rays on all three terrain squares, cameras outside the square included
      (`tests/check_skyline_table.py`).
- [x] The picking page loads and draws; one wall rebuilt with `web/walls/` unchanged (the site build does not use these tools).

## Notes
- `pick.march` is the kernel: one march outward per compass direction gives the skyline's height that way and, for
  `sweep.py`, the distance to the rock at every height below it (on a surface with one height per map point the
  distance only grows as a ray tilts up).
- `pick.sky_err` keeps one table (`Horizon`) for the place it was asked about last and uses it from the fourth camera in
  a row there. A search that moves the camera on every trial (the picking page's solver, `posgrid.py`) casts rays as before.
  A camera that looks out of the table makes it grow; nothing falls back to a wrong answer.
- Two things a cast ray does that the table had to copy to agree: it ignores ground within 27 m along the ray (on the map
  that is less far the steeper the ray), and it goes on over the far grid before and after the 1 m square.
- One thing it does not copy: `sky_rows` stops a ray 4 km into the square and calls that sky. The table sees rock
  beyond that. No photo so far has skyline that far inside its square.

## How to check
About 2 minutes; there is nothing to look at on the site (no page changed).
1. Read the table below: same cameras, lines about a metre apart, 2 to 13 times less waiting per run.
2. Optional, 30 s: `.venv/bin/python tests/check_skyline_table.py` prints one line per terrain square ending in `ok`.

| Run (arguments as logged in the wall's task) | Old | New | Ground position | Route line, new against old |
|---|---|---|---|---|
| `farfit` Crimson Chrysalis, 5 m, `--each` | 192 s | 20 s | same | 1.4 m median, 90 % within 2.0 |
| `farfit` Cloud Tower, 10 m, `--each --cliffs` | 405 s | 30 s | same | 0.7 m median, 90 % within 3.2 |
| `farfit` Inti Watana (mw-014), 25 m | 55 s | 26 s | same | 1.3 m median, worst 1.8 |
| `farfit` Resolution Arete (mw-015, camera outside the square), 30 m, `--each` | 7.5 or 11 min | 40 s | 30 m along the sight line (the old winner is second) | 0.7 m median, 90 % within 1.4 |
| `standpoint` Crimson Chrysalis, 30 m, 223 positions | about 8 min | 66 s | same | not cast (a rough camera) |
| `gullyfit` Birdland, 5 m | 59 s | 36 s | 5 m away (the old winner is second) | 1.5 m median, worst 3.9 |

- One run the old tool was never asked for: Crimson Chrysalis from `standpoint.py`'s first camera, 5 m over 135 x 105 m with
  `--each --crop --cliffs` (1232 positions), 115 s. It lands on the accepted camera's position (636060, 3997820); the line
  is 2.9 m from the accepted one at the median, worst 7.1.
- Table against cast rays, 40 random cameras per square: median 0.4 px, 95 % within 2.9 (Pine Creek), 3.8 (Calico Basin),
  1.9 (Mt. Wilson) on a 1536 px photo.
- Not checked: `linefit.py` and `edgefit.py` were not run; `cast.py` was not run on the new cameras (the line distances
  are from single rays through the trace points, and a few points per route slip past an edge that `cast.py` steps over);
  no photo with pairs picked by hand was refitted; the times in `docs/adding-an-area.md` are left as they were measured.

## Work log

### 2026-12-11
- Timed the pieces of `farfit.py` on `cc-003`: 2.5 s per ground position to draw the lidar at half size for the edges
  (`--each`), about 1 s for 260 to 420 skyline solves of 3 ms. Read the Cloud Tower session's transcript for the real
  commands and times.
- Trial as separate tools first (`sweepfit.py`, `sweepstand.py`, not kept): 12 to 27 times faster per fit, same cameras.
  Then moved into the tools themselves on this branch: `pick.py` (`march`, `horizon`, `sees_ground`, `sky_rows_table`,
  `frame_span`, `Horizon`, `sky_err`), new `sweep.py` (`sweep`, `pano_edges`, `edge_mean`, `edges`), `farfit.py` (its
  `edges()` and the edge term of its cost; 6 lines).
- First acceptance run differed on Cloud Tower (another camera, line 13 m away) and `gullyfit.py` on Brass Wall scored the
  same camera 2.7 higher. Column by column the table matched the rays there, so a random-camera test was written, and it
  failed: 5 % of columns tens of pixels off. Cause: ground within 27 m of the camera. A cast ray skips 25 m along itself
  and first tests the ground 2 m further; the table skipped a fixed distance on the map. Fixed with a second small
  table per direction for the ground nearer than 27 m (`NR`). After it: 0.4 px median on every square, and Cloud Tower
  lands on the old position.
- `gullyfit.py` still moves a little (Birdland 1.5 m): it reads its gullies again from each round's best camera, so a
  1 px change in round one changes the points it fits in round two. Its docstring already gives 1 to 3 m between its best six.
- Whole-command times above include about 8 s of start-up (terrain and compiling) and the final proof picture; per
  ground position the fit is now 50 to 100 ms against 1.7 to 3 s.
- Commands worth repeating: `ROUTE_MATCH_SLOW=1 .venv/bin/python tools/route_match/farfit.py ...` for the old way;
  `.venv/bin/python tests/check_skyline_table.py`.
- Checks: `tests/check_sun.py` 1.53 W/m²; `build_walls.py dark-shadows` 6382 cells with `web/walls/` unchanged; picking
  page (`pick.py ... brass-010`) serves its page, state, lidar picture, match and edges with no error.

**Review notes.** Changed: `tools/route_match/pick.py`, `farfit.py`, new `sweep.py`, new `tests/check_skyline_table.py`,
two lines of docs (CLAUDE.md "Keep in sync", README's file list). Checked as in How to check. Look at: `sky_err` in
`pick.py` (when the table is used) and the 4 km note above. Left as possible new work: the same table for
`edgefit.py`/`posgrid.py` (they call `sky_rows` directly), start-up time (8 s per run), and one command that runs
standpoint, fit, `localshift.py` and proof in a row.

**What this changes.**
- Answered: can the fit tools be much faster without moving the lines? Yes: 2 to 13 times less waiting per run, lines
  within 1.5 m at the median.
- Makes unnecessary: coarse-then-fine grids chosen to save time; `farfit.py` without `--each`.
- Worth doing next: one wide fine `--each` run per photo instead of several narrow ones (Crimson Chrysalis: 115 s).
