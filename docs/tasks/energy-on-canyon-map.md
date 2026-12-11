---
title: Show sun strength on the canyon map
status: todo
priority: 2
depends: []
area: viewer
created: 2026-12-08
done:
waiting: 
---
# Show sun strength on the canyon map

## Why
The canyon map and its table show only the share of each wall in sun. Climbers comparing walls want the strength too, which
tells a wall in full sun from one in grazing sun.

## Done when
- [ ] The canyon map's table has each wall's sun strength at the chosen time (wall average, clear sky), next to the share and hours:
      0 to 10, or W/m² when the units switch is on W/m², as on a wall page.
- [ ] No daily energy (kWh/m²) and no explanatory paragraph: the column heading carries it (CLAUDE.md, "Words on the site").
- [ ] Works on a phone without horizontal scroll.
- [ ] `pipeline/build_overview.py` carries whatever per-wall data this needs; overview rebuilt.

## Notes
- Each wall file now has `yearE` (wall-average W/m² for every 10 minutes of the typical year, from `year_strength()` in
  `build_walls.py`). Copying it into `overview.json` beside `year` gives the map what it needs with no new computation.
- The canyon map has no units switch of its own; the choice is in `localStorage` (`units`), set on a wall page.

## Work log
### 2026-12-11
- Rewritten after [sun-strength-scale](sun-strength-scale.md): the owner took kWh/m² off the site and made strength a 0 to 10 number.
  Was "Show sun strength and daily energy on the canyon map", with W/m² and kWh/m² columns and a "* …" note.
