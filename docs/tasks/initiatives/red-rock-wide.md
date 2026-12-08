---
title: All of Red Rock: canyons, verified walls, and finding a wall or route by its sun
status: active      # active | parked | done
priority: 1         # 1 = first
created: 2026-12-08
done:
waiting:            # for parked initiatives: what the user needs to decide or do
---
# All of Red Rock: canyons, verified walls, and finding a wall or route by its sun

## Goal
A climber picks a day and a time and finds walls and routes anywhere in Red Rock that will be in the sun or the shade
then: sorted across every canyon, or filtered to one canyon or a few. Everything shown rests on evidence: the wall's
shading is of rock climbers really call that wall, and each route's start has been checked. Today the site is one
canyon, 8 walls picked automatically around a map pin, and 7 routes of which 2 were placed from photos.

The footing matters more than the count. Better six areas that are right than sixty that are guesses.

## Done when
- [ ] A written evidence standard says what "verified" means for a wall and for a route start, and every wall and
      route in the data carries its status and its evidence. Nothing unverified is shown without a label.
- [ ] The pipeline, the data and the addresses are organised as canyon → area → face → route, and a second canyon
      (Juniper) is live with its verified areas, each with at least one verified route start.
- [ ] One index covers every wall and route in every canyon, small enough to load at once, and the wall list sorts
      and filters on it: by sun at a time, hours of sun, sun pattern, facing, and canyon (one, several or all).
- [ ] Routes are rows in that index with their own sun numbers, so "routes in the shade after 1 pm" works across
      canyons.
- [ ] Pine Creek's 8 walls and 7 routes meet the same standard or are labelled provisional.
- [ ] `web/how-it-works.html` explains the standard, what the labels mean and how the index's numbers are made.

## Plan
1. **First, in parallel** (they touch different things):
   - [verification-standard](../verification-standard.md): the bar, and status and evidence fields in the data. Small.
     Everything else is judged against it.
   - [juniper-trial](../juniper-trial.md) (exploratory, no site changes): for about six Juniper areas, one verified
     route start and a checked wall each, or "couldn't verify" with the reason. It measures what an area costs
     before anything is refactored around the idea. Helped by [juniper-local-knowledge](../juniper-local-knowledge.md)
     (waiting on the user), but it doesn't wait for it.
   - [topo-photos-from-trip-reports](../topo-photos-from-trip-reports.md): the photo topos for Pine Creek's and
     Juniper's routes, fetched from the pages Red Rock Beta links to (about 19 pages, not the whole site). The
     strongest source for a route start, and what the trial needs where no hand-set coordinate exists.
   - [canyon-data-model](../canyon-data-model.md): canyon → area → face → route in `pipeline/`, the output files and
     the addresses, with Pine Creek's numbers unchanged. Touches `build_walls.py`, `build_overview.py` and
     `web/index.html`, so merge it before other tasks that edit those.
2. **Then** [red-rock-index](../red-rock-index.md): the compact index for all canyons, built first from Pine Creek's
   8 walls. [wall-sun-pattern-icons](../wall-sun-pattern-icons.md) can land before it (its classification rule moves
   into the index); [wall-sort-filter](../wall-sort-filter.md) and [red-rock-landing](../red-rock-landing.md) come
   after it. These three all edit the wall list in `web/index.html`: one at a time.
3. **Then** [juniper-publish](../juniper-publish.md): the areas that passed the trial go live under their canyon.
   [pine-creek-to-standard](../pine-creek-to-standard.md) brings the first canyon up to the same bar.
4. **Later:** [more-canyons](../more-canyons.md), the first canyon that needs new terrain (Black Velvet or Oak
   Creek), and [region-skyline-sweep](../region-skyline-sweep.md) once the number of walls makes builds slow.

How it fits with [photo-topos](photo-topos.md): that initiative builds the tools this one uses to verify things
(world-anchored-routes, photo-registration, wall-outline-from-photos). Its last step, 15 Pine Creek routes with topo
lines, comes after one verified route per area here.

Out of scope: boulders and the short sport crags of Calico (1 m lidar is marginal for a 15 m crag), other regions
(Mt. Charleston, La Madre), weather.

## Decisions
- 2026-12-08 (user): go to several canyons, and plan for all of them, but on solid footing. One reliably found route
  start per area and good shading of the wall that matters is the place to be; unverified output is not published.
- 2026-12-08 (user): the data model must support sorting across all canyons and filtering to one or a few, to find
  walls and routes that suit the day's sun. That shapes everything built here.
- 2026-12-08 (proposed by Claude, accepted by the user as the plan to write up): breadth before depth. One verified
  route and a checked wall per area across canyons, before many routes with topo lines in one canyon.
- 2026-12-08: Juniper Canyon is the second canyon. Reasons (from Red Rock Beta's open data and our lidar,
  [findings](../../ideas/redrockbeta.md) and the trial task's notes): all of its areas lie inside the 1 m lidar
  square already downloaded for Pine Creek, so no new terrain; it has the most checkable starts of any canyon (15
  precise, 8 of them set by hand, against 5/1 in Black Velvet, 4/1 in Oak Creek, 3/0 in First Creek, 0 in Icebox);
  100 of its 175 routes are 3+ pitches, including the canyon's best-known long routes.
- 2026-12-08: verified means two independent sources agreeing within 20 m. The 20 m comes from measurement: a
  route's sun hours are off by 0.3–0.5 h at ±20 m, against 0.6–1.3 h when the wall average is used
  ([findings](../../ideas/redrockbeta.md), "How much route position matters").
- 2026-12-08 (user): sources. Precise starts on climbers' route databases are sometimes right but can't be depended
  on: weak evidence only. One climber's trip-report site has great whole-wall topos and is the place to get photos
  with route lines; it is very large, so fetch only the pages Red Rock Beta's data links to for our routes. Photos
  stay local; only derived positions are published.
- 2026-12-08: sorting and filtering run on one small index, not on each wall's full data. The canyon map loads about
  220 KB of sun data per wall today (2.5 MB for 8 walls); 200 walls would be about 45 MB.

## Work log
### 2026-12-08
- Planned from the user's request after the Red Rock Beta exploration. 9 tasks created; more-canyons,
  region-skyline-sweep, wall-sun-pattern-icons and wall-sort-filter joined.
