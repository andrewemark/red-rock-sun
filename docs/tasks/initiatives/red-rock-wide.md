---
title: All of Red Rock: canyons, verified walls, and finding a wall or route by its sun
status: active      # active | parked | done
priority: 3         # 1 = first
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
      route in the configuration carries its status and its evidence. Only what is verified is published, and the
      site shows nothing about verification.
- [ ] The pipeline, the data and the addresses are organised as canyon → area → face → route, and a second canyon
      (Juniper) is live with its verified areas, each with at least one verified route start.
- [ ] One index covers every wall and route in every canyon, small enough to load at once, and the wall list sorts
      and filters on it: by sun at a time, hours of sun, sun pattern, facing, and canyon (one, several or all).
- [ ] Routes are rows in that index with their own sun numbers, so "routes in the shade after 1 pm" works across
      canyons.
- [ ] Pine Creek's 8 walls and 7 routes meet the same standard, or the user has decided what happens to the ones
      that don't.
- [ ] `web/how-it-works.html` explains in general terms how walls and routes are placed and checked, and how the
      index's numbers are made.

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
   [sun-query-api](../sun-query-api.md) also comes after the index: the same questions asked over HTTP, by an AI
   assistant or a script. It touches the pipeline and deployment, not the wall list, so it can run beside them.
3. **Then** [face-outline-control](../face-outline-control.md) (several faces per area, each with an outline a person
   sets and checks; needs the canyon structure) and [area-check-tool](../area-check-tool.md) (the maps and
   measurements every area needed, as one command). After those, [juniper-publish](../juniper-publish.md): the areas
   that passed the trial go live under their canyon, once the user has looked at each wall.
   [juniper-photo-verify](../juniper-photo-verify.md) settles the two starts the trial couldn't, once photos can be
   registered ([photo-registration](../photo-registration.md)).
   [pine-creek-to-standard](../pine-creek-to-standard.md) brings the first canyon up to the same bar.
4. **Later:** [more-canyons](../more-canyons.md), the first canyon that needs new terrain (Black Velvet or Oak
   Creek), and [region-skyline-sweep](../region-skyline-sweep.md) once the number of walls makes builds slow.

How it fits with [photo-topos](photo-topos.md): that initiative builds the tools this one uses to verify things
(world-anchored-routes, photo-registration, wall-outline-from-photos). Its last step, 15 Pine Creek routes with topo
lines, comes after one verified route per area here.

Out of scope: boulders and the short sport crags of Calico (1 m lidar is marginal for a 15 m crag), other regions
(Mt. Charleston, La Madre), weather.

## Decisions
- 2026-12-08 (user, recorded by the coordinator): one area done well comes first
  ([one-area-well](one-area-well.md)), which replaces "breadth before depth" below for now. This initiative and
  its ready tasks drop to priority 3 so the board stops offering them first. Nothing here is cancelled.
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
- 2026-12-08 (user, after a preview of the Juniper trial's faces in the viewer): verification is an internal gate.
  Routes that aren't verified are not shown, and the site never discloses verification state (no labels, no
  "provisional"). Some of the trial's faces don't capture the whole wall: a published wall has to cover what
  climbers call that wall, so outlines set and checked by a person come before Juniper is published.
- 2026-12-08, later (user, relayed by the coordinator; task [funk-wall](../funk-wall.md)): this changes for walls made the
  quick way. "We should put it in a 'rough draft' state very obviously on the site": an unchecked wall may be shown if it is
  marked `rough` and the site labels it "Rough draft" on its page, in the list and on the map. Still no source named and no
  evidence shown. "Only what is verified is published" in Done when no longer holds as written.
- 2026-12-08: sorting and filtering run on one small index, not on each wall's full data. The canyon map loads about
  220 KB of sun data per wall today (2.5 MB for 8 walls); 200 walls would be about 45 MB.
