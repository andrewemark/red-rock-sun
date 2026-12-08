---
title: Check the model against what climbers report
status: todo
priority: 4
depends: []
area: validation
created: 2026-12-08
done:
waiting: 
---
# Check the model against what climbers report

## Why
Nothing is calibrated against measurements. Climbers' reports ("Brass Wall goes into shade at 2 pm in October") or a cheap pyranometer/thermometer reading would catch gross errors.

## Done when
- [ ] At least 5 independent observations (date, time, wall, sun/shade or temperature) compared with the model, with differences explained, in the work log.
- [ ] Checks section of `web/how-it-works.html` updated.

## Notes
- Photos with a stated time are observations. The Juniper trial ([findings](../ideas/juniper-trial.md)) found two: Brownstone Wall in full sun at
  12:30 pm on Sept 1 (model: 96 % of the face lit). The photo index (`pipeline/photos/trip-reports.json`) is the
  place to look for more.
- A June morning on Crimson Chrysalis would separate "as measured" (half lit until 13:25) from "vertical" (11:05),
  which bears on [true-rock-steepness](true-rock-steepness.md).

## Work log
