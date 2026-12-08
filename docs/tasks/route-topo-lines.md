---
title: Routes as topo lines on the wall, traced or broad-brush, with sun numbers for the whole route
status: todo
priority: 2
depends: [world-anchored-routes]
area: routes
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Routes as topo lines on the wall, traced or broad-brush, with sun numbers for the whole route

## Why
A route is a single start point today, and its sun numbers come from a box 7 m wide and 30 m tall above that start
(`prepRoutes()` in index.html): roughly the first pitch. A 7-pitch route like Community Pillar can be in sun up high
and shade at the base. Climbers also want to see where the route goes. Most routes will only ever have a rough
location ("up the left side of the buttress"), so the format has to say how well each line is known.

## Done when
- [ ] A route in `walls.json` can have a `line`: points on the rock (lon/lat/elevation), with `fit: "traced"` (follows
      the topo, ±5 m) or `fit: "approx"` (general area) and a `width` in metres (default ~6 m traced, ~20 m approx).
      Optional pitch breaks. Routes with only a start keep working.
- [ ] `build_walls.py` turns the line into face coordinates and the cells within `width` of it; the viewer's route sun
      hours, lit share and energy use those cells.
- [ ] The face figure draws traced lines as a solid line with pitch ticks and approximate ones as a soft band the
      width of their uncertainty, so nobody mistakes a broad-brush line for a topo. Readable on a phone.
- [ ] Dark Shadows, Birdland and Community Pillar have lines; the work log compares their numbers from the line with
      the old start box.
- [ ] README "web/walls/<id>.json", `loadWall()` and `web/how-it-works.html` (what a route's numbers average over, what
      the two line styles mean) updated. Walls and overview rebuilt.

## Notes
- How accurate is accurate enough: on a flat stretch of face, sun timing changes little over 15–20 m, so a broad band
  gives the same answer as a traced line. It breaks down at corners and aretes (one side lit, the other not) and near
  the edge of a shadow cast by a buttress. Where a line runs up a corner, trace it or note it in `src`.
- Per-pitch numbers ("sunny for pitches 1–3 by 10 am") are a follow-up once pitch breaks exist.
- Lines come from registered photos ([photo-registration](photo-registration.md)); until then they can be typed in
  face `u`/`v` from a `persp.py` render.

- From the Red Rock Beta exploration ([findings](../ideas/redrockbeta.md), "How much route position matters", 2026-12-08), recommendations to
  weigh when this task starts:
  - Scoring a route on its first 30 m instead of its whole length is off by 0.4–1.0 h of direct sun, as much as not
    placing it at all. Do the full-length scoring for the 7 placed routes first; Red Rock Beta has `totalM` for them.
  - Placement pays off from about ±20 m (0.3–0.5 h error against 0.6–1.3 h for the wall average); ±40 m gains a
    quarter to a third; ±80 m gains nothing. That argues for `approx` widths of 20–40 m, not wider.
  - Don't set `approx` starts by interpolating Red Rock Beta's left-to-right order (76 m off in the one test). Place
    by zone from its written descriptions and the lidar's big features.
  - Show an `approx` route's sun numbers as a range over its band (e.g. "3–5 h"). A wide range marks a route worth
    tracing from a photo.

- Juniper trial ([findings](../ideas/juniper-trial.md)): scoring the first 30 m instead of the full line is off by up to 2.7 h there (Crimson Chrysalis,
  Mar 20). Topos good enough to trace a line from exist for Ginger Cracks, Crimson Chrysalis and The Original Route
  (index: `pipeline/photos/trip-reports.json`). Showing traced lines waits on
  [topo-photo-permission](topo-photo-permission.md).

- 2026-12-08: lines with `fit`, pitch marks and whole-route sun numbers were built for Ginger Buttress in
  [wall-front-view](wall-front-view.md) (`select_routes`, `drawView`). Still open here: lines for Dark Shadows,
  Birdland and Community Pillar, and the soft band for approximate lines on the older unrolled picture.

## Work log
