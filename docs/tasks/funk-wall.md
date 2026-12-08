---
title: Funk Wall, the quick way: sun or shade this afternoon, timed
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-08 # date the user approved the finished work
---
# Funk Wall, the quick way: sun or shade this afternoon, timed

## Why
The owner plans to climb at Funk Wall this afternoon (2026-12-08) and wants to know whether it will be in sun or
shade. It is also the first test of making an area the quick way: route starts, lengths and rough lines only, no
photo matched to the lidar, no clicked point pairs. Ginger Buttress, the first area made from its routes, took a lot
of hand work; the project needs to know whether the short recipe is good enough for every new area.

## Done when
- [x] The owner has a plain answer for this afternoon, hour by hour, for the wall and for each route.
- [x] The face is made from its routes with no photo registration, and one picture of the selected rock is in front
      of the owner to confirm.
- [x] ~~A draft page for the wall opens locally and is not in the wall list or on the map.~~ Replaced at 11:21 by
      the owner's choice, relayed by the coordinator: the wall goes on the site as an obvious rough draft.
- [x] A wall can carry a rough-draft state (`rough: true`) in its config and built data, separate from `draft`
      (hidden).
- [x] The wall's page has a banner under the title saying it is a rough draft and what that means, readable on a
      phone.
- [x] The wall menu and the wall list mark it "Rough draft"; a rough wall on the map gets a dashed label ending
      "· draft".
- [x] ~~Funk Rock is on a map.~~ Removed: not possible yet. The map is one terrain square around Pine Creek and
      Funk Rock is 6 km outside it, so it is listed under "Not on this map". Belongs to `canyon-data-model`.
- [x] The changed rule is recorded where the old one is written; `web/how-it-works.html` and the README say what
      a rough draft is. No source is named on the site.
- [x] The work log has the clock time of each step, the total, what the owner was asked, and what was slow.
- [x] Checks from CLAUDE.md "Validating changes" pass (steps 1 and 2; no calculation changed, so
      web/how-it-works.html is untouched).

## Notes
- The wall is called **Funk Rock** everywhere (Ash Spring canyon, Calico Basin). No other "Funk" wall exists in
  Red Rock in either database, so it is taken to be the owner's "Funk Wall". Draft id `funk-rock`.
