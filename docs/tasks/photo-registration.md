---
title: Register a photo of a wall to the lidar, so anything drawn on it lands on the rock
status: todo
priority: 1
depends: []
area: routes
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Register a photo of a wall to the lidar, so anything drawn on it lands on the rock

## Why
Route starts are placed today by scaling a photo's x against a lidar render with two shared features
(2026-12-07 log, "Place a route start from a photo topo"). That only gives distance along the wall, only for the start,
and only when the photo is taken nearly straight on. Wall outlines and topo lines both need the same thing: a point
drawn on a photo turned into a point on the rock. Solving the photo's camera does that for every pixel at once.

## Done when
- [ ] `tools/route_match/register.py` takes a photo and 6+ control points (photo pixel ↔ a point on the lidar, picked
      on a `persp.py`/`drape.py` render), solves the camera (position, direction, focal length, one lens-distortion
      term) and saves it to `pipeline/photos/<photo-id>.json`.
- [ ] It reports the error: pixels per control point, and metres on the rock for 2+ check points left out of the solve.
- [ ] Given pixel points or a polyline on the photo, it returns the points on the rock (cast each pixel's ray into the
      1 m lidar) as lon/lat/elevation and face `u`/`v`.
- [ ] It writes a check image: the lidar's wall cells and `u` ticks drawn over the photo, so a bad solve is obvious.
- [ ] Tried on photos of 2 walls: check points within ~5 m, and Birdland and Community Pillar starts come out inside
      their ±15 m error bars.

## Notes
- Solve with `scipy.optimize.least_squares` (6 pose + focal + k1); initial guess from the lidar: camera on the ground
  in front of the wall, looking at the control points' centroid. Phone and guidebook photos have unknown focal length.
- Good control points: summit notches, gully tops and bottoms, buttress edges against the sky, big boulders; spread
  them across the frame and in depth. Varnish streaks show on the draped render.
- Control points can be picked by hand, by Claude looking at both images, or in the trace tool
  ([photo-trace-tool](photo-trace-tool.md)); the JSON format is the contract.
- Photos themselves (guidebook scans, web photos) stay out of git and out of the deploy: `data/photos/`, gitignored.
  `pipeline/photos/<id>.json` keeps only the source (book/page or URL), licence note, control points and camera.

- Photos to register first (Juniper trial, [findings](../ideas/juniper-trial.md); index `pipeline/photos/trip-reports.json`, images in
  `data/photos/trip-reports/`, not in git): the whole right half of Brownstone Wall with skyline
  (`juniper/armatron-nightcrawler/003`), and the whole east side of Ginger Buttress (`pine-creek/red-rocks-2018/007`,
  `009`). Reading topos by eye left The Nightcrawler and Olive Oil at ±25–30 m:
  [juniper-photo-verify](juniper-photo-verify.md) waits on this task.

## Work log
