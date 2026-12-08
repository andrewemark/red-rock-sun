---
title: Sort and filter walls to find ones that fit the day (sun pattern, aspect, hours, approach)
status: todo
priority: 1
depends: [wall-sun-pattern-icons, red-rock-index]
area: viewer
kind: build
initiative: red-rock-wide
created: 2026-12-08
done:
waiting:
---
# Sort and filter walls to find ones that fit the day (sun pattern, aspect, hours, approach)

## Why
High value (user, 2026-12-08). The question climbers actually ask is "where should I go today?": shade all
afternoon in May, sun all morning in January, a short approach. With 8 walls you can scan the list; once this covers
many walls across Red Rock (see [more-canyons](more-canyons.md)) you can't. Sorting and filtering by sun criteria is
what turns the site from "look up a wall" into "find a wall".

## Done when
- [ ] The wall list can be sorted by name, sun now, hours of sun that day, and energy that day; the current sort is
      obvious and works by keyboard.
- [ ] Filters for: sun pattern on the chosen day (from [wall-sun-pattern-icons](wall-sun-pattern-icons.md)), shade or
      sun in a time window ("in the shade after 1 pm"), which way the wall faces, and canyon (one, several or all).
      Routes can be listed and filtered the same way as walls. Walls that don't match are hidden
      from the list and dimmed on the map; the list says how many match.
- [ ] Sort and filters are kept in the address query (like the date and time), so a filtered view can be shared and
      the back button works. Old links still load.
- [ ] Works on a phone without hiding the map entirely.
- [ ] Scales: tried with a fake list of ~200 walls (duplicated overview entries) and stays responsive.
- [ ] `web/how-it-works.html` mentions it if a new calculation is added (e.g. "shade after 1 pm").

## Notes
- More criteria once the data exists: approach time and canyon (Red Rock Beta has `approach.timeMinutes` per area),
  route grades and number of big trad routes per wall (Red Rock Beta, see
  [redrockbeta-explore](redrockbeta-explore.md)), wind and temperature ([clouds-forecast](clouds-forecast.md)).
- Both this and wall-sun-pattern-icons edit the wall list in `web/index.html`: do them one after the other.
- Part of [red-rock-wide](initiatives/red-rock-wide.md) since 2026-12-08 (the call anticipated here). It now reads the
  cross-canyon index ([red-rock-index](red-rock-index.md)), which has a row per wall and per route with canyon as a
  field; filtering by canyon and listing routes were added to Done when for that reason (user, 2026-12-08: sort
  across all canyons or filter to one or a few, for walls and routes).
- The list shows what is published and nothing else. There is no verified/unverified switch: verification is an
  internal gate and isn't shown to visitors ([verification-standard](verification-standard.md); user, 2026-12-08).

## Work log
