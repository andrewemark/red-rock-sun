---
title: Year calendar can show energy, not just share lit
status: todo
priority: 3
depends: []
area: viewer
created: 2026-12-08
done:
waiting: 
---
# Year calendar can show energy, not just share lit

## Why
The year calendar colours by share of the wall lit. With sun strength available, an energy view (W/m² per slot or kWh/m² per day) shows the seasons that actually bake a wall.

## Done when
- [ ] The year calendar follows the face colouring mode: share lit, hours or energy, with a legend.
- [ ] Data size impact measured and acceptable (year maps are 365 × 144 per steepness setting).

## Notes
Needs `irr`, `irr80`, `irr90` year maps from `pipeline/build_walls.py` (uint8, e.g. W/m² / 4), or compute per day on demand in a worker.

## Work log
