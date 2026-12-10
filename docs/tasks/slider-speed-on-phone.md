---
title: Make the time slider fast on a phone
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Make the time slider fast on a phone

## Why
Dragging the time slider on a wall page is slow on a phone. The owner, 2026-12-10, after the 3D view's own slider
cost was cut: "fast enough for now. even the \"2d\" version is slow on the phone though. we need to bank a performance
optimization task". The slider is the main control of the page and a phone at the crag is where it is used, so a
laggy slider makes the whole site feel heavy.

## Done when
- [ ] Measured on a real phone (the owner's, and a slower one if there is one): milliseconds per slider step on a
      big wall (Dark Shadows, 10,610 cells) and a small one, split by part, before any change. Numbers in the log.
- [ ] A target agreed with the owner from those numbers (a first guess: the wall picture and the big number follow
      the finger with no visible lag; the rest may catch up a moment later).
- [ ] The slider meets the target on that phone on Dark Shadows, flat and 3D, with the same numbers on screen as
      before (share in sun, W/m², route rows) for three moments checked before and after.
- [ ] Nothing the page shows is stale once the finger stops: every picture and number matches the chosen time.
- [ ] `web/how-it-works.html` updated if any calculation or its resolution changed; README if a file format changed.
- [ ] Checks from CLAUDE.md "Validating changes" pass.

## Notes
What one slider step does today (`update()` in `web/index.html`), all of it on every step, none of it measured on a
phone yet. These are candidates, to be ranked by the measurement, not conclusions:
- `litCells` and `eRock` over every cell: small.
- `drawFace` / `drawView`: every pixel of the wall picture (up to 478 x 600 for a front view), then a canvas draw.
- `drawPlan` ("From above"): every one of 160,000 cells walks toward the sun, up to 500 steps each. Likely the
  largest part, and it is usually off screen while the slider is in use.
- `drawYear` and `drawDay`: redrawn although only the time marker moves.
- `drawSlider`, and the route table rebuilt as HTML (`rbody.innerHTML`) on every step.
- In 3D (`web/wall3d.js`): two draws of the model, the first for the shadow map. Already cut once (task `wall-3d-view`).

Ways to try, cheapest first:
- Draw only what is on screen now; redraw the rest when it scrolls into view or when the slider stops.
- While the finger is down, update the wall picture and the numbers; do the view from above, the charts and the
  table when it lifts or after a short pause.
- Keep the year and day charts as images and move only the marker.
- The view from above at half resolution while dragging, or its shadows on the graphics card (the 3D view's
  shadow map already does this).
- Typed arrays and fewer allocations in the per-pixel loops (`mix` makes a new array per pixel).

How to measure on the phone: Safari's Web Inspector over a cable, or a `?perf=1` switch that times each part of
`update()` and shows the numbers on the page.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
