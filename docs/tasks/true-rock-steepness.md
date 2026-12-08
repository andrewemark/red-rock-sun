---
title: Get rock steepness right (lidar makes cliffs look too gentle)
status: todo
priority: 2
depends: []
area: sun-model
created: 2026-12-08
done:
waiting:
---
# Get rock steepness right (lidar makes cliffs look too gentle)

## Why
How steep the rock is decides how much high sun reaches it. Airborne lidar looks down, so near-vertical cliffs come
out too gentle, and the site then lets high summer sun onto north faces too easily. This is the biggest known
error in what the site tells climbers. On a north face in summer the "as measured" numbers may be close to double
the real sun:

| Wall (faces) | Jun 21, as measured → vertical | Dec 21 |
| --- | --- | --- |
| Dark Shadows (NNE) | 9.3 h → 5.0 h | 0.1 → 0.1 |
| Challenger (N) | 8.2 h → 4.2 h | 0 → 0 |
| Magic Mountain North | 7.0 h → 4.1 h | 0.1 → 0.1 |
| Brass Wall (SE) | 8.4 h → 6.8 h | 6.5 → 6.3 |

The measured steepness looks like an artefact of the method, not the rock: every wall comes out alike (2026-12-08).

| Wall | median slope | 10th–90th percentile | share ≥ 80° |
| --- | --- | --- | --- |
| Dark Shadows | 67° | 53–78° | 5% |
| Brass Wall | 67° | 53–79° | 8% |
| Flight Path | 66° | 52–78° | 6% |
| Stick Gully | 65° | 51–77° | 5% |
| Mescalito East | 69° | 55–78° | 5% |
| Magic Mountain North | 69° | 52–79° | 8% |
| Straight Shooter | 66° | 52–76° | 2% |
| Challenger | 68° | 54–78° | 6% |

The viewer shows "as measured" since the steepness buttons were hidden (2026-12-08, user's call), and the How it
works page tells readers to treat midday summer sun on north faces as an upper limit. That is a stopgap.

## Done when
- [ ] The cause is pinned down: how much comes from the lidar itself (few returns on vertical rock, gridding to one
      height per square metre) and how much from our processing (Gaussian smoothing σ = 1 m before the gradient,
      2 m sampling). Numbers in the work log.
- [ ] Ground truth for at least two walls, including one north face in summer: time-stamped photos showing where sun
      and shade fall, published face angles, or a measurement on site. Compared with the model, as measured and steepened.
- [ ] A method chosen and built (see Notes), with sun hours before and after for every wall in the log.
- [ ] `web/how-it-works.html` updated: the lidar limit, the checks, and any numbers quoted there (Dark Shadows
      9.3 h on Jun 21, 4.7 kWh/m²); `CLAUDE.md` validation numbers updated.
- [ ] The decision on the hidden steepness control (bring back, drop, or replace) made with the user and recorded.

## Notes
Options, roughly cheapest first:
- **Less smoothing / better gradient:** steepness now comes from the gradient after Gaussian smoothing with
  σ = 1 m. Try σ = 0 or 0.5, or a larger-window plane fit that follows the face. Quick to test; may only help a bit.
- **Wall-scale angle:** height of a face divided by the horizontal setback between its base and top along the fall
  line. Captures "this wall is vertical overall" even when each square metre looks gentle; could set a floor on
  each point's steepness per wall.
- **Per-wall steepness from evidence:** a `steepness` field in `pipeline/walls.json` (measured, ≥ 80°, vertical,
  or an angle) set from guidebook descriptions or photos, instead of a user control.
- **Lidar point cloud instead of the gridded DEM:** airborne lidar does get some returns on steep faces from
  off-nadir pulses; fitting planes to the classified points (USGS EPT on AWS, PDAL) could recover true angles.
  Shares tooling with `trees-surface-model`.
- **Photogrammetry meshes** of the faces: the real fix, most work.

Ground truth ideas: climbers' time-stamped photos of a north face in summer (EXIF time + where the shadow line is);
standing at the base on a June morning; published angles. Overlaps with `calibrate-with-climbers`.

Context: 2026-12-08 log (steepness measured before hiding the control); the hidden control is `STEEP_UI` in
`web/index.html`; pipeline still builds `year80/90` and `svf80/90`.

## Work log
