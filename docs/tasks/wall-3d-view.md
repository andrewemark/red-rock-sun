---
title: A 3D view of a wall you can turn, with its sun and shade
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# A 3D view of a wall you can turn, with its sun and shade

## Why
A wall page shows the wall as a flat picture: the face unrolled, or one front view. That answers "is my route in
the sun at 2 pm", but not "what is shading it" or "where exactly is this wall on the mountain", and a flat
picture cannot be looked at from another side.

A throwaway prototype (2026-12-10, `/proto3d` locally) draws the wall and the mile round it as a model you can
orbit, zoom and move, with the sun for any date and time. The owner's reaction, the same day:
- "this is kind of awesome but i cant really tell the sun/shade situation on the wall from it" (the first
  colours; a second pass made the wall strong yellow in sun and deep blue in shade, not yet judged by the owner).
- "this is very awesome bc it also allows us to check the wall extents better". On Dark Shadows the outline
  shows holes inside the wall and a ragged top edge at a glance.
- Asked whether it should become a task: "yes, but it will require fleshing out".

So there are two possible products, and the task starts by choosing between them or ordering them:
1. **For us:** a tool to check a wall's extent (and later its route lines) against the rock, from any side.
2. **For climbers:** a second view on the wall page, beside the flat one.

## Done when
Fleshing out comes first; the build boxes are a draft until the first three are settled with the owner.
- [ ] Decided with the owner which product comes first (our checking tool, the site view, or both), and what the
      3D view has to make obvious that the flat view does not.
- [ ] Decided with the owner, on a phone and a laptop, how the wall's sun and shade are shown so they read at a
      glance, and how the wall's extent is marked (outline, tint, or a switch between them).
- [ ] The open questions in Notes are each answered in the work log, with a number or a picture where one exists.
- [ ] The view exists for every built face, made by the build (no hand-run step per wall), and its sun on the
      wall matches the flat view's for the same moment (same share of the wall in sun, to the percent).
- [ ] It is usable on a phone: smooth enough to turn, and turning it does not fight with scrolling the page.
- [ ] If it goes on the site: README data format, `web/how-it-works.html` and the deploy size are updated, and the
      page says nothing about where positions come from.
- [ ] Checks from CLAUDE.md "Validating changes" pass; existing wall files come out byte-identical unless the
      task deliberately changes them.

## Notes
**The prototype** (untracked on main when this was written; `proto3d*` is in `web/.vercelignore` so it cannot deploy):
- `web/proto3d.html`: one page, hand-written WebGL2, no library. `/proto3d?wall=pine-creek/dark-shadows&date=2026-06-21&time=16:00`
  with `scripts/serve.py`. Drag to orbit, wheel or pinch to zoom, shift-drag or two fingers to move, play button, north arrow.
- `tools/proto3d_patch.py <canyon>/<face>`: cuts a 1 m elevation patch round the wall from the lidar
  (Dark Shadows 609 x 459 m, 728 KB; Ginger Buttress east 307 x 345 m, 275 KB, as base64 JSON, uncompressed).
- How it draws: the 4 m plan grid (`.plan.json`, 1600 m square) as a surface, with the 1 m patch set into it. The
  wall's cells are coloured from the wall file's per-cell skyline (`litCells`, the same test as the site, which
  sees ridges about 21 km away). The other rock is shaded by a shadow map drawn from the sun's direction, which
  only knows the 1600 m square, plus the plan's one far-horizon check for the whole scene.

**Seen in the prototype**
- Narrow canyons: from low and far out, the ridge opposite hides the wall (Dark Shadows). The camera lifts over
  rock it backs into, but the useful viewpoints are from above.
- The wall's shade and the terrain's shadow can disagree by a metre or two at the wall's edge (two methods).
- A thin seam where the 1 m patch meets the 4 m grid.
- A height grid cannot hold overhangs or truly vertical rock: steep faces are stretched triangles.
- Not tested: a phone, two-finger gestures, frame rate (one desktop measurement, 32 ms a frame, was taken in a
  preview pane that may throttle drawing, so it proves nothing).

**Open questions**
- Which product first (see Why)? If the checking tool, should it also show route lines and the face's `view`
  camera, and live in `tools/` rather than `web/`?
- Where on the wall page does it go: a switch on the face figure, a section of its own, or a separate address?
  The flat view should stay the default for "is my route in sun" unless the owner says otherwise.
