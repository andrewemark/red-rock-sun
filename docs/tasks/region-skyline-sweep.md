---
title: Compute skylines for the whole region in one pass
status: todo
priority: 5
depends: []
area: pipeline
initiative: red-rock-wide
created: 2026-12-08
done:
waiting: 
---
# Compute skylines for the whole region in one pass

## Why
Skylines are computed per wall point by ray-marching (about 5 s per large wall). Hundreds of walls would be an overnight job; a horizon-sweep algorithm over the whole DEM would make adding walls nearly free.

## Done when
- [ ] A region-wide skyline grid matches the per-point skylines within 0.4° on the existing walls, and build time per wall drops a lot.

## Notes
README next step 3.
- Part of [red-rock-wide](initiatives/red-rock-wide.md) since 2026-12-08, as a later step: worth doing when the number of walls makes builds slow, not before.

## Work log
