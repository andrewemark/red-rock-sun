---
title: Sun strength as 0 to 10, with W/m² behind a switch; drop kWh/m²
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# Sun strength as 0 to 10, with W/m² behind a switch; drop kWh/m²

## Why
The owner (2026-12-11): the kWh/m² on a wall page is not something a climber can act on, and W/m² and kWh/m² are too
technical. Hours of sun stay. Sun strength at a moment is still wanted, on a scale anyone can read, with the real
numbers one tap away for those who want them.

## Done when
- [x] No kWh/m² anywhere in the viewer; the "Sun energy" colour view is gone and an old `view=energy` address opens "Hours of sun".
- [x] Sun strength shows as a whole number 0 to 10 (10 = 1,000 W/m² or more) in the readout, the route table, the colour key and the day chart.
- [x] A switch under the route table shows W/m² instead, and the choice is remembered in the browser.
- [x] The year calendar shows strength in the wall picture's colours, with one key bar (0, 2, 10) under both. This needed one new
      map per wall from the pipeline (`yearE`); nothing else in the wall data changed. (Scope grew on 2026-12-11: first written as
      "the pipeline and the wall data are untouched".)
- [x] web/how-it-works.html, README and CLAUDE.md say what the site now shows.

## Notes
- Where 10 sits: the site's clear-sky formula (direct + sky x 0.5 + 0.25 x GHI x 0.5), every 10 minutes through 2027 at 36.12 N:
  rock square to the sun peaks at 1,160 W/m² (1,300 m) to 1,203 (1,900 m), late April; a vertical wall facing the sun peaks at
  941 to 975, mid December, and 800 to 860 in June and July. 10 = 1,000 keeps the score equal to the W/m² with two digits dropped;
  only rock tilted square to the sun passes it and reads 10. It is one constant, `STR10` in index.html.
- Affects two open tasks: `energy-on-canyon-map` and `energy-year-calendar` both propose showing daily energy. Not edited here.

## How to check
About 2 minutes. Written for the first merge; the owner then checked each later change in a local preview before it shipped
(work log, "after the merge"). All of it is live: use https://red-rock-sun.vercel.app in place of localhost:8002 below.

