---
title: Show a wall from where climbers see it: camera views in the build and the viewer
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: [ginger-buttress-mock]   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: one-area-well       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Show a wall from where climbers see it: camera views in the build and the viewer

## Why
The wall picture is an unrolled silhouette nobody recognises. A photo topo is recognised at a glance because it
shows the wall from where climbers stand. The face picture is already a grid of "which point on the rock is this
pixel", so the same grid made from a camera in front of the wall gives a recognisable picture with the sun code
unchanged ([mock](../ideas/ginger-buttress-mock/)).

## Done when
- [ ] A face in the configuration can carry one or more views (camera position, target, field of view). The build
      writes, per view, the pixel-to-point grid and a tone image, in the wall's data.
- [ ] The viewer draws the wall from a view, with sun and shade, hours and energy as today, and route lines and
      starts on it. The unrolled picture stays available where no view is set. Readable on a phone.
- [ ] Rock in the view that is not part of the face is shown too, dimmer, so the wall sits in its surroundings.
- [ ] Vertical rock does not look streaky (fill between lidar cells, or another fix; say which).
- [ ] README data format, `loadWall()` and `web/how-it-works.html` updated; "Validating changes" passes.

## Notes
- The mock's renderer and shadow test are in `docs/ideas/ginger-buttress-mock/mock.py`.
- `face` is int16 point indices; a view of the surroundings needs points outside the face, so sizes need a look.
- A registered photo we may show ([photo-registration](photo-registration.md)) is the same structure with the
  photo as the tone image.

## Work log
