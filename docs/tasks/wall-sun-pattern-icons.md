---
title: Sun-pattern icons in the canyon map's wall list (all day, morning, afternoon, none)
status: todo
priority: 3
depends: []
area: viewer
kind: build
initiative: red-rock-wide
created: 2026-12-08
done:
waiting:
---
# Sun-pattern icons in the canyon map's wall list (all day, morning, afternoon, none)

## Why
The wall list on the canyon map (`/`) gives each wall's sun right now and its hours of sun on the chosen day. To pick a
wall you mostly want its shape: in the sun all day, sunny in the morning and shady later, the other way round, or no
sun. An icon per wall answers that at a glance. The column header also says "That day" even when the day is today,
which is the default when you open the site.

## Done when
- [ ] The day column header says "Today" when the chosen date is today, and the date (e.g. "Dec 8") otherwise.
- [ ] Each wall in the list has an icon for its sun pattern on the chosen day: sunny most of the day, morning sun,
      afternoon sun, midday only (if it turns out to be common), little or no sun. The icon updates with the date.
- [ ] The pattern comes from the wall's share in sun over the day (the overview's year maps), with the same 25%
      threshold the wall page uses for "Sun on at least a quarter of the wall". The rule is written down in the code
      and in `web/how-it-works.html`.
- [ ] Not colour alone: each icon has a text label for screen readers and a tooltip, and a short legend under the
      list. Readable on a phone.
- [ ] Checked on Dec 21 and Jun 21: Dark Shadows shows no sun in winter, and the east- and west-facing walls show
      morning and afternoon sun as expected. Before/after screenshot in the work log.

## Notes
- Data is already in the browser: `overview.json` has each wall's `year` map (365 days × 144 ten-minute slots, share
  of the wall lit). The list is drawn around `$('wbody')` in `web/index.html`; `sunWindows()` there already finds the
  times when the share is above `SUN_TH`. Reuse it rather than writing a second rule.
- A starting rule to test: windows above 25% covering most of the daylight → all day; all of it before solar noon →
  morning; all after → afternoon; total under ~1 h → little or no sun. Tune it on the 8 walls over a year and say how
  many wall-days fall in each class.
- Icons: simple inline SVG in the site's palette (sun, half-sun left/right, cloud or shade). No icon font.
- [wall-sort-filter](wall-sort-filter.md) will filter on these classes, so keep the classification in one function.
- Part of [red-rock-wide](initiatives/red-rock-wide.md) since 2026-12-08. It can land before the cross-canyon index ([red-rock-index](red-rock-index.md)); write the classification so it takes a day's lit share as input, whatever file that came from, because the index will feed it later.

## Work log
