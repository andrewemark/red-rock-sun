---
title: One compact index of every wall and route, for sorting and filtering across canyons
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: [canyon-data-model]   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# One compact index of every wall and route, for sorting and filtering across canyons

## Why
The goal is to find walls and routes that suit a day's sun across every canyon, or within one or a few
([red-rock-wide](initiatives/red-rock-wide.md)). The wall list can't do that from today's data: the canyon map
loads each wall's full year (three 365 × 144 maps, about 220 KB per wall, 2.5 MB for 8 walls). At 200 walls that is
about 45 MB. Sorting and filtering need one small file with a row per wall and per route.

## Done when
- [ ] The build writes one index for all canyons (for example `web/walls/red-rock.json`): a row per face and a row
      per route, each with its ids (canyon, area, face, route), name, position, facing, height, status
      ([verification-standard](verification-standard.md)), grade for routes, approach time where known, and a sun
      signature: share lit by week of the year and half-hour of the day, and energy per week.
- [ ] A row is about 2–3 KB before compression, and the file for a made-up 200 walls and 300 routes loads and
      filters without a visible pause on a phone.
- [ ] The signature gives the same answers as the full data: for the 8 Pine Creek walls on 12 dates, hours of sun
      within 0.3 h and the start and end of sun (25 % threshold) within 30 minutes. Differences are in the work log.
- [ ] A route's row comes from the route's own cells (its whole length where known), not its wall's average.
- [ ] The canyon map's wall list reads the index; the full per-wall data loads only when a wall is opened.
- [ ] The sun-pattern rule from [wall-sun-pattern-icons](wall-sun-pattern-icons.md) lives in one function that reads
      the signature, so the icons, sort and filters agree.
- [ ] README (the index's format), `web/how-it-works.html` (what the list's numbers are, and that they are a
      coarser summary of the wall page's) updated. "Validating changes" passes.

## Notes
- Canyon is a field on each row, so filtering to one or several canyons needs nothing special.
- Signature size: 52 weeks × 36 half-hours (5 am–11 pm) × 1 byte is 1.9 KB. Sun on rock changes slowly from week
  to week, so this should lose little; the third box checks it. If it fails near the equinoxes on north faces
  (where a week matters), use more weeks rather than a different shape.
- Later rows can carry more to sort on without changing the shape: number of long routes, grades, wind and
  temperature ([clouds-forecast](clouds-forecast.md)). Red Rock Beta has approach minutes per area
  ([rrb-route-import](rrb-route-import.md)).
- The W/m² formula stays the same in `day_energy()` and `eRock` (CLAUDE.md, "Keep in sync"); weekly energy in the
  index comes from `day_energy()`.
- [energy-on-canyon-map](energy-on-canyon-map.md) wants sun strength in the wall list (no daily energy: the site stopped showing kWh/m² on 2026-12-11, so check with the owner before the index carries weekly energy for display).

## Work log
