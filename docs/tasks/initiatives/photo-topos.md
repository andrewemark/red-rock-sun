---
title: Walls and routes placed from photos
status: active      # active | parked | done
priority: 1         # 1 = first
created: 2026-12-08
done:
waiting:
---
# Walls and routes placed from photos

## Goal
A climber sees where their route goes on the wall, and its sun numbers cover the whole route on rock that really is
that wall. Today walls are "steep rock near one OpenBeta point", and routes are a start point with sun numbers for
roughly the first pitch. Both get fixed by one mechanism: register a photo to the lidar, so anything drawn on it
(a wall outline, a topo line) lands on the rock.

## Done when
- [ ] The popular big multi-pitch trad routes in the canyon (~15, list agreed with the user) show as lines on their
      walls: traced where a good topo exists, a broad-brush band otherwise, visibly different.
- [ ] Route sun hours, lit share and energy average over the route's line, not a box at its start.
- [ ] At least 3 walls have extents traced from photos, checked against those photos and the overview map.
- [ ] Positions are fixed on the ground: changing a wall's anchor or extent does not move its routes.
- [ ] `web/how-it-works.html` explains how walls and routes are placed and what the two line styles mean.

## Plan
1. In parallel: [world-anchored-routes](../world-anchored-routes.md) (small, unblocks the rest),
   [photo-registration](../photo-registration.md) (the core mechanism; proves itself on Birdland and Community Pillar)
   and [redrockbeta-explore](../redrockbeta-explore.md) (exploratory: route lists, order, starts, CC0 wall photos;
   its findings may reshape steps 2–4).
2. Then [route-topo-lines](../route-topo-lines.md) and [wall-outline-from-photos](../wall-outline-from-photos.md);
   both touch `build_walls.py`, so merge one before starting the other's build changes.
3. [photo-trace-tool](../photo-trace-tool.md) once registration works by hand and the slowness is real.
4. [place-more-routes](../place-more-routes.md) last, fed by [wall-photos-from-user](../wall-photos-from-user.md)
   and the shortlist ([confirm-trad-shortlist](../confirm-trad-shortlist.md), waiting on the user).

Revised 2026-12-08 after [redrockbeta-explore](../redrockbeta-explore.md): Red Rock Beta's data gives route lists,
lengths and written starts, not positions or usable wall photos, so photo registration stays the core and nothing is
reordered. Added: [rrb-route-import](../rrb-route-import.md) (small, P3, before place-more-routes) and
[shortlist-walls](../shortlist-walls.md) (after the shortlist is confirmed). Within route-topo-lines, scoring placed
routes over their full length comes first: it needs no new placement.

Revised 2026-12-08 (afternoon), after Ginger Buttress and Funk Rock were published. Built and live: photo
registration by picked point pairs (`tools/route_match/pick.py`, two photos of one formation, 3.0 and 3.2 m), lines
cast from a registered photo onto the rock, faces made from their routes, the front view, traced lines with pitch
marks and whole-route sun numbers ([wall-front-view](../wall-front-view.md)). What the detailed way still needs
before it is a pipeline and not a memory:
1. [photo-registration](../photo-registration.md)'s open boxes: a second wall, points held out of the solve, and
   Birdland and Community Pillar inside their error bars. This is the proof that it repeats.
2. [area-procedure](../area-procedure.md): both ways written down step by step, with the tools, the time each takes
   and what the user has to do.
3. Then the shortlist's walls the detailed way: [shortlist-walls](../shortlist-walls.md) and
   [place-more-routes](../place-more-routes.md), which wait on the user's list
   ([confirm-trad-shortlist](../confirm-trad-shortlist.md)) and photos
   ([wall-photos-from-user](../wall-photos-from-user.md), or topos we have permission for).
[route-topo-lines](../route-topo-lines.md) and [world-anchored-routes](../world-anchored-routes.md) are partly
built by the above and stay open for the older Pine Creek routes. New walls land in the canyon structure from
[canyon-data-model](../canyon-data-model.md), which is the main line now; steps 1 and 2 can run beside it.

Out of scope: per-pitch sun numbers (a follow-up once lines have pitch breaks), other canyons.

