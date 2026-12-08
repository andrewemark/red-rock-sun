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
