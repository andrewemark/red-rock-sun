---
title: Define each wall's extent with an outline traced from photos
status: todo
priority: 2
depends: [photo-registration, world-anchored-routes]
area: pipeline
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Define each wall's extent with an outline traced from photos

## Why
A wall is whatever steep rock facing one way lies within a circle and strip around one OpenBeta point (`radius`,
`depth`, `height`, `aspect_tol` in `walls.json`). That picks up rock climbers don't count as the wall, misses parts
that face another way, and is tuned by trial and error per wall. The wall's sun numbers are an average over those
cells, so the extent matters as much as the sun model.

## Done when
- [ ] A wall in `walls.json` can carry an `outline`: a polygon on the rock (lon/lat/elevation points), traced on one or
      more registered photos. The wall's cells are the steep lidar cells inside it; walls without one keep today's
      selection.
- [ ] Outlines from two photos of the same wall can be combined (union), for walls no single photo shows whole.
- [ ] At least 3 walls have outlines (Dark Shadows, Brass Wall, and one more), each checked by drawing the selected
      cells back over the photo it came from and on `data/overview.png`.
- [ ] Before/after numbers in the work log (cells, face size, sun hours Jun 21 / Dec 21, kWh) and Dark Shadows still
      matches the guidebook (shady all day in winter).
- [ ] `web/how-it-works.html` says how wall extents are chosen now. Walls and overview rebuilt.

## Notes
- An outline drawn on a photo only covers rock the camera sees. Clip with the existing slope/aspect tests so a
  polygon edge that crosses a gully doesn't pull in the gully floor.
- The face layout (`u` axis from the dominant aspect) should come from the outlined cells, not just the rock within
  40 m of the anchor.
- Sources: guidebook photos from the user (see [wall-photos-from-user](wall-photos-from-user.md)), theCrag area photos,
  climbers' published photos. Credit in the wall's `src`; don't name individual topo authors.

- Extents to check when outlining ([findings](../ideas/redrockbeta.md), "Coverage"): our Brass Wall selection takes in the upper tier that Red Rock
  Beta lists as Out of Control Area, and Flight Path and Stick Gully overlap at The Hog Wart.

- [face-outline-control](face-outline-control.md) (from the Juniper trial) adds the `outline` field and several faces
  per area; this task then supplies outlines traced on registered photos. The user found in a preview (2026-12-08)
  that hand-set selections don't capture a wall's whole scope, so outlines matter for every published wall.

## Work log
