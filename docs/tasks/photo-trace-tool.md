---
title: Local tool to match a photo to the lidar and draw outlines and topo lines on it
status: todo
priority: 2
depends: [photo-registration]
area: routes
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Local tool to match a photo to the lidar and draw outlines and topo lines on it

## Why
Registering photos and drawing many routes by typing pixel coordinates is slow. A page where you click matching points
on the photo and on the lidar render, then draw a wall outline or a route line on the photo and immediately see it on
the lidar, makes placing 20 routes an afternoon instead of a week.

## Done when
- [ ] `/tools/trace` served by `scripts/serve.py` only (not deployed): load a photo from `data/photos/` and a wall's
      draped lidar render side by side.
- [ ] Click pairs of matching points; the camera is solved (by `register.py`) and the error shown per point.
- [ ] Draw on the photo: a wall outline (polygon), a route line (traced or approximate, with a width), a start point;
      each shows projected onto the lidar render and as face `u`/`v`.
- [ ] Saves to `pipeline/photos/<id>.json` and writes routes/outlines into `walls.json` in the format of
      [route-topo-lines](route-topo-lines.md) and [wall-outline-from-photos](wall-outline-from-photos.md).
- [ ] Used to place at least one route end to end; the work log says how long it took.

## Notes
- Keep it a single HTML file plus a small JSON endpoint in `serve.py` that calls `register.py`; no build step.
- Must not ship: check `vercel.json`/`.vercelignore` keep `/tools/` and `data/photos/` off the site.

## Work log
