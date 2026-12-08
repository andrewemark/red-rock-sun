---
title: Stop page elements shifting when sliders move and buttons are clicked
status: done        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
user: check
checked: 2026-12-08
---
# Stop page elements shifting when sliders move and buttons are clicked

## Why
Moving the date or time slider, or clicking a button, makes parts of the page jump: text and numbers change
length, blocks appear or change height, and what sits below them moves. The thing being watched (the wall, a
number) shifts under the finger or the eye, which makes the page feel unfinished and makes it harder to compare one
moment with the next. Reported by the user on 2026-12-08; which elements move has not been listed yet.

## Done when
- [x] The elements that move are listed in the work log, per page (canyon map, a wall page, a front-view page), at
      phone width (375 px) and desktop, for: dragging each slider, each button and toggle, opening each
      "more info" note, and a wall's data finishing loading.
- [x] Dragging either slider across its whole range moves nothing on the page except what is meant to change
      (the picture, the numbers' digits, the chart's marker). Numbers that change length do not push their
      neighbours (fixed-width digits or reserved width).
- [x] Clicking a button or toggle changes its own state without moving the controls beside it or the content
      below, unless it opens something, and then only what is below the opened block moves.
- [x] Space for the wall picture, chart and calendar is reserved before the data arrives, so loading does not
      push the page down.
- [x] Checked on a phone-sized screen and desktop on the canyon map, `/dark-shadows` and one other wall; no
      console errors. Checks from CLAUDE.md "Validating changes" pass (one step not run, see the log).
- [x] The rough-draft banner (new on main since this branch was cut) has its space settled before the wall's data
      arrives; a wall that is not a rough draft leaves no gap. (Added by the owner, 2026-12-08.)
- [x] On the canyon map, the line from a wall to its label cannot be mistaken for the wall's highlight: it is
      a neutral colour with a dot on the wall, and short. (Added by the owner, 2026-12-08.)

## Notes
- CLAUDE.md trap: `aspect-ratio` plus `min-height` on the face figure forces it wider than a phone. Do not bring
  `min-height` back as the way to reserve space.
- Likely causes to look for first: readouts whose text length changes with the value, blocks shown or hidden by
  state, and the figure's height being set only after its data loads. A layout-shift measurement in the browser
  (or comparing element positions before and after an action) finds them without guessing.
- The front-view pages change the picture's shape per face (portrait for a tall face); reserve space from the
  view's size in the wall's data.
- Worth doing before an area is published on its own ([one-area-well](initiatives/one-area-well.md)), but not
  part of that initiative.

## How to check
About 5 minutes. The links open this branch's copy of the site on port 8001 (launch entry `viewer-branch`, or
`python3 scripts/serve.py 8001` from this worktree); port 8000 is still the site as it is on main, for comparison.
Narrow the browser window to phone width for steps 1 to 3 if you can: that is where it used to jump most.

