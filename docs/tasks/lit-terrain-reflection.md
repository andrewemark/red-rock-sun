---
title: Reflected light only from terrain in view that is lit
status: todo
priority: 2
depends: []
area: sun-model
created: 2026-12-08
done:
waiting: 
---
# Reflected light only from terrain in view that is lit

## Why
Reflected light treats everything a spot sees that isn't sky as sunlit ground (`0.25 · GHI · (1 − F)`). In deep canyons that overstates light on shaded rock (Dark Shadows midday June: ~200 W/m² of sky + reflected, perhaps a third too much). The how-it-works page lists this as a limit.

## Done when
- [ ] Reflected light counts only terrain in view that is in sun at that moment (or a defensible approximation, e.g. per-direction lit fraction of the terrain below each point's skyline).
- [ ] Dark Shadows midday June sky + reflected drops to a plausible value; numbers before and after recorded in the work log.
- [ ] Browser and pipeline (`day_energy`) use the same formula; `web/how-it-works.html` limits and sun-strength details updated.

## Notes
Cheap option: per point and per azimuth bin, store the terrain cells under the skyline ray as one 'view' sample and test whether that terrain is lit. The plan-view shadow code already ray-marches the 4 m DEM.

## Work log
