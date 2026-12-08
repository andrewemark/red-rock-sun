---
title: Static mock of the Ginger Buttress page: the wall from the front with sun and route lines
status: done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: explore         # build | explore (questions answered and findings written; ships no site changes)
initiative: one-area-well       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
---
# Static mock of the Ginger Buttress page: the wall from the front with sun and route lines

## Why
The user wants one area that looks really good, and says they don't know exactly what that is yet. A picture to
react to is the cheapest way to find out, before any tool or viewer change is built around a guess.

## Done when
- [x] A static picture of Ginger Buttress from in front, with sun and shade for a chosen moment and route lines
      on it, made only from data we may publish.
- [x] The same view at several times of one day.
- [x] The user has looked at it and said what works and what doesn't; their reaction is written here and in the
      initiative.
- [x] Open questions answered: which viewpoint, our own render or a real photo for the main picture, how lines and
      pitch marks should look.

## Notes
- Findings: [docs/ideas/ginger-buttress-mock/](../ideas/ginger-buttress-mock/) (two images and the scratch script
  `mock.py`, run from the repo root with the camera position, target, field of view and size as arguments).

## Work log
### 2026-12-08
- Made on main in scratch space; only the two images and the script were copied into `docs/ideas/ginger-buttress-mock/`.
  Nothing in `web/` or `pipeline/` changed.
- View: a camera 560 m north-east of the buttress at 1560 m (in the air, level with the lower wall), looking at
  636075, 3997335 at 1670 m, 46° field of view. Each pixel is cast into the 1 m lidar. Tone is the 2024 aerial flight
  as grey; colour is sun or shade for the moment, from a shadow ray per pixel toward the sun (local and far terrain,
  same distances as the build). Dec 21 at 07:45, 09:00, 10:30, 12:30.
- Lines are rough, not traced: starts are Red Rock Beta's hand-set points; Unimpeachable Groping, Power Failure and
  The Life Aquatic follow the fall line; Ginger Cracks follows the edge where the two faces meet. Each stops at its
  rope length, and pitch marks are at Red Rock Beta's pitch lengths along the line. No photo topo was used.
- What it shows: the pale east face lit and the north-east face dark, as in morning photos. The east face is in
  shade by 12:30 on Dec 21.
- Not right yet: vertical rock is streaky (one lidar height per square metre is stretched down the face). Ginger
  Cracks drawn on the crest of the prow reads 75 % lit at 09:00, where the Juniper trial's strips beside the prow got
  0.1 h for the day: a few metres either side of the edge changes the answer, so this line has to be traced.
  Blade Runner is not drawn.
- User's reaction to the first version: looks really cool; Ginger Cracks' location is quite wrong; line 2 looks
  somewhat wrong; wants a more head-on view with Ginger Cracks more in front; and an idea: show more of the formation
  for perspective, with "slices" marking the faces the routes and numbers belong to (faces might overlap).
- Second version (`slices-mar20-*.jpg`, run with `SLICE=1`): camera 800 m out on a bearing of 40° at 1570 m, 32°
  field of view, Mar 20. The whole formation is drawn dim and the two faces (the trial's settings) in full colour
  with an outline each. Two flatter, more distant views (17° field of view) were tried and dropped: no skyline, and
  the streaks on vertical rock got worse.
- Lines: Ginger Cracks now goes through Blade Runner's hand-set start (Red Rock Beta: Blade Runner begins where
  Ginger Cracks' pitch 5 ends; the edge-follower passed 17 m from it) and on up the fall line to its rope length
  (1531 to 1799 m). Lengths are measured on the smoothed line; the first version's lines stopped short because the
  zigzag inflated them. Still not traced, and the user's "quite wrong" is not resolved: where the line runs relative
  to the prow has to come from a registered photo or from the user.
- Third version (`slices-traced-gc-mar20-0930.jpg`): route 1 is Ginger Cracks cast from the registered photo
  (run with `GCLINE=<json of x, y, elevation points>`); routes 2–4 are still fall lines. `photo-viewpoint-…jpg` is
  the mock from the photo's camera with a lifted, re-aimed camera and is not a fair comparison with the photo.
- User's reactions so far: the look works; each face should get its own viewpoint (initiative Decisions); the
  untraced lines look wrong. Open: which viewpoint per face, and whether the main picture is our render or a photo.
- **Review notes (finished 2026-12-08).** The mock did its job: the user settled the look through it (front view,
  faces from routes, one view per face, tight framing) and it was then built into the site
  ([wall-front-view](wall-front-view.md)). The two unticked questions were answered in use: viewpoint = in front of
  each face; main picture = our own render (a registered photo as the picture was not tried).