1. [Ginger Buttress East, Jun 21, 11:30, flat](http://localhost:8002/juniper/ginger-buttress-east?date=2026-06-21&time=11:30&3d=0): the readout says "Sun strength 7 of 10"; the colour switch has two choices, no "Sun energy".
2. Scroll to the route table: each route shows "strength 6", "7", "8" under its % and only hours in the last column. The chart below has a 0 to 10 scale and no kWh/m².
3. Press "W/m²" under the table: the readout says 701 W/m², the routes 590, 748, 783, the chart's scale is in W/m². Reload: it is still W/m².
4. [Dark Shadows, Jun 21, 11:30](http://localhost:8002/pine-creek/dark-shadows?date=2026-06-21&time=11:30): a north face in grazing sun reads strength 5 to 6 while 100 % lit.

- Checked in the browser at desktop width and at 375 px: no console errors, no sideways scroll on the phone width.
- `view=energy` in an address ends up as `view=hours`.
- Not checked: `tests/check_sun.py` and the pipeline builds were not run (neither sun code nor pipeline changed); no proof pictures saved to the repo; not looked at on a real phone.

## Work log
### 2026-12-11
- Plan: remove kWh/m² and the energy view from `web/index.html`, add `STR10`/`s10` and the `UW` switch (localStorage `units`), reword docs.
- `web/index.html`: removed `energy`, `rEnergy`, `EMAX`, the `mEnergy` button and the energy branches of `drawFace`, `drawView` and
  `cellCols` (the three stay the same as each other); `computeDay` no longer sums energy per cell, so the day pass does less work.
  The readout, route table, key and chart axis read `UW`. The units tooltip is rewritten; the chart tooltip no longer names a unit.
- `web/how-it-works.html`: the strength sentence now says 0 to 10 (W/m² divided by 100); the daily-energy sentence is gone.
- README (address query, browser step) and CLAUDE.md (the "Sun energy" check line) reworded.
- Decision: the units choice is in localStorage, not the address, so a shared link opens in the reader's own setting.
- Previews ran from this worktree through a temporary launch entry (`viewer-sun-strength`, port 8002), removed after each deploy.
- Also here, at the owner's word in the same conversation: the front page's paragraph explaining the sun dial and what to tap is
  removed (`web/index.html`), and CLAUDE.md gains "Words on the site": explanatory text cannot excuse bad UX. The dial itself is
  unchanged, with its hours beside it and "Sun on <date>" as the column heading.
- Day chart: one curve for sun strength (direct, sky and reflected light together, the sum the readout shows) instead of two
  stacked bands labelled as if they were separate series (owner's question, same day). `PAL.chartSky` and `--c-chart-sky` are now unused.

**Review notes.** Viewer-only change; data byte-identical because nothing was rebuilt. Look at the wording "Sun strength 7 of 10"
and the place of the switch.
**What this changes.** Question answered: strongest clear-sky sun on rock here is about 1,200 W/m² square-on, about 950 on a vertical wall.
Makes unnecessary: the daily-energy halves of `energy-on-canyon-map` and `energy-year-calendar`, if the owner keeps kWh off the site.
Worth doing next: nothing.

### 2026-12-11, after the merge
- Day chart axis fixed (owner's question): 0 to 10 on every wall and day, the curve flat at 10 as the numbers are; in W/m² 0 to 1,000,
  growing in steps of 200 only when the wall-average peak passes 1,000. Before, the axis followed each wall's peak, so a weak wall
  filled the chart like a strong one. Staged for the owner's look before merging.
- Wall page readout (owner's question): "Wall faces SE, sun in front of it" with the compass word the front page uses, and
  no sun bearing or height. With the switch on W/m² the degrees come back: "Wall faces SE 140°" and "Sun 123° azimuth, 70° up".
  The canyon map's readout still shows the sun's bearing and height. Staged for the owner's look before merging.
- Year calendar (owner's question): a legend under it in the form of the wall picture's key ("shade", "direct sun, on 1–100% of the wall" as a gradient, "night"; the owner rejected a first wording) in place of
  the paragraph above it. Its colours already run on a fixed 0 to 100 % scale of the wall in direct sun; it does not show strength,
  which is not in the wall data (`year` holds the share lit). Staged for the owner's look before merging.
- Year calendar as strength, and one colour ramp (owner, same day: "this plot is better as strength", then "one gradient for strength
  on both, no separated components"). `pipeline/build_walls.py` `year_strength()` writes `yearE` to each wall file: wall-average W/m²
  for every 10 minutes of the typical year, 5 W/m² a step. This is the pipeline change the task first said it would not make.
  All 16 walls rebuilt (about 40 s for Pine Creek): every other key of every wall file is unchanged; files grow by about 70 KB.
  Check: the map's rows summed give Dark Shadows 4.79 and 0.59 kWh/m² on Jun 21 and Dec 21 and Brass Wall 5.76 and 5.33, against
  the build's own 4.79, 0.59, 5.76, 5.32.
- `web/index.html`: `sCol(e)` is the one ramp (shade colours to 250 W/m², the grazing colour at 400, full sun at 1,000), used by
  `drawFace`, `drawView`, `cellCols` and the calendar. The key under the wall and under the calendar is one gradient,
  "sun strength 0 to 10" (or 0 to 1,000+ W/m²); the calendar's adds "night". The calendar no longer uses the share lit.
  `data/build_stats.json` changed with the rebuild (timings and file sizes). Staged for the owner's look before merging.
- The single ramp was tried and dropped the same hour: weakly lit rock turned blue among the shade (Dark Shadows, Jun 21 11:30: 92 % in
  sun, picture heavily blue), and a climber on grazing-lit rock is still in the sun. Now the colour family says sun or shade and the
  strength grades it (`sCol(e, lit)`, the wall picture's colours as they were before today); the calendar blends from the shade colours
  to the sun colours as the share of the wall in direct sun goes from 0 to a quarter. The key is one bar: "shade", then "direct sun,
  weak to strong". Owner: "ya we can try it". Staged for the owner's look before merging.
- Numbers under the key bar (owner's question): 0, 2, 10 (or 0, 200, 1,000+ W/m²). To make the bar the scale itself the two ramps
  were moved to round numbers: shade over 0 to 200 W/m² (was 0 to 250), direct sun over 200 to 1,000 (was 150 to 900), `SHTOP` and
  `STR10`; the shade stretch is the first fifth of the bar. Wall colours shift slightly from before.
- Shipped in four merges on 2026-12-11, each deployed and checked live: `8187b36` (scale, switch, kWh removed, one chart curve, front page
  paragraph, CLAUDE.md rule), `1500659` (fixed chart axis), `3539608` (readout), `21d8b1c` (strength calendar, colours, key bar).
- Not checked at any point: the flat picture after the colour change, a phone width after the first merge, a real phone, `tests/check_sun.py`.