- Route lines and pitch marks in 3D: the wall file holds a line only in the front view's pixels (`vl`), not on the
  ground, so the prototype has to snap it to 2 m cells and smooth it (see the work log). The build should write
  each line's ground position instead. Is that `world-anchored-routes`, and does this task wait for it?
- Routes as a flat layer over the model (now) or as part of it (lines hidden properly by rock, at more code)?
- How much terrain, at what spacing? Patch size and download per wall (binary or compressed instead of base64),
  and whether the patch is loaded only when the 3D view is opened.
- Phone: frame rate with about 280,000 points in the patch plus 160,000 in the square, shadow map size (4096
  now), and how a one-finger drag is told from a page scroll.
- Hand-written WebGL (about 150 lines now, no dependency) or a library (three.js, about 150 KB)?
- Should the surrounding rock's shadows use the same far skyline as the wall, so the two never disagree, or is
  "context only" enough if the page says so?
- Could the same model replace the pictures made by `front_view` in the build, or the "From above" plan?
- Wall extents: the holes and ragged edges the outline shows are a finding for `face-outline-control` and
  `wall-outline-from-photos`, not something this task fixes.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log

### 2026-12-10
- Task written on main after the prototype session. Nothing here is built for the site yet; the prototype files
  are listed in Notes. Priority 3 is a placeholder for the coordinator to set.
- Prototype, later the same day (owner: "render the route lines in the demo too. and make the gradients look better
  like on the original"): the wall now uses the site's colours per cell (grazing orange to direct yellow by W/m² on
  the rock, dark to mid blue in shade, `eRock` with `clearSky` and `svf`), and routes are drawn on a 2D layer over
  the model: lines with a `vl` are taken through the front view's pixel-to-cell table, routes with only `u` get the
  30 m of rock above their start. Parts hidden by rock are drawn faint (a walk over the height grid toward the
  camera). Seen on Ginger Buttress east (3 routes with pitch marks) and Dark Shadows (5 short stubs).
- Route lines were jagged (owner: "the unimpechable line is super jjagged"). Cause: each `vl` point is mapped to the
  nearest 2 m wall cell through the front view's pixel-to-cell table, so a dense traced line steps from cell to
  cell. Prototype fix: drop repeated cells, average each point with two neighbours either side, three passes, ends
  fixed; pitch marks moved to the nearest point of the smoothed line. This is cosmetic: it can move the line a
  metre or so from where it was traced and would round off a real sharp traverse. The proper fix is ground
  positions from the build.
- Owner after the colours, routes and smoothing: "looking a lot beter", then "really awesome". So the second box's
  starting point is the prototype as it stands: the site's wall colours, a dark outline, the other rock greyed and
  dimmed. Still to judge on a phone.
- Why the wall and the rock round it are shaded differently (owner asked): not detail but reach. The wall uses the
  pre-computed skyline per cell, which sees ridges about 21 km away and is what the site reports; the other rock is
  shaded live from the 1600 m square only. Where they disagree the wall is right.
- Dark Shadows' five routes have only `u` in the wall file, so they show as 30 m stubs at the base, three of them
  overlapping. Hidden-line test (a walk over the height grid toward the camera) is approximate and can misjudge on
  very steep rock seen side-on.
- State: `web/proto3d.html`, `tools/proto3d_patch.py`, the two `web/proto3d-*.json` patches, the `proto3d*` line in
  `web/.vercelignore` and this file are all uncommitted on main. Checked only in the desktop preview pane.
- Safari (owner: "there are problems in safari where the slider and maybe page stops responding"). Likely cause,
  found by reading the code, not by running Safari: the page rewrote its address on every slider step, Safari throws
  after 100 `history.replaceState` calls in 10 seconds, and that exception ended the drawing loop, so nothing
  redrew afterwards. Changed: the address is written 0.4 s after the slider stops, inside a try; the loop asks for
  its next frame before drawing and catches errors; the legend is rebuilt only when the wall changes. Checked in
  the Chromium pane (150 slider steps, no errors, address updated once). **Not verified in Safari**: the owner to
  retry; if it still freezes, look at the 4096 shadow map and the 840,000-number colour upload per step next.
- Committed on main with the board refreshed, so a task session's worktree has the prototype.
- Safari: the owner reloaded and reported "Works now". So the freeze was the address rewrite ending the drawing loop; the shadow map and colour upload are not suspects.
