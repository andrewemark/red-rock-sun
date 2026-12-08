---
title: Check our sun model against Red Rock Beta's exposure notes
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: checks
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Check our sun model against Red Rock Beta's exposure notes

## Why
Our sun model has few independent checks (the guidebook's "shady all day in winter" for Dark Shadows). Red Rock
Beta's hand-written, locally verified exposure notes cover every wall in the canyon month by month, and agreed with our
hours on all 8 walls in [the exploration](../ideas/redrockbeta.md). Turning that into a test catches regressions when
the model, walls or extents change.

## Done when
- [ ] `tests/check_rrb_exposure.py` maps each wall's RRB `exposure` pattern per month (mostly-shade, morning-sun,
      midday-sun, all-day-sun…) to an expected band of our hours and sun-end time (e.g. mostly-shade = ≤1.5 h;
      morning-sun = sun from sunrise, shade by 12:00–15:00) on the 15th of Oct–Apr, and reports pass/fail per wall.
- [ ] It passes for all 8 walls today, or each failure is explained in the log (Mescalito East's mid-morning window).
- [ ] Listed in CLAUDE.md "Validating changes" and in the checks section of `web/how-it-works.html`.

## Notes
- Numbers from the exploration: docs/ideas/redrockbeta.md, "Their shade feature". Scratch logic was: decode
  `hz`, normals and `pz` from `web/walls/<id>.json`, sun from pvlib, lit = above skyline and facing the sun.
- Reads the cached bundle (`data/rrb/`, gitignored), so skip cleanly when it's missing.

## Work log