- It lies 6 km outside the Pine Creek terrain square. Terrain for it: `python pipeline/fetch_dem.py 36.1572 -115.4326
  1300 data/cb_local.tif data/cb_far.tif` (2.6 km square of 1 m lidar plus the far grid; 18 s, 27 MB, gitignored,
  kept in the main checkout's `data/`).
- Config: `pipeline/walls_calico.json`, built with `WALLS_CONFIG=pipeline/walls_calico.json python
  pipeline/build_walls.py funk-rock`. A stop-gap for a second terrain square until `canyon-data-model` is done.
- Where the positions come from is in `walls_calico.json` (`src`), not on the site.

## How to check
About 3 minutes. Viewer: launch entry `viewer-funk`, or `python3 scripts/serve.py 8047` in this worktree.

1. Look at the picture. Is the orange rock the wall you mean, with routes 1 and 2 on the higher ledge at the left
   and 7 to 9 starting lower at the right?
   ![Selected rock in plan and from in front](checks/funk-wall/selected-rock.png)
2. Open [Funk Rock today at 2 pm](http://localhost:8047/funk-rock?date=2026-12-08&time=14:00). Under the title
   there should be a dashed box, "ROUGH DRAFT: This wall's outline and its route positions were placed quickly
   and have not been checked. Treat the numbers as a first estimate." Is that obvious enough, and the right words?
   Below it: "0% in sun" and nine routes at 0%.
3. Open [the wall list](http://localhost:8047/?date=2026-12-08&time=14:00) and scroll to the bottom of the table:
   "Not on this map", then "Calico Basin: Funk Rock" with a dashed "ROUGH DRAFT" tag, NNE 19 degrees, 0%, 0.1 h.
   The Wall menu shows "Funk Rock (rough draft)".
4. Open [How it works](http://localhost:8047/how-it-works#checks) and find "Except walls marked Rough draft".
5. Narrow the window to phone width on step 2: the banner wraps inside the screen.

Evidence:
- Today, share of the wall in direct sun: 8:00 to 11:00 1 to 3%; 11:30 to sunset (4:20 pm) 0%. Direct sun for the
  day 0.1 h. Every route: 0% from 11:30 on, never above 7% of its length.
- The wall faces 19 degrees (north-north-east), about 59 degrees steep, 75 m wide, 57 m tall as selected. The
  afternoon sun is at 187 to 238 degrees: behind the wall the whole time.
- At 375 px wide the page does not scroll sideways (wall page and list); no console errors on `/`, `/funk-rock`,
  `/dark-shadows`, an old `#dark-shadows` link and `/how-it-works`. Dark Shadows shows no banner.
- After the build change, Dark Shadows still prints 9.3 h / 0.1 h / 4.73 / 0.6; `tests/check_sun.py` passes.

Not checked:
- That the selected rock is the real Funk Rock: only the map point (which sits at the slab's foot) and the shape in
  one area topo photo say so.
- The dashed map label for a rough wall: no rough wall is inside the map's square, so it has never been drawn with
  real data.
- Route starts are good to about 15 m along the wall; lines are fall lines, not the bolted lines.
- Summer numbers (10.7 h of sun on Jun 21): the model is known to be unreliable for summer sun on north faces.
- Which lidar survey covers this wall. The new square was filled from three surveys; "How it works" names one.
- `build_overview.py` was not rerun: no wall on the map changed.

Accepted by the owner along the way: the rough-draft state itself, relayed by the coordinator at 11:21: "we should
put it in a 'rough draft' state very obviously on the site." At 11:25, asked "Is the orange rock your wall, and may Funk Rock go live as a rough draft?", the owner answered:
"Yes, publish it".

## Work log

### 2026-12-08
Plan: find the wall, check terrain, place routes along the foot from lengths and the order in a topo photo, build
the face from its routes, answer for this afternoon, then a draft page. Clock times are the machine's.

- **11:15 start.** Read the notes and the route bundle. Red Rock Beta has "Funk Rock" (Calico Basin, Ash Spring) with
  9 sport routes, lengths (26 to 35 m, one of two 25 m pitches) and descriptions, but no coordinates for the area or
  any route. OpenBeta does not have the area at all (it is from 2025). Mountain Project's area page gives one point
  (36.15805, -115.43235) and says it faces due north; its area topo photo shows the nine routes left to right. Looked
  at two photos in the browser; nothing downloaded or kept.
- **11:15 terrain.** Outside the existing square, so fetched a new 2.6 km square: 18 s, 27 MB. No cost beyond that.
- **11:16 to 11:17 placing the wall.** Drew steep north-facing rock around the map point: the point sits at the foot
  of the only large north-facing slab there, 90 m long, 30 to 50 m tall, 55 to 80 degrees, facing about 20 degrees.
  Printed the slab's foot and top heights every 4 m. The topo photo shows routes 1 to 6 starting from a ledge and
  7 to 9 lower to the right, with the two-pitch route at the tall end; the lidar foot rises from 1207 m to 1220 m
  going east and the slab is tallest (50 m) at the west end, so route 9 went at the west (x 640988) and route 1 at
  the east (x 641020), 3 to 5 m apart along the foot. This was the only hand step: about a minute, by eye.
- **11:17 build.** `build_walls.py` only knew one terrain square. Added `WALLS_CONFIG` (another config file with its
  own `region`) and made the wall list and build stats keep walls from the other config. Wrote
  `pipeline/walls_calico.json` (draft wall, `from_routes` margin 20 / near 9 as Ginger Buttress, view from 300 m).
  Build took 5 s: 422 points, faces 19 degrees, Dec 21 0.1 h, Jun 21 10.7 h.
- **11:18 picture and answer.** `docs/tasks/checks/funk-wall/selected-rock.png` (plan and front view, drawn by a
  scratch script). Computed today's sun per 10 minutes from the built skyline: 0% from 11:30 to sunset, 1 to 3%
  in the morning; no route differs. **Answer given to the owner at 11:19, about 4 minutes after the start**,
  together with the picture and the question whether that is the wall.
- **11:20 draft page.** `/funk-rock` opens in the viewer with no viewer change and shows the same numbers (0% at
  2 pm, 0.1 h for the day, most 5% at 8:10 am); not in the wall list. Ports 8000 and 8031 were taken by other
  sessions' viewers, so a `viewer-funk` entry on 8047 was added to `.claude/launch.json` in this worktree only (not
  committed).
- **11:20 checks.** Dark Shadows rebuilt with the default config: 9.3 / 0.1 / 4.73 / 0.6. `check_sun.py` passes.
  First version of the list merge put the draft first in `index.json`; fixed so `walls.json`'s walls keep their order.
- Generated data committed: `web/walls/funk-rock.json`, `funk-rock.plan.json`, `index.json` (one draft entry
  added), `data/build_stats.json`. On merge, rebuild rather than hand-merge.
- **Total: about 6 minutes by the clock**, 4 to the answer.

What was needed from the owner: one thing, still open: is the selected rock the wall. Nothing else.

What was slow or by hand:
- No coordinates for the routes or the wall in either database; one map point from a web page was the only anchor.
- Finding the face from that point was by eye on a drawn map (a minute). A point that sat 50 m off, or a canyon
  with several similar slabs, would have needed the owner or a photo.
- Ordering and spacing the starts came from looking at a topo photo. Without one, the order would come from the
  database's left-to-right list and the spacing would be even.
- The pipeline had no way to use a second terrain square; the stop-gap took a minute and is not the real fix.
- No drawing tool in the repo for "show me the selected rock": a scratch script each time.

- **11:21 change of step 4** (coordinator, with the owner's words): the wall goes on the site, marked very obviously
  as a rough draft, instead of a hidden local draft.
- **11:22 to 11:27 rough-draft state.** `rough: true` replaces `draft: true` in `walls_calico.json`;
  `build_walls.py` writes it to the wall's file and its list entry, `build_overview.py` to a map entry.
  Viewer (`web/index.html`, kept to one CSS block, one banner line, one new function `roughRows` and four small
  in-line edits, because `viewer-layout-shift` is editing the same file): banner under the title; "(rough draft)"
  in the Wall menu; a tag in the wall list; listed walls outside the map's square get rows under "Not on this
  map", with sun numbers read from the wall's own file (one 0.14 MB fetch per such wall); dashed map label.
  `web/how-it-works.html`: a bullet under the checks. README: data format. Decision recorded in
  `verification-standard.md` and `initiatives/red-rock-wide.md` (the skill says a task touches only its own
  file and initiatives are edited on main; done here because the coordinator asked for it).
- The banner appears after the wall's data loads, so the page moves down by its height on rough walls only.
  `viewer-layout-shift` should know.
- `CLAUDE.md` still says the viewer and how-it-works "never say what is verified". The rough-draft label is at odds
  with that sentence. Not edited here: that file is the owner's to change.
- Checked in the browser at desktop and 375 px. Total with this part: about 13 minutes by the clock.

**Review notes**
- Changed: `pipeline/build_walls.py` (`WALLS_CONFIG`, list merge, `rough`), `pipeline/build_overview.py` (`rough`),
  new `pipeline/walls_calico.json`, `web/index.html` (rough-draft banner, tags, off-map rows),
  `web/how-it-works.html`, README, two decision records, generated data for one wall, this file and its picture.
  No calculation change.
- Checked: CLAUDE.md validation steps 1 and 2; the draft page loaded with no console errors; the list order of the
  ten published walls is unchanged. Steps 3 and 4 (overview map, full site walk) not run: the overview is untouched.
- Look at: the picture, and whether "margin 20 m" took too much rock behind the top of the slab at the east end
  (the selection is 75 x 57 m for 35 m routes). It does not change today's answer.
- Left for other tasks: a real second terrain square (`canyon-data-model`); Funk Rock on a map; publishing.

**What this changes**
- Question answered: can an area be made without photo matching, and how long does it take? Yes for a sun-or-shade
  answer: about 4 minutes to the answer and 6 in all, against hours for Ginger Buttress, with one question to the
  owner. Route positions are rough (about 15 m), which did not matter here because the whole wall faces one way.
- Makes unnecessary: photo registration as a step every new area must pass through; it becomes an upgrade for
  walls where routes differ in sun (corners, aretes, faces that turn).
- Worth doing next: `canyon-data-model` so a new terrain square is one config entry; a "show the selected rock"
  command that writes the confirmation picture; a second quick area that is harder (several similar faces, or a
  wall that turns a corner) to find where the recipe breaks.
- **11:25 approved.** The owner: "Yes, publish it" (the rock is the wall; publish as a rough draft). Merge and deploy follow on main.
