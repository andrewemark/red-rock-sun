---
title: Narrow Dark Shadows Wall's extent: it spills onto Mescalito on the left and a bit on the right
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done: 2026-12-10
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-10
---
# Narrow Dark Shadows Wall's extent: it spills onto Mescalito on the left and a bit on the right

## Why
The owner, 2026-12-10: "we should narrow the extent of the dark shaadows area. its on a bunch of mescalito... the left
side is long and the right a bit too. good opportunity for the area crop like we did on other pages."

Dark Shadows Wall's face is still the automatic selection around one point (radius 170 m, `pipeline/canyons/pine-creek.json`),
so it takes in rock that is Mescalito's, not the wall climbers mean. The page's sun hours and energy are then an
average over the wrong rock, and the outline on Pine Creek's map covers too much. The walls done since (Ginger
Buttress, Magic Mountain, Brownstone) have an extent somebody set; this one, the repo's validation wall, does not.

## Done when
- [x] Dark Shadows Wall's face is cropped to the wall itself: shorter on the left (a lot) and on the right (a little),
      by the same means the other cropped pages use (find which: a face made from its routes, a set outline, or a
      crop of the view; say which and why in the log).
- [x] The owner has looked at the new extent on Pine Creek's map and on the wall's page and says it is the wall.
- [x] The five routes placed on 2026-12-09 still sit on the face, at the same places on the rock.
- [x] The sun numbers move because the rock changed: the new Jun 21 / Dec 21 hours and kWh are in the log with the
      old ones (9.3 / 0.1 h, 4.7 / 0.6 kWh), and CLAUDE.md "Validating changes", README and anything on
      `web/how-it-works.html` that quotes them are updated in the same change. No other wall's files change.
- [x] Checks from CLAUDE.md "Validating changes" pass; web/how-it-works.html updated if a calculation changed.

## Notes
- Banked by the coordinator from the owner's words; nobody has looked at the rock yet. Start by drawing the current
  extent (`python pipeline/overview_map.py`) and asking the owner where the left and right ends should be.
- Open question for the owner: is the upper face "to the top of Mescalito" (added earlier on purpose, see CLAUDE.md)
  part of what should go, or only the sides?
- Related: [face-outline-control](face-outline-control.md) (a face with a set outline), which this may use or
  partly settle. Whether the cropped wall also earns a front view and the "Detailed" tag is a separate choice.