## Decisions
- 2026-12-08 (user): there are two ways to add an area, and big, popular trad walls get the detailed one.
  **Quick** (Funk Rock, about 11 minutes): route starts by eye to about 20 m, lengths, fall lines, the face made
  from its routes, published as a rough draft. Right for sport crags and for getting an answer today.
  **Detailed** (Ginger Buttress): photos registered to the lidar, route lines traced from them with pitch marks,
  the face made from those lines, a front view, checked by the user. Right for big multi-pitch trad walls, where
  the sun differs along a route and where seeing the line is the point. The registration and tracing work is
  kept and improved for this; it is not a one-off. User: mapping the topo lines "was very fruitful", and it
  should go faster now the process is understood.
- 2026-12-08: route lines carry a `fit` (traced ±5 m / approx, with a width) so rough placement is honest; a broad
  band is fine on open face but not at corners and aretes.
- 2026-12-08: photos (guidebook scans, web photos) stay out of git and the deploy (`data/photos/`, gitignored); only
  control points, solved cameras and drawn geometry are committed, with a note of the source.
- 2026-12-08: big multi-pitch trad routes first, single-pitch routes later (user). That's where sun on the whole route
  matters most and where this project differs from prior art like Shadō, which looks boulder-focused
  ([docs/ideas/prior-art.md](../../ideas/prior-art.md)).

## Work log
### 2026-12-08
- Added redrockbeta-explore after finding Red Rock Beta's CC0 open data (see docs/ideas/prior-art.md).
- Planned from the user's request (flexible route anchoring, topo lines, wall extents from photos); 7 tasks created.
- Merged [redrockbeta-explore](../redrockbeta-explore.md) (`d0239a2`). Findings:
  [docs/ideas/redrockbeta.md](../../ideas/redrockbeta.md). A route's sun hours beat the wall average only once its
  position is known to about ±20 m, and its full height matters as much as its sideways position. Red Rock Beta
  supplies lengths and text clues (zones, about ±30–40 m), not positions. Its notes were applied to route-topo-lines,
  place-more-routes, world-anchored-routes, wall-outline-from-photos and wall-photos-from-user. New tasks:
  rrb-route-import, confirm-trad-shortlist (waiting on the user), shortlist-walls, and rrb-sun-check (outside the
  initiative).
- New initiative [red-rock-wide](red-rock-wide.md) (several canyons, verified walls, sorting across canyons). It
  uses this initiative's tools (world-anchored-routes, photo-registration, wall-outline-from-photos) to verify one
  route start and one wall per area. Breadth before depth (proposed by Claude, accepted by the user as the plan):
  place-more-routes, the 15 Pine Creek routes with topo lines, comes after that. Photo topos now have a source:
  [topo-photos-from-trip-reports](../topo-photos-from-trip-reports.md).
### 2026-12-09
- Merged [photo-registration](../photo-registration.md) (`30415d2`), approved by the owner on the review page. The
  detailed way repeated on a second wall: Magic Mountain's north face, 15 pairs, 3.1 m held out (Ginger Buttress
  3.2 m), 53 minutes against hours, three routes from one photo (Community Pillar and Honeycomb Chimney traced,
  Chocolate Flakes rough). New tools: `autotrace.py`, `cast.py`, `holdout.py`, `posgrid.py`. Community Pillar's start
  is 31 m from the earlier hand placement, which is replaced; Birdland was not done (it is on Brass Wall).
- [area-procedure](../area-procedure.md): the detailed half of `docs/adding-an-area.md` is written from that wall;
  the quick way's steps and a fresh session's trial are still open.