- 2026-12-08 (user): the site should have an API an AI assistant can call to find walls and routes that suit a day's
  sun (shade windows in May and June, what's on and off for the day). It reads the same index and rules as the wall
  list, so both give the same answers.

- 2026-12-08 (user, later the same day): depth first after all. One area, Ginger Buttress, is built out well and
  published on its own before the rest of this plan continues: [one-area-well](one-area-well.md). The index, sorting,
  the landing page and the API wait for it.

## Work log
### 2026-12-08
- Planned from the user's request after the Red Rock Beta exploration. 9 tasks created; more-canyons,
  region-skyline-sweep, wall-sun-pattern-icons and wall-sort-filter joined.
- Added [sun-query-api](../sun-query-api.md) (user's idea): an API for AI assistants over the index.
- Merged [topo-photos-from-trip-reports](../topo-photos-from-trip-reports.md) (`f617994`): 15 pages and 639 images
  fetched once into `data/photos/trip-reports/` (not in git); `pipeline/photos/trip-reports.json` indexes 48 topos
  with which routes have a line and whether each start is in frame. New parked task
  [topo-photo-permission](../topo-photo-permission.md).
- Merged [juniper-trial](../juniper-trial.md) (`7591d5e`), findings in
  [docs/ideas/juniper-trial.md](../../ideas/juniper-trial.md): starts verified in four of six areas; every face had
  to be set by hand and Ginger Buttress is two faces; matching topos by eye leaves ±25–30 m where the start isn't at
  a lidar feature. New tasks: area-check-tool, face-outline-control, juniper-photo-verify. Its notes were applied to
  verification-standard, canyon-data-model, route-topo-lines, calibrate-with-climbers, juniper-local-knowledge,
  juniper-publish (now also needs face-outline-control), photo-registration and wall-outline-from-photos.
- The user looked at the trial's faces in a scratch preview: some don't capture the whole wall, and verification
  state is not to be shown (Decisions). Plan step 3 revised: outlines before publishing.
- Merged [canyon-data-model](../canyon-data-model.md) (`bb69cd6`): configuration, built data and addresses are region →
  canyon → area → face → route. Three canyons on two terrain squares (Pine Creek 8 walls, Juniper: Ginger Buttress's
  two faces, Calico Basin: Funk Rock as a rough draft), each with its own map; the front page lists every wall by
  canyon with a name filter and sun bars. The second Done-when box is true except for "verified areas", which the
  rough-draft decision above replaced, so it is left unticked for the owner to reword. Next in the Plan:
  red-rock-index (the index rows already carry canyon, area and face ids, and a daily sun total).
### 2026-12-09
- Merged [running-man-wall](../running-man-wall.md) (`cdb1838`): Running Man Wall as a rough draft in a fourth group,
  Calico Hills, on Calico Basin's terrain square (15 of 24 routes, faces 218°, 7.1 h on Dec 21, 8.9 h on Jun 21). A
  sample of the quick way on a hard case, approved by the owner ("Yes, publish it"); 9 minutes to a built page. The
  quick way is now written in [docs/adding-an-area.md](../../adding-an-area.md) with a helper, `tools/quick_area.py`.
  A batch of five more Calico Hills areas is the owner's to start; none has been checked against the terrain square.
- Merged [great-red-book](../great-red-book.md) (`bd59ab2`): the Great Red Book area as a rough draft in the Calico
  Hills, the first area made by following the written quick way (19 of 36 routes, faces 237°, 6.7 h on Dec 21, 9.0 h
  on Jun 21; about 4 minutes to a built page). Great Red Book's own line was then drawn beside its corner from the
  lidar at the owner's request. The owner: route lines are "pretty off", the area's sun information "great and
  useful". Cannibal Crag is skipped on the owner's word (very overhanging).
- Merged [dark-shadows-extent](../dark-shadows-extent.md) (`4b9e1fe`): Dark Shadows Wall inside a set outline, the first
  face to have one (`outline` in `select()`; 10610 to 6382 cells, Jun 21 9.3 to 10.1 h). This is the `outline` half
  of face-outline-control; its `aspect`, cut-off warning and map drawing are still open.
- Merged [rough-draft-routes](../rough-draft-routes.md) (`a2d7254`): rough drafts show route starts only where nobody has
  cross-checked the line (all of Running Man Wall, 18 of the Great Red Book area's 19). Funk Rock's lines and Great Red
  Book's corner line stay, and all three keep the Rough draft label (owner). Outlines and sun are unchanged. Follow-up:
  [sport-crag-out-of-draft](../sport-crag-out-of-draft.md).
- Merged [cactus-massacre](../cactus-massacre.md) (`681e694`, 2026-12-13): Cactus Massacre in the Calico Hills, the first First Pullout wall, starts only and not labelled a draft; faces made from routes can now take a height limit and an outline.