## How to check
About 2 minutes. Both servers run on this Mac; the links work from the phone too.
1. [The wall's page, new](http://192.168.0.179:8043/pine-creek/dark-shadows?date=2026-06-21&time=16:00): turn it. The
   coloured rock should stop on the left at the rib just left of the route starts, and on the right a little past
   route 5 (Peyote Power); nothing coloured on the side of Mescalito that faces the open canyon. 61 % in sun.
2. [The same page before](http://192.168.0.179:8044/pine-creek/dark-shadows?date=2026-06-21&time=16:00), to compare: 46 %.
3. [Pine Creek's map](http://192.168.0.179:8043/pine-creek?date=2026-06-21&time=16:00): wall 1's patch is narrower and no
   longer reaches toward wall 5 (Mescalito East Face) along the foot.
4. [Flat picture](http://192.168.0.179:8043/pine-creek/dark-shadows?date=2026-06-21&time=16:00&3d=0): the five routes
   are on the wall in the same order, four together at the left foot and Peyote Power to the right.

- Before and proposal, as shown about 06:55: ![before](checks/dark-shadows-extent/before-3d.jpg)
  ![after](checks/dark-shadows-extent/proposal-a-3d.jpg)
- From above, the outline in red: ![outline](checks/dark-shadows-extent/terrain-proposal-a.jpg)
  ![cells before and after](checks/dark-shadows-extent/plan-before-proposal-a.jpg)
- Map and flat picture after: ![map](checks/dark-shadows-extent/map-after.jpg) ![flat](checks/dark-shadows-extent/flat-after.jpg)
- Numbers, before to after: cells 10610 to 6382; Jun 21 9.3 to 10.1 h and 4.73 to 4.79 kWh/m2; Dec 21 0.1 h and
  0.60 to 0.59 kWh/m2. Facing 16.3 degrees, unchanged.
- Accepted along the way (owner, 2026-12-10 about 06:56, by choosing among options after seeing the pictures): left
  end "At the rib crest", right end "130 m", upper face "Keep to the top", routes area "Just follows the crop".
- Not checked: the outline against a photo or on the ground; where Y2K starts (no position for it anywhere we
  have: it is taken to be left of the rib because it is listed on Mescalito's east face, not on this wall); a phone.
  The holes inside the wall and the ragged top are as before: this task only moved the ends.

## Work log
### 2026-12-10
- 06:49 start. Branch `task-dark-shadows-extent` in its own worktree (`../red_rock_sun-dark-shadows-extent`); data and
  `.venv` linked from the main checkout.
- **How the cropped pages were done.** All of them (Ginger Buttress x2, Brownstone, Magic Mountain, Funk Rock, Running
  Man, Great Red Book) are faces made from their routes' lines (`from_routes`: steep rock inside the outline of the
  lines plus 20 m). None has a set outline (`face-outline-control` was never built) and none is a crop of the view.
- **Which means here, and why.** A set outline (`outline` on the face: a closed list of lat/lon; only rock inside it
  counts), added to `select()` in `build_walls.py`. Not `from_routes`: this wall has no lines to make a face from
  (2026-12-09, `dark-shadows-routes`: 0 of 3 photos usable), and fall lines from five starts spaced by guess would
  let guesses set the extent. An outline says directly where the wall ends, which is what the owner asked for. The
  facing direction is still measured within 40 m of the anchor, so it stays 16.3 degrees and the routes' positions
  along the wall (`u`, metres from the anchor) do not move on the rock.
- **What the rock looks like** (`checks/dark-shadows-extent/terrain-proposal-a.jpg`: steep rock by facing direction,
  blue north, green north-east, orange east/south; yellow rulers = metres left/right of Dark Shadows' start). The
  north face of Mescalito is one band 480 m long. A rib comes down to the creek 45 m left of Dark Shadows' start,
  right at Parental Guidance; left of it the face carries on 150 m to the toe of Mescalito, outside the narrow
  canyon. The current face (radius 170) takes all of that on the left and runs 170 m right.
- **Proposal A** (red line in the same picture): left end on the crest of that rib, right end 130 m right of Dark
  Shadows' start (Peyote Power is at 91 m), top unchanged. 6382 cells instead of 10610; Jun 21 10.1 h / 4.79 kWh,
  Dec 21 0.1 h / 0.59 kWh (before: 9.3 / 0.1 h, 4.73 / 0.60 kWh). Pictures: `before-3d.jpg`, `proposal-a-3d.jpg`,
  `plan-before-proposal-a.jpg`. Not accepted yet: questions put to the owner (ends, top, what "routes area" means).
- About 06:56 the owner chose, from the pictures and four questions: left end at the rib crest, right end 130 m,
  keep the upper face to the top, and "narrow the routes area" means only that it follows the crop (no change to
  the strip each route's numbers come from, nor to the list). Proposal A is therefore the build.
- Built: `outline` (12 points) on the face in `pipeline/canyons/pine-creek.json`; four lines in `select()`
  (`pipeline/build_walls.py`). `build_walls.py pine-creek`, `build_overview.py pine-creek`, `overview_map.py` rerun.
  Changed generated files, all committed: `web/walls/pine-creek/dark-shadows.json`, `.3d.json`, `overview.json`,
  `web/walls/index.json`, `data/build_stats.json`, `data/overview.png`. No other wall's file changed (`git status`
  after rebuilding the whole canyon); a merge can rebuild rather than hand-merge.
- Numbers, before to after: 10610 to 6382 cells, face 342x366 to 229x361 m; Jun 21 9.3 to 10.1 h (9.35 to 10.13),
  4.73 to 4.79 kWh/m2; Dec 21 0.1 h (0.12 both), 0.60 to 0.59 kWh/m2; if vertical on Jun 21 4.98 to 5.11 h; median
  measured steepness 67.3 to 66.3 degrees. June hours went up because the rock taken off the left sat low and in
  the shade of the afternoon; at 4 pm on Jun 21 the page reads 61 % in sun instead of 46 %.
- Routes: facing direction, anchor, `routes` and `unplaced` in the wall's file are identical before and after, so
  each start is at the same metres along the wall from the same point. The lowest coloured rock under the three
  left starts is 1 to 4 m higher than before (1299/1299/1300 to 1303 m); Dark Shadows +1 m, Peyote Power the same.
  Risky Business's own Jun 21 energy reads 4.2 instead of 4.3 kWh/m2.
- Docs in the same change: `web/how-it-works.html` (a bullet and a detail on set outlines under "Finding the rock
  that counts"; 10,600 to 6,400 spots; 600 to 360 million samples; 5 s to 3 s; 9.3/5.0 to 10.1/5.1 h; 4.7 to 4.8
  kWh; median steepness 69 to 66 degrees, which was already stale at 67), README (`outline`, 66 degrees), CLAUDE.md
  "Validating changes" (10.1 h, 4.8 kWh, 6382 cells). The site names no source for the outline.
- Checks: `tests/check_sun.py` max diff 1.53 W/m2; `tasks.py check` OK; front page shows 10.1 h for Jun 21; the
  viewer's Sun energy for Jun 21 shows 4.8 (build: 4.79); wall page in 3D and flat, map, no console errors.
  Not rerun: the other canyons' builds (their inputs did not change) and the old-address redirects.

**Review notes (2026-12-10).**
What changed: Dark Shadows Wall has a set outline, the first face to have one; `select()` honours `outline`.
How it was checked: as above. Look at: the left end on the 3D page. Left as possible work, no task files made:
`face-outline-control` is now partly done (`outline` exists; `aspect`, the cut-off warning and drawing outlines on
`overview_map.py` do not); the holes and ragged top; whether Mescalito East Face should now be re-anchored to
cover the rock this wall gave up (it does not cover the north side between the rib and the toe).
Time: 06:49 to 07:00 by the machine's clock; the owner answered one set of four questions.

**What this changes**
- Does a set outline fix a wall whose automatic extent spills? Yes: one polygon, 4 lines of code, 6382 of 10610
  cells kept, and the June average moved 0.8 h, so the spill was not harmless.
- Makes unnecessary: the `outline` half of `face-outline-control`.
- Worth doing next: the same look at the other six automatic walls in 3D; the north side of Mescalito between the
  rib and the toe (Y2K's rock) is now on no wall.
- 07:0x the owner: "Yes, merge it". `checked` set; merged and deployed from main.
