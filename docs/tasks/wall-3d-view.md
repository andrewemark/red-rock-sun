---
title: A 3D view of a wall you can turn, with its sun and shade
status: done        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done: 2026-12-10
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-10            # date the user approved the finished work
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
Scope set by the owner on 2026-12-10: offer it on the site now as a switch, downloading nothing until the switch
is used ("any reason not not offer this as a toggle option in the site now? ... wouldn't want to download it unless
the toggle is hit", then "Yes, start it" to a beta toggle). What is left for later is in `wall-3d-out-of-beta`.
- [x] Decided with the owner which product comes first: the view on the site, as a beta switch on the wall picture.
- [x] The wall's sun and shade read at a glance: the site's own wall colours, a dark outline, the other rock greyed
      (owner on the prototype: "looking a lot beter", "really awesome"). A real phone is the owner's check below.
- [x] The open questions in Notes are each answered in the work log (2026-12-10, "Open questions").
- [x] The view exists for every built face, made by the build (`<id>.3d.json`, 14 faces), and the wall's sun matches
      the flat view's for the same moment (it is the same per-cell result: 98 %, 46 %, 85 % on the three walls checked).
- [x] A wall page opens in 3D (owner, at the merge: "lets actually default to 3d"); "Flat" or `3d=0` gives the flat picture. The
      front page, the maps and a wall page opened with `3d=0` download nothing of it (network list checked).
- [x] It works at phone width in the preview pane (drag turns it, the page does not get wider, the figure leaves room
      to scroll). Speed and touch on a real phone: not verified, the owner's check.
- [x] README data format and addresses, `web/how-it-works.html` and CLAUDE.md are updated; the page says nothing
      about where positions come from.
- [x] Checks from CLAUDE.md "Validating changes" pass; every existing wall file came out byte-identical.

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
About 3 minutes, best on your phone. The branch's site runs at http://localhost:8002 (started from this task's worktree).
1. [Ginger Buttress east](http://localhost:8002/juniper/ginger-buttress-east?date=2026-06-21&time=11:30): the
   wall opens as a 3D model, with a "Flat | 3D beta" switch on its top left corner, "3D" filled in.
2. The model shows 98 % in sun, with its three routes and pitch marks. Drag to
   turn it, use + and − (or pinch) to zoom, ⟲ to go back. Move the time slider: the shade moves on the wall and the rock.
3. [Dark Shadows at 4 pm, opened in 3D](http://localhost:8002/pine-creek/dark-shadows?date=2026-06-21&time=16:00&3d=1):
   46 % in sun, the shade line across the wall obvious. Try "Hours of sun" and "Sun energy": the wall recolours.
4. [Brownstone Wall in 3D](http://localhost:8002/juniper/brownstone-wall?date=2026-10-15&time=13:30&3d=1) on the phone:
   the whole wall is in the picture, it turns smoothly under one finger, and you can still scroll the page by
   dragging above or below the picture.
5. Press "Flat": back to the usual picture.

Evidence
- ![Ginger Buttress east in 3D](checks/wall-3d-view/ginger-buttress-east.jpg)
- ![Brownstone at phone width](checks/wall-3d-view/brownstone-phone.jpg)
- ![Dark Shadows at phone width](checks/wall-3d-view/dark-shadows-phone.jpg)
- ![Running Man Wall at phone width](checks/wall-3d-view/running-man-phone.jpg)
- Network list: one `wall3d.js` and one `.3d.json` on a wall page; neither on the front page, a map, or a wall page opened with `3d=0`.
- The 3D files: 14, 6.7 MB in all, 280 to 760 KB each (120 to 420 KB compressed). Every existing wall file byte-identical.
- `tests/check_sun.py` passes (max 1.53 W/m²); front page, `/calico-basin`, `/dark-shadows` and `#dark-shadows` load
  as before with no console errors.

Not checked: a real phone (speed, pinch, two-finger move), Safari with the new code, a slow connection.

Accepted by the owner along the way (2026-12-10): the look of the wall colours and routes on the prototype ("really
awesome"); the Safari freeze fixed ("Works now"); the plan to ship it as a beta switch that downloads on demand.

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
- **Built for the site** (branch `task/wall-3d-view`, worktree `../red_rock_sun-wall-3d-view`), on the owner's "Yes, start it".
  - `pipeline/build_walls.py` writes `<id>.3d.json` per face: the 1 m elevations to 120 m past the face's cells, and for
    faces made from their routes each route's line on the ground and its pitch marks (the same `sel["lines"]` the
    front view projects). So the 3D lines are the real lines: the prototype's snap-to-cell and smoothing are gone.
  - `web/wall3d.js` (new): the prototype's drawing as a script with `open/update/close`. Changes from the prototype:
    draws only when something changed (no running loop); a plain mouse wheel scrolls the page and ctrl/cmd + wheel or
    pinch zooms; + − ⟲ buttons; shadow map 2048 on touch devices; the first view is far enough for the wall's width
    across the view at the figure's shape, and is raised until 85 % of a sample of the wall is in sight (Brownstone
    at phone width started behind foreground rock before this).
  - `web/index.html`: a "3D beta" button on the wall picture; `d3open` loads `/wall3d.js` once and the wall's file;
    `cellCols` gives it the wall's colours for the mode in use, so "Hours of sun" and "Sun energy" work in 3D;
    `3d=1` in the address; the figure takes a 16:10 shape (4:5 on phones), at most 70 % of the screen's height.
  - Prototype files removed (`web/proto3d.html`, its two patches, `tools/proto3d_patch.py`, the `.vercelignore` line).
  - `web/how-it-works.html` ("What each view is built from", with details), README (layout, data format, addresses),
    CLAUDE.md (keep in sync, validation step 4).
  - Rebuilt every wall: all existing `web/walls/**` files byte-identical; 14 new `.3d.json`; `data/build_stats.json`
    changed (timings only). The merge can rebuild rather than hand-merge. Overviews not rebuilt (no wall changed).
  - The first rebuild in the worktree lacked `data/naip` and drew plain front views; linked `data/naip`, `photos`,
    `rrb` and `.venv` from the main checkout and rebuilt (as `docs/adding-an-area.md` says to).
  - The app's preview server (`viewer-branch`) served the main checkout, not this worktree, so the branch's site
    runs from `python3 scripts/serve.py 8002` started in the worktree.
- **Open questions, answered**
  - Which product first: the site view (owner). The same view already serves for checking extents.
  - Where it goes: a switch on the wall picture; the flat view stays the default; `3d=1` opens it directly.
  - Route lines: ground positions written by the build for faces made from their routes; routes with only `u` still
    show a 30 m stub (follow-up, after `world-anchored-routes`).
  - Flat layer or part of the model: flat layer, with the faint-when-hidden test. Good enough for a beta.
  - How much terrain: 120 m past the wall at 1 m, inside the 4 m square the page already has. 120 to 420 KB compressed.
  - Phone: untested on a real one; shadow map halved there. Follow-up.
  - Library: none; `wall3d.js` is one small file.
  - Same far skyline for the other rock: no; the page says its shading is for context. Follow-up.
  - Replace `front_view` or the plan view: not looked at; no reason to yet.
- **Review notes.** Look at: the button's place on the picture, the wording under the 3D view, and how it feels on
  a phone. Left as a new task: `wall-3d-out-of-beta`.
  **What this changes.** Answered: can the wall page offer a turnable 3D view without costing anyone who does not
  use it? Yes: 0 bytes until the switch, then one small script and 120 to 420 KB per wall. Makes unnecessary:
  nothing dropped, but checking a wall's extent no longer needs a separate tool, which shrinks `area-check-tool`.
  Makes worth doing next: `face-outline-control` (the holes are now visible to everyone) and
  `world-anchored-routes` (lines for routes that have only a start).
- **Owner on a phone** (over the local network, `http://192.168.0.179:8002`): "the phone 3d controls are AWESOME. but
  the slider is sooooo slow when you change it". So one finger turning the model is accepted on a phone; the slider is not.
- **Slider speed in 3D.** What a change of time cost in 3D beyond the flat page: a 3.3 MB upload (three numbers for
  each of the patch's 280,000 points), a shadow map drawn from 875,000 triangles (Dark Shadows), the hidden flat
  picture redrawn, and every route point's in-sight test repeated. Changed:
  - the wall's colours go up as a texture with one texel per cell (about 40 KB for Dark Shadows), looked up in the
    vertex shader; the per-step work in `Wall3D.update` fell from 1.3 ms to 0.11 ms on the desktop;
  - the shadow map is cast from every second point each way (about 220,000 triangles) and redrawn only when the sun
    has moved, not when only the colouring changed;
  - the routes layer is redrawn only when the camera or the figure's size changes;
  - `index.html` does not draw the flat picture while the 3D one covers it.
  Checked on the desktop: same pictures, 46 % and 9.3 h as before, modes and "Flat view" still work, no console
  errors. **Not measured on the phone**: the owner to retry. If it is still slow, what is left per step is the page's
  own work, the same as in the flat view (the view from above traces 160,000 cells), and the two draws of the model.
- Owner, after reloading on the phone: "fast enough for now. even the \"2d\" version is slow on the phone though." So
  the 3D slider is accepted for the beta, and the page's own slider cost is a task of its own: `slider-speed-on-phone`.
- Owner: "i want the flat vs 3d beta to be a kind of toggle. right now its not obvious". The single button (which read
  "3D beta" or "Flat view" depending on the state) is now a two-way switch, "Flat | 3D beta", on the picture's top
  left corner, both choices always shown and the one in use filled in the mark colour.
- Owner: "Yes, merge and deploy" (2026-12-10), after trying it on the phone and asking for the two-way switch.
- **3D by default** (owner, while the merge was starting: "hey lets actually default to 3d..."). This reverses the
  earlier "wouldn't want to download it unless the toggle is hit": every wall page now fetches `wall3d.js` and the
  wall's `.3d.json` (120 to 420 KB compressed) unless the address says `3d=0`. `3d=1` is no longer written; old
  links with it still open in 3D. The flat picture stays in sight until the model has arrived, and is what a
  device without WebGL2 gets. README, `web/how-it-works.html` and CLAUDE.md say so.
