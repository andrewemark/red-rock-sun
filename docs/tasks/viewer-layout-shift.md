---
title: Stop page elements shifting when sliders move and buttons are clicked
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: check
---
# Stop page elements shifting when sliders move and buttons are clicked

## Why
Moving the date or time slider, or clicking a button, makes parts of the page jump: text and numbers change
length, blocks appear or change height, and what sits below them moves. The thing being watched (the wall, a
number) shifts under the finger or the eye, which makes the page feel unfinished and makes it harder to compare one
moment with the next. Reported by the user on 2026-12-08; which elements move has not been listed yet.

## Done when
- [ ] The elements that move are listed in the work log, per page (canyon map, a wall page, a front-view page), at
      phone width (375 px) and desktop, for: dragging each slider, each button and toggle, opening each
      "more info" note, and a wall's data finishing loading.
- [ ] Dragging either slider across its whole range moves nothing on the page except what is meant to change
      (the picture, the numbers' digits, the chart's marker). Numbers that change length do not push their
      neighbours (fixed-width digits or reserved width).
- [ ] Clicking a button or toggle changes its own state without moving the controls beside it or the content
      below, unless it opens something, and then only what is below the opened block moves.
- [ ] Space for the wall picture, chart and calendar is reserved before the data arrives, so loading does not
      push the page down.
- [ ] Checked on a phone-sized screen and desktop on the canyon map, `/dark-shadows` and one other wall; no
      console errors. Checks from CLAUDE.md "Validating changes" pass.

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