1. [Dark Shadows, Jun 21, 11:00 am](http://localhost:8001/dark-shadows?date=2026-06-21&time=11:00): drag the time
   slider from one end to the other. The wall picture and everything under it should stay exactly where they are;
   only digits, colours and the picture's shading change.
2. Same page: press "Hours of sun", "Sun energy", "At this time", then "Play day" and "Pause". The buttons change
   and the numbers and colour key change, but nothing beside or below them moves.
3. [Ginger Buttress East](http://localhost:8001/ginger-buttress-east?date=2026-06-21&time=11:00): reload it a few
   times. The page should appear already in its final shape (heading, tall picture box, route rows) and then fill in.
4. [Canyon map](http://localhost:8001/?date=2026-06-21&time=11:00): drag the time slider into the night and back.
   The map, the wall labels on it and the wall list stay put.
5. [Canyon map, Jun 21, 11:00 am](http://localhost:8001/?date=2026-06-21&time=11:00), window narrowed to phone
   width (the link cannot set the width): every label sits beside its own wall, joined to it by a short pale line
   with a dot on the wall. No long coloured lines across the map; walls 4, 7, 9 and 10 are the ones that had them.
6. [Funk Rock](http://localhost:8001/funk-rock?date=2026-06-21&time=11:00), a rough draft: reload it a few times.
   The dashed "Rough draft" banner should be under the title from the first frame, and the controls below it
   should not drop when the picture and numbers arrive. Then open [Dark Shadows](http://localhost:8001/dark-shadows?date=2026-06-21&time=11:00):
   no banner and no empty gap where it would be.
7. For contrast, the same Dark Shadows page [as it is today](http://localhost:8000/dark-shadows?date=2026-06-21&time=11:00)
   and [the map as it is today](http://localhost:8000/?date=2026-06-21&time=11:00).

Evidence:
- ![Time slider on a phone, before and after](checks/viewer-layout-shift/slider-phone.png)
- ![Hours of sun button on a phone, before and after](checks/viewer-layout-shift/buttons-phone.png)
- ![Canyon map on a phone, before and after](checks/viewer-layout-shift/map-phone.png)
- ![A wall page while loading and loaded, before and after](checks/viewer-layout-shift/loading-phone.png)
- ![Map labels and their pointers on a phone, before and after](checks/viewer-layout-shift/pointers-phone.png)
- ![Rough-draft banner while loading and loaded, before and after](checks/viewer-layout-shift/banner-phone.png)
- ![Desktop wall page after the change](checks/viewer-layout-shift/after-desktop-dark-shadows.png)
- Elements that changed position, measured on the canyon map, Dark Shadows, Brass Wall and Ginger Buttress East at
  375 px and 1280 px: time slider, before up to 59 px (wall pages) and 29 px plus map labels up to 202 px (map);
  after 0. Colour buttons: before up to 125 px; after 0. Date steps: before up to 25 px; after 0. Loading:
  layout-shift score before 0.17 to 0.26; after 0. Notes: 0 before and after.
- Sun check passes (largest difference 1.53 W/m²). Rebuilding Dark Shadows and both Ginger faces printed the
  expected numbers (9.3 h / 0.1 h, 4.73 / 0.6 kWh; 7.8 / 2.7; 6.8 / 0.6) and left the wall files byte-identical.

Things you will see that are new, and are deliberate:
- A small gap after a number that is shorter than its longest value ("0%    in sun", "89 W/m²  on the rock"). The
  room is kept so the words after it do not slide when the number grows.
- Some sentences are split or reworded so each has its own fixed line: "Wall faces 16°, sun behind it" (was
  "behind the wall (faces 16°)"), "At most 12% of the wall in direct sun (at 10:30 am)" (was "Never more than ...
  (most at ...)"), and the line about how the wall is drawn moved from the colour key to its own line under it.
- Map labels are placed differently: each takes the nearest free spot beside its wall, not on top of it.
- "How it works" now comes before the loading message, the wall list's explanation sits above the list, and at
  night the map labels show a dash where the percentage goes.

Not checked:
- A real phone or Safari or Firefox: everything was measured in Chromium (the app's browser pane and headless Chrome).
- A slow network. Loading was measured locally and with the wall data held back by a test server; the page is
  blank above the fold until the small wall list arrives, by design.
- `pipeline/overview_map.py` (step 3 of "Validating changes"): no wall changed, so it was not run.
- Widths between the ones measured (320, 375, 768, 1024, 1280 on Dark Shadows; 375 and 1280 on the rest).

## Work log

### 2026-12-08
Plan: measure which elements move (positions before and after each action, and the browser's layout-shift entries
for loading), list them here, fix them in `web/index.html`, measure again, then the checks from CLAUDE.md.

**How it was measured.** `docs/tasks/checks/viewer-layout-shift/measure.js` (paste into the console, or serve it and
`eval` it) records the box of every visible element in page coordinates, performs an action, and reports the
elements whose left, top, width or height changed by more than 0.5 px. `H.time()` drags the time slider from
4:00 am to 8:30 pm, `H.date()` steps the date through the 21st of every month, `H.click(sel)` clicks a button,
`H.tips()` opens and closes every "more info" note, `H.labels()` follows the wall labels on the canyon map,
`H.load()` returns the browser's layout-shift entries since the page started. Pages: `/`, `/dark-shadows`,
`/brass-wall`, `/ginger-buttress-east`, each at 375 x 812 and 1280 x 800, starting from `?date=2026-06-21&time=11:00`.
The page has one slider (time); the date is a date field, so "each slider" became the time slider plus date steps.
This checkout was served on port 8001 (new launch entry `viewer-branch`), because port 8000 is the main checkout.

**Before: what moved** (same on both older walls and the front-view wall unless said).

| Action | Phone, 375 px | Desktop, 1280 px |
|---|---|---|
| Drag the time slider, wall page | Readout block changes height by 58.5 px (its lines wrap to 1, 2 or 3 rows; two of them appear and disappear), so the wall picture, key, route table and all below move 58.5 px. Route table columns move 6 to 7 px; on Dark Shadows one route name re-wraps (70 px). | Nothing moves vertically. In the readout row the big number changes width by 28 to 43 px and "Sun ...° azimuth" slides 320 to 335 px sideways as the W/m² text beside it appears and disappears. |
| Drag the time slider, canyon map | Readout changes height by 29 px, so the map and wall list move 29 px. Wall list columns move 4 to 5 px and one wall name re-wraps (rows below move another 17 px). All 10 wall labels on the map move, by up to 202 px; a label's width changes by 30 px. | Big number changes width by 146 px; 1 of 10 map labels moves 25 px. |
| Step the date, wall page | Dark Shadows: the "Sun on at least a quarter of the wall" line is one or two rows, so everything below moves 25 px. Table columns 1 to 7 px. Brass and Ginger: only widths inside the readout and table (1 to 9 px). | Dark Shadows: that line is 1 px taller with a time button in it than without, so everything below moves 1 px. Readout items slide 28 to 46 px sideways. |
| Step the date, canyon map | Wall list columns 2 to 3 px; a wall name re-wraps, rows below move 17 px. | Big number 20 px wider or narrower, the sun line beside it slides 20 px. |
| "At this time" / "Hours of sun" / "Sun energy" | Readout height changes 52.5 px and the colour key 26 to 72 px, so the picture moves 52.5 px and the route table and all below 79 to 125 px (125 on the front-view wall, whose key has a longer sentence). | Readout items slide up to 430 px sideways; key entries change. On the front-view wall the key wraps to a second row: the table and all below move 26 px. |
| "Play day" | The button is 14.5 px narrower as "Pause". Nothing beside it at these widths. | Same. |
| Open a "more info" note (4 of them) | Nothing moves: the note floats over the page. | Nothing moves. |
| Page loads, wall page | Layout-shift score 0.17 to 0.20. The page first draws as the canyon map, then turns into the wall page when the wall list arrives: the back link appears (heading and all below move 49 px), the colour buttons appear (controls grow from 99 to 209 px), the sun line appears, and the heading re-wraps when the wall's name arrives (39 to 72 px). Total: the slider moves from y 221 to 414. On a front-view wall the picture box then changes from 343 x 187 to its portrait shape when the wall data arrives, pushing everything below it. The route table appears below the picture when the data arrives. | Score 0.18: heading and controls move 49 to 50 px, the readout 82 px. |
| Page loads, canyon map | Score 0.26: heading changes from one line to three (67 px), then the wall list fills in. | Score 0.02: the wall chooser widens when its list arrives, pushing the date field and Play sideways; the paragraph under the wall list moves down as rows fill in. |

So the guesses in Notes hold: readouts whose length changes, blocks shown or hidden by state, and the picture's
shape set only after its data loads. Two more that were not guessed: the page starts as the canyon map on every
address, and the map's wall labels are re-placed on every frame from widths that change.

**What changed** (`web/index.html` unless said).
- The page decides from the address whether it is a wall page before the first frame (it used to start as the
  canyon map everywhere), and the top block stays unseen until the wall list (`index.json`, about 1 kB) arrives,
  so the heading, wall chooser and controls are drawn once, in their final place.
- `index.json` entries now carry `routes` (how many) and `view` (`[w, h]` of a front view). `frame()` uses them to
  set the picture's shape, the fixed sentences and that many empty route rows before the wall's file arrives;
  `blank()` empties the last wall's numbers and pictures when another wall is chosen. `pipeline/build_walls.py`
  writes the two fields, README "web/walls" describes them. `web/walls/index.json` was filled in from the wall
  files, then a rebuild of three walls produced the same file: nothing to rebuild at merge.
- Readout: a grid. The big number has a fixed-width cell; the four small lines each have their own cell (two
  under each other beside the number on a wide screen; stacked below it under 1000 px, always three rows).
- Numbers whose digit count changes are followed by unseen zeros up to their longest value (`nb()`), and all
  digits are fixed-width (`tabular-nums`), so the words after a number never slide.
- The "Sun on at least a quarter of the wall" line keeps one row (two on a phone, label then times). The colour
  key keeps one row (two on a phone). Both tables have fixed column widths. "Play day" keeps its width as
  "Pause". The wall chooser has a fixed width. The canyon map's wall list is drawn from the wall index at once.
- Map labels keep the width of their percentage, so their placement no longer changes from frame to frame.
- Tried and dropped: number boxes sized in `ch` (3 px short in the heading font), and padding in front of the
  number (it indented the big number away from the left edge).
- No calculation changed, so `web/how-it-works.html` is untouched.

**After: what moves.** Same harness, same pages and widths: nothing changes position on the time slider, date
steps, the three colour buttons, Play, the four notes, or loading (layout-shift score 0 on all eight runs; map
labels moved 0 of 10). What the harness still reports is an element's own text changing size inside its reserved
box: the big number's text, the colour key's entries when the colouring changes, a time button and a W/m² figure
in a right-aligned table cell (7 to 8 px, digit count). Dark Shadows was also run at 320, 768 and 1024 px: clean,
after the low-sun sentence was shortened to fit two rows at 320.

**Checks.** `tests/check_sun.py`: max difference 1.53 W/m². `build_walls.py dark-shadows ginger-buttress-east
ginger-buttress-northeast` (DEMs linked in from the main checkout for the run): 9.3 / 0.1 h and 4.73 / 0.6 kWh;
7.8 / 2.7 h; 6.8 / 0.6 h; wall files unchanged byte for byte, only timings in `data/build_stats.json` differed
and were not kept. Viewer: map, `/dark-shadows`, `/brass-wall`, both Ginger faces, an old `#dark-shadows` link
(redirects), choosing another wall from the list, the address following the slider, "Sun energy" on Jun 21
showing 4.7; no console errors. Not run: `overview_map.py` (no wall changed).

**Review notes.** What changed and how it was checked are above. Look at: the gaps after short numbers and the
reworded lines listed under "How to check"; they are the visible price of nothing moving, and each is a one-line
change to undo. The test pictures were made with headless Chrome and two throwaway servers that are not in the
repo; `measure.js` is. New launch entry `viewer-branch` (port 8001) serves a worktree beside the main checkout.
On the check flow itself: a check's links need a server for the branch, and nothing in the flow starts one; the
review page shows the links but they only work while port 8001 is being served from this worktree.
Nothing left as a new task.

**What this changes**
- Answered: which elements move and whether that can be stopped without redesign. Yes: movement went from up to
  125 px per action (202 px for map labels) to 0 on every measured page and width.
- Makes unnecessary: nothing on the board. Later viewer tasks should put new readouts in reserved cells and run
  `measure.js`.
- Worth doing next: a look on a real phone, and letting the review flow start a server for the branch it shows.

**Added by the owner, 2026-12-08 (through the coordinator): the map's label pointers.** The line from each wall to
its label was drawn in the wall's own colour and, when a label had been pushed far from its wall, read as a streak
of highlight in the wrong place (worst on a phone; walls 4 and 7 in the owner's screenshot). New Done when box.
- Tried first, as suggested: only redraw the line (neutral, dot on the wall, to the nearest edge of the label).
  Not enough at phone width: labels were still pushed up to 250 px straight up or down, so the map got several
  long parallel pale lines, and one label hid behind another.
- So the placing changed as well (`drawMap` in `web/index.html`, drawing only: no data, no calculation). Each
  label now takes the nearest free spot around its wall: beside it at 8 px (right, left, below, above, then the
  diagonals), then further out in 8 px steps, clear of the labels already placed and, when there is room, of the
  other walls' marks. It used to sit on top of its own wall on a phone and move only up or down.
- The pointer is a 1.5 px pale line over a dark edge with a dot on the wall, drawn for every label (the dot shows
  exactly which rock is meant; the label's coloured dot still matches the wall's highlight).
- Measured on Jun 21 at 375 px and 1280 px: 10 labels, 0 overlapping, 0 moving as the time slider is dragged;
  the map itself still does not move; loading score 0. No console errors.
- Not checked: other map sizes between phone and desktop, and how it copes with many more walls than 10.

**Added by the owner, 2026-12-08 (through the coordinator): merge main, and the rough-draft banner.** Main had
gained Funk Rock and a rough-draft state for walls (`bca7abf`): a dashed banner under the title, a tag in the wall
menu and list, and a "Not on this map" group in the canyon map's list. The banner appeared when the wall's data
arrived and pushed the page down. New Done when box.
- Merged `main` into this branch. Conflicts in `web/index.html`, `pipeline/build_walls.py`, `README.md` and
  `web/walls/index.json`, resolved so both stand: this branch's version with main's rough-draft changes carried in.
  Nothing rebuilt; `index.json` got `routes` and `view` for Funk Rock from its wall file, as for the others.
- Banner: `frame()` now shows or hides it from the wall index's `rough` flag, before the wall's own file is
  asked for, so it is under the title from the first frame (117 px tall at 375 px, 71 px at 1280 px) and absent,
  with no gap, on other walls. Measured at 375 px: the controls sit at y 285 while loading and when loaded.
- "Not on this map": the list drawn before the map data arrives could not tell which walls are off the map, so
  it would have gained a heading row later. `index.json` entries now carry `offmap: true` for a wall built from
  another config (`build_walls.py` writes it under `WALLS_CONFIG`; set by hand for Funk Rock here, same result as
  a rebuild). The group and its rows are there from the first frame, with dashes until the wall's year map arrives.
  Main's `roughRows` and `LIST` became `offRows` and the existing `INDEX`.
- Measured again after the merge, same harness: `/funk-rock`, `/dark-shadows`, `/ginger-buttress-east`,
  `/brass-wall` and the map at 375 px and 1280 px. Nothing changes position on the time slider, date steps,
  colour buttons, Play or notes; loading score 0 on all runs; map labels 0 of 10 moving, with the
  "Not on this map" group in the list. No console errors. Sun check 1.53 W/m².
- Pictures: `banner-phone.png` is new. The earlier ones were not retaken: what they show did not change.
- Not checked: `build_walls.py` was not run after the merge (the brief said rebuild nothing; the merged file
  parses, and the `offmap` line has not been exercised by a real Calico build). At merge, a build with
  `WALLS_CONFIG=pipeline/walls_calico.json` should leave `index.json` as it is.

**Checked by the owner, 2026-12-08.** Approved on the review page at 11:34 for `ccc9c5f` ("approve, pending funk wallsfix") and at 11:39 for `c9cf7bd`, no note. Merged and deployed from main on that approval.
