---
title: Store route positions on the ground, not as distance from the wall anchor
status: todo
priority: 1
depends: []
area: routes
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Store route positions on the ground, not as distance from the wall anchor

## Why
A route's `u` is metres along the face measured from the wall's anchor point, along a direction computed from the
rock near that anchor (`asp0` in `select()`). Nudge a wall's lat/lon, or let its extent change, and every route on it
silently moves. Outlines and topo lines (see [route-topo-lines](route-topo-lines.md)) need positions that stay put
whatever the wall's settings are.

## Done when
- [ ] Routes in `pipeline/walls.json` are stored as points on the lidar surface (lon, lat, elevation; a start point
      for now), and `build_walls.py` turns them into face `u`/`v` for the viewer. The viewer's input format is unchanged
      or README "web/walls/<id>.json" and `loadWall()` are updated with it.
- [ ] The existing placed routes are migrated and land within 1 m of where they are today (print old vs new `u`).
- [ ] Moving a wall's anchor by 20 m in a test build leaves its routes where they were on the rock.
- [ ] Walls and overview rebuilt; "Validating changes" in CLAUDE.md passes.

## Notes
- Snap each point to the rock: the nearest selected wall cell within a few metres, else the nearest lidar cell; warn
  when a point is more than ~10 m from any wall cell (it is probably on the wrong face).
- Keep a `u` in the JSON the viewer reads so `prepRoutes()` keeps working until route-topo-lines replaces it.
- `tools/route_match/facade.py` already projects lat/lon points onto `u`; reuse that maths.

- Keep a `src` per point. Red Rock Beta's five hand-set starts on Dark Shadows Wall can be stored as a second source
  at ±15 m where we have none (Parental Guidance, Slot Machine); its other coordinates are wall pins ([findings](../ideas/redrockbeta.md)).

- 2026-12-08: the Ginger Buttress and Funk Rock routes are stored as lines on the ground. The seven older Pine Creek
  routes still use `u` from the wall's anchor; migrating them is what is left here.

## Work log
