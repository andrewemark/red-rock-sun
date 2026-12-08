---
title: Settle the four Juniper starts that need a photo topo
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [topo-photos-from-trip-reports]   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Settle the four Juniper starts that need a photo topo

## Why
Four Juniper starts could not be settled without a photo ([findings](../ideas/juniper-trial.md)): The Original
Route on Rainbow Wall (the hand-set point is 30–45 m from the central corner as the lidar shows it), The
Nightcrawler on Brownstone Wall and Olive Oil on Rose Tower (no second source at all), and Crimson Chrysalis on
Cloud Tower (a lidar feature and a coordinate of unknown origin agree within 13 m, but nobody has matched a photo).
These are four of the canyon's best-known routes, and two whole areas wait on them.

## Done when
- [ ] For each of the four, the start as a point on the lidar read from a photo topo, with an error bar, and its
      distance from the points the trial recorded. Verified or not, by the standard in force.
- [ ] Brownstone Wall: the Hourglass identified in the lidar, and the face that holds it given ends that were
      checked against the photo. Armatron's start too if its page has a usable photo.
- [ ] Rose Tower: Olive Oil placed along the south face; the face's outline checked against the photo.
- [ ] Rainbow Wall: which is right, the hand-set point or the corner's foot, and the route's sun hours on Mar 20
      at the settled place (the trial has 0.8 h and 2.0 h).
- [ ] The table in the findings updated, and [juniper-publish](juniper-publish.md) told which areas now pass.

## Notes
- Needs the photos from [topo-photos-from-trip-reports](topo-photos-from-trip-reports.md). The pages that matter,
  in order: The Original Route, The Nightcrawler or Time's Up, Olive Oil, Crimson Chrysalis.
- Method: the 2026-12-07 log, "Place a route start from a photo topo", with
  `tools/route_match/fetch_naip_flights.py` for an aerial flight in which the wall is lit (2024 for east and south
  faces, 2015 for Rainbow Wall). [photo-registration](photo-registration.md) would make it exact; matching by eye
  gave about ±15 m on Birdland.
- The user may know these starts first-hand ([juniper-local-knowledge](juniper-local-knowledge.md)): that counts as
  a source too.
- Points recorded by the trial (UTM 11N): The Original Route hand-set 635397, 3997190, corner 635357, 3997196;
  Crimson Chrysalis col 635985, 3997485; The Nightcrawler 635467, 3997682 and Time's Up 635467, 3997669 (unedited
  Red Rock Beta points); Rose Tower area pin 636018, 3998030.
- Photos stay local; only derived positions are published, with a source note that names no one.

## Work log
