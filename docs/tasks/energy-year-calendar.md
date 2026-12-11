---
title: Year calendar can show energy, not just share lit
status: done
priority: 3
depends: []
area: viewer
created: 2026-12-08
done: 2026-12-11
waiting: 
---
# Year calendar can show energy, not just share lit

## Why
The year calendar colours by share of the wall lit. With sun strength available, an energy view (W/m² per slot or kWh/m² per day) shows the seasons that actually bake a wall.

## Done when
- [x] The year calendar shows sun strength per slot, with a legend. (Rewritten 2026-12-11: it does not follow the face colouring
      mode, and there is no kWh/m² per day: the owner took daily energy off the site and wanted the calendar as strength.)
- [x] Data size impact measured and acceptable: one map, `yearE`, 365 × 144 uint8, about 70 KB a wall, as measured only.

## Notes
Needs `irr`, `irr80`, `irr90` year maps from `pipeline/build_walls.py` (uint8, e.g. W/m² / 4), or compute per day on demand in a worker.

## Work log
### 2026-12-11
- Closed as overtaken: done inside [sun-strength-scale](sun-strength-scale.md) (merge `21d8b1c`, deployed the same day), where the
  record is. Built as one map (`yearE`, W/m² ÷ 5) from `year_strength()`; no maps for the hidden steepness settings.
**What this changes.** Question answered: nothing new. Makes unnecessary: nothing. Worth doing next: nothing.