- Plan: item 1 above is met. Before the third wall, three changes to the picking page are worth making (a "find
  standpoint" button, coverage and held-out error on the page, tools that talk to the running page): ranked list in
  photo-registration's review notes. No task files made for them yet.
- Merged [dark-shadows-routes](../dark-shadows-routes.md) and [brownstone-wall](../brownstone-wall.md) together (`7c266d4`),
  approved by the owner in the conversation. Dark Shadows Wall: its three close topos look up from the creek bed and
  cannot be registered; routes unchanged; a two-minute view check now comes first in the procedure. Brownstone Wall
  (Juniper): a new page, Time's Up, The Nightcrawler and Armatron traced from two photos taken on Cloud Tower, 41
  minutes to a built page. The camera was fitted without clicked pairs (`edgefit.py`: lidar edges, far skyline,
  bushes); the owner's eight pairs disagreed by 40 to 70 px and three were used, for the standpoint only. Two sideways
  errors (4.5 m, 2.6 m) were found against features the routes follow and corrected (`control.py`). New:
  `photo2photo.py`, `spread.py`, the skill `.claude/skills/add-area`.
- Plan: the three picking-page changes listed on 12-09 are overtaken (the clicking mostly goes away). Next: calibrate
  the edge fit's spread on Magic Mountain and Ginger Buttress, which have pair-based cameras; then shortlist walls whose
  topos pass the view check.
- Merged [birdland](../birdland.md) (`ab67de4`, 2026-12-10): Birdland on Brass Wall as a traced line with six belays,
  from a topo taken from the approach and registered with no clicked pairs (skyline and two gullies; new tools
  `standpoint.py`, `gullyfit.py`). The fourth wall the detailed way, and the first with none of the owner's clicks.
  Brass Wall's page is the Birdland buttress until its right end is placed.
- Merged [mt-wilson](../mt-wilson.md) (`3f48b34`, 2026-12-10): Inti Watana on Mt. Wilson's Aeolian Wall as a traced
  line, on a third terrain square, from a topo taken 2 km away and registered with no clicked pairs (skyline and rock
  edges; new tools `farfit.py`, `proof.py`; cameras may stand outside the 1 m square). The fifth wall the detailed
  way and the first on new terrain. Proof pictures (lidar on the photo with the cast line drawn back) are now the
  final step before every check, at the owner's request. Resolution Arete is not placed: its overlays are approximate.
- Merged [resolution-arete](../resolution-arete.md) (`27d2fde`, 2026-12-10): Resolution Arete on a page of its own, one line
  from a topo taken 3.1 km away, kept on the features in front with three hidden stretches joined over the high ground
  (the owner's calls), no pitch marks. The second Mt. Wilson photo's camera was 30 m off at the wall's foot and is
  refitted; the earlier note that the two photos' drawings of Inti Watana differed was wrong, they agree to 1.5 m.
  New: `cast.py --steps`, `farfit.py --each`, `localshift.py`, `linefit.py`. Overlays for Woman of Mountain Dreams
  and Dogma are fetched and not placed.
- Merged [cloud-tower](../cloud-tower.md) (`1c53402`), approved by the owner in the conversation. Crimson Chrysalis on a
  new Cloud Tower page (Juniper), nine belays, no pairs, 56 minutes; the seventh detailed wall. The camera needed the
  image centre fitted (the photo is a crop) and positions on steep rock: `farfit.py --crop --cliffs`. The route Cloud
  Tower's photo (from the boulders below, clouds over the skyline) failed the view check and is not placed.
- Merged [cloud-tower-route](../cloud-tower-route.md) (`a93f5c9`), approved by the owner in the conversation ("Looks right").
  The route Cloud Tower's pitches 1 to 5 on the Cloud Tower page, from the photo that failed the view check in the
  morning: the lens data fixed its field of view, `cast.py --steps 8` handled the traverse onto a higher tier, and the
  owner's eye on the proof picture moved the line 2 to 3.4 m right (a camera 10 m west). Pitches 6 and 7 are out of
  sight on the topo and not placed.
- Merged [rainbow-wall](../rainbow-wall.md) (`383a6cd`), approved by the owner in the conversation ("bird hunter looks
  great. we can depoy and revisit rainbow original route"). Bird Hunter Buttress on a new Rainbow Wall page (Juniper),
  foot to summit with thirteen belays, no pairs; the eighth detailed wall. The owner sent the line back twice: the
  trace had cut the drawn line's bends and stopped short of its ends, and then the first two pitches sat beside it.
  The Original Route's topo, taken from below, would not register: new task
  [rainbow-wall-original-route](../rainbow-wall-original-route.md).
- Merged [rainbow-wall-original-route](../rainbow-wall-original-route.md) (`a93eb16`), approved by the owner in the
  conversation ("Passes, merge it"). The Original Route placed from the topo taken below the wall with three clicked
  pairs and the field of view held; the Rainbow Wall's face now runs from it to Bird Hunter Buttress (4518 points).
  First topo from below a big wall to register: pairs spread in height, clicked on a lidar view from another standpoint.
### 2026-12-16
- Merged [icebox-canyon](../icebox-canyon.md) (`c2ec35c`), approved by the owner in the conversation ("Yes, deploy both"). Frigid Air Buttress (no pairs) and
  La Cierta Edad (three pairs, a photo looking up 45 degrees) on a new terrain square. The second topo from below to register; its skyline, with
  far towers beside the near summit, fixed the standpoint once the skyline error was counted in full.
