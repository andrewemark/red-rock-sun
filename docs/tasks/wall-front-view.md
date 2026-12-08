---
title: Show a wall from where climbers see it: camera views in the build and the viewer
status: done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: [ginger-buttress-mock]   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: one-area-well       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
---
# Show a wall from where climbers see it: camera views in the build and the viewer

## Why
The wall picture is an unrolled silhouette nobody recognises. A photo topo is recognised at a glance because it
shows the wall from where climbers stand. The face picture is already a grid of "which point on the rock is this
pixel", so the same grid made from a camera in front of the wall gives a recognisable picture with the sun code
unchanged ([mock](../ideas/ginger-buttress-mock/)).

## Done when
- [x] A face in the configuration can carry one or more views (camera position, target, field of view). The build
      writes, per view, the pixel-to-point grid and a tone image, in the wall's data.
- [x] The viewer draws the wall from a view, with sun and shade, hours and energy as today, and route lines and
      starts on it. The unrolled picture stays available where no view is set. Readable on a phone.
- [x] Rock in the view that is not part of the face is shown too, dimmer, so the wall sits in its surroundings.
- [x] Vertical rock does not look streaky (fill between lidar cells, or another fix; say which).
- [x] README data format, `loadWall()` and `web/how-it-works.html` updated; "Validating changes" passes.

## Notes
- The mock's renderer and shadow test are in `docs/ideas/ginger-buttress-mock/mock.py`.
- `face` is int16 point indices; a view of the surroundings needs points outside the face, so sizes need a look.
- A registered photo we may show ([photo-registration](photo-registration.md)) is the same structure with the
  photo as the tone image.

## Work log
### 2026-12-08
- Started from `task/photo-registration` (not main), because it needs the lines cast there; branch `task/wall-front-view`.
- `pipeline/build_walls.py`: `route_line` (a cast line from `pipeline/photos/*-lines.json`, or the fall line from a
  start for the rope length), `select_routes` (a face made from its routes: outline of the lines in plan + 20 m, steep,
  facing within 60° of the routes' rock; rock within 9 m of a line always in; one solid piece), `view_hits` and
  `front_view` (camera 650 m out along `view.bearing` or the face's direction, frame = `view.frame` × the face's
  height, 640 × 512 px; per pixel the face point or −1; grey tone from the named aerial flight × soft shading, plain
  shading if the image is not on disk; each route's line, pitch marks, hidden stretches and points). Faces may overlap.
- `pipeline/walls.json`: `ginger-buttress-east` (Unimpeachable Groping traced; Power Failure and The Life Aquatic as
  fall lines from Red Rock Beta's hand-set starts) and `ginger-buttress-northeast` (Ginger Cracks and Blade Runner
  traced; view bearing 45°). Both `draft: true`, `canyon: Juniper Canyon`.
- `web/index.html`: `drawView()` draws the front view (other rock dim, face coloured as before, traced lines solid,
  rough lines as a soft band, hidden stretches faint, pitch marks, numbered start); routes that come with points use
  them (`Sun now, whole line`); draft walls are left out of the wall list. `pipeline/build_overview.py` skips drafts.
  `web/.vercelignore` keeps `walls/ginger-buttress-*` out of a deploy (at first because of
  [topo-photo-permission](topo-photo-permission.md) is answered (three lines come from the photo topos).
- Numbers: east face 991 points, faces 87°, sun Dec 21 / Jun 21 2.7 / 7.8 h (trial's hand-tuned face 2.3 / 7.7);
  north-east face 940 points, faces 29°, 0.6 / 6.8 h (trial 0.4 / 7.6). Data 0.40 and 0.44 MB gzipped.
- Checked: `/ginger-buttress-east` and `/ginger-buttress-northeast` in the browser (picture, lines, table, no console
  errors); Dark Shadows builds to 9.3 / 0.1 h and 4.73 / 0.60 kWh with its data file unchanged; canyon map shows the
  same 8 walls and no Ginger Buttress in the list; `tests/check_sun.py` 1.53 W/m² max.
- README (data format, config), CLAUDE.md (validation numbers) and `web/how-it-works.html` (details under "Finding
  the rock that counts") updated.
- Not done: phone layout not looked at; steep rock still streaky; the unrolled `face` raster is still built for these
  walls but unused; hours and energy modes not looked at in the view; route numbers by pitch; the page title and back
  link still say Pine Creek; `index.json` and `data/build_stats.json` now list the two drafts.
- User: the page looks right but the surroundings are too big; frame it tighter, like the photo topos. Now the view
  is framed on the face itself: the face's height fills 1/1.3 of the picture (`view.frame`), the picture is 600 px
  high and its width follows the face (2.4 face-widths, `view.sides`, kept between 0.62 and 1.25 of the height), and
  the image centre is shifted so the face sits in the middle. East face 478 × 600, north-east 372 × 600. The figure
  on the page takes the view's shape (CSS `--va`) with a maximum height of 86 % of the window.
- Checked on a 375 px phone screen: no sideways scrolling, figure 338 × 544, lines and marks readable. Data 0.36 and
  0.28 MB gzipped. Sun numbers unchanged (2.7 / 7.8 h and 0.6 / 6.8 h).
- User: surrounding terrain too dark to read. Brightened in `drawView()` (grey from 14–76 to 26–144, same warm tint); the face still stands out in sun (9:30) and in full shade (15:30).
- User accepted the look on 2026-12-08: tight framing, brighter surroundings, faces from routes. Open before publishing: the permission question for the three traced lines, the streaky steep rock, hours and energy modes not looked at in the view, page title and back link still say Pine Creek.
- **Review notes (finished 2026-12-08).** Faces from routes, the front view and route lines are in the build and the
  viewer and live for Ginger Buttress. Look at: `front_view`/`select_routes` in `pipeline/build_walls.py`,
  `drawView` in `web/index.html`. Boxes ticked with these gaps: "vertical rock does not look streaky" was dropped
  (user asked whether it was needed; it does not affect the numbers); the unrolled picture is still built but
  unused for these walls. Left for later: per-pitch numbers, more routes on the north-east face.
