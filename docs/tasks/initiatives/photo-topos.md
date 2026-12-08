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
4. [place-more-routes](../place-more-routes.md) last, fed by [wall-photos-from-user](../wall-photos-from-user.md).

Out of scope: per-pitch sun numbers (a follow-up once lines have pitch breaks), other canyons.

## Decisions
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
