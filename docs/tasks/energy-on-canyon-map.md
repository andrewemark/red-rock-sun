---
title: Show sun strength and daily energy on the canyon map
status: todo
priority: 2
depends: []
area: viewer
created: 2026-12-08
done:
waiting: 
---
# Show sun strength and daily energy on the canyon map

## Why
The landing map and its table still only show share of each wall in sun. Climbers comparing walls want the strength (W/m² now) and the day's energy (kWh/m²), which tell a baking south face from a grazed one.

## Done when
- [ ] Canyon map table has W/m² now and kWh/m² that day per wall (wall average, clear sky), next to the existing share and hours.
- [ ] Works on a phone without horizontal scroll; the explanation uses the dotted "* …" note style.
- [ ] `pipeline/build_overview.py` carries whatever per-wall data this needs; overview rebuilt.

## Notes
Options: precompute per-wall day curves of W/m² for the typical year in the overview (compact uint8), or load each wall's svf/hz lazily. Precompute is simpler and fast on phones.

## Work log
