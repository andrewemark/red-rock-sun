---
title: Clear-sky sun strength on the rock (W/m²)
status: done
priority: 1
depends: []
area: sun-model
created: 2026-12-08
done: 2026-12-08
waiting:
---
# Clear-sky sun strength on the rock (W/m²)

## Why
Share-lit jumps when the sun clears the skyline even when the sun is weak; climbers feel strength, not geometry.

## Done when
- [x] Face coloured by W/m², day chart in W/m² (direct over sky + reflected, share lit dashed), kWh/m² per route, "Sun energy" view.
- [x] Browser clear-sky within 2 W/m² of pvlib (`tests/check_sun.py`); browser and pipeline daily energy agree (Dark Shadows Jun 21: 4.7 kWh/m²).
- [x] Deployed; method on `web/how-it-works.html`.

## Notes
-

## Work log
### 2026-12-08
- Built and deployed in one session before this task system existed; full record in [the 2026-12-08 log](../implementation-log/2026-12-08.md). Commit `bb11cb3`.
