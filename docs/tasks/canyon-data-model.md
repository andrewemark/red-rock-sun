---
title: Canyons, areas, faces and routes in the pipeline, the data and the addresses
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Canyons, areas, faces and routes in the pipeline, the data and the addresses

## Why
Everything assumes one canyon: `pipeline/walls.json` has a single `region` block, wall ids are global, addresses are
`/<wall-id>`, and the landing page is Pine Creek's map. A second canyon can't be added without changing that, and the
shape chosen now decides whether walls and routes can later be sorted and filtered across canyons
([red-rock-wide](initiatives/red-rock-wide.md)).

## Done when
- [ ] The pipeline's configuration is organised as region (Red Rock) → canyon → area → face → route. A canyon has a
      name, a centre and its terrain files; an area is what climbers call the place (and carries its Red Rock Beta
      path, so approach times, grades and route lists can be joined later); a face is one stretch of rock facing one
      way, which is what a "wall" is today. An area can have more than one face.
- [ ] Two canyons can share terrain files (Juniper lies inside Pine Creek's lidar square), and a canyon can have its
      own.
- [ ] Output and addresses carry the canyon: `/pine-creek/dark-shadows` (and `/pine-creek` for the canyon's map).
      Old addresses (`/dark-shadows`, `#dark-shadows`) still open the right wall. `web/vercel.json` and
      `scripts/serve.py` rewrite the new paths; ids are unique within a canyon.
- [ ] Building one canyon doesn't rebuild the others; `build_overview.py` writes one canyon map per canyon.
- [ ] Pine Creek's numbers are unchanged: "Validating changes" in CLAUDE.md passes with the same figures, and the
      face files are the same apart from where they live.
- [ ] README (layout, "web/walls/<id>.json"), CLAUDE.md (conventions, traps, validating) and
      `web/how-it-works.html` (where it names the canyon) updated.

## Notes
- This is a restructuring with no new walls. Juniper's walls arrive in [juniper-publish](juniper-publish.md).
- The pipeline is about 380 lines of Python and the viewer one 381-line file, so this is days, not weeks. Places
  that assume one region: `REG = CFG["region"]` in `build_walls.py` and `build_overview.py`, `overview_map.py`,
  `WALLS`/`wallFromPath()` and the fetches of `/walls/...` in `web/index.html`, the rewrite in `web/vercel.json`.
- The far terrain (`data/pc_far.tif`, 30 m, 23 km half-width, centred on Pine Creek) covers all of Red Rock; check
  what margin a canyon at the south end (Black Velvet, First Creek) would have before reusing it.
- Ginger Buttress in Juniper wraps a corner (starts on rock facing about 25° and about 75°), which is why an area
  needs to hold more than one face.
- Leave room for the status and evidence fields of [verification-standard](verification-standard.md); whichever
  lands second merges the other.
- Another session changed `web/index.html`, `web/vercel.json` and `scripts/serve.py` on 2026-12-08 (reload after a
  redeploy); start from main as it is then.

- From the Juniper trial ([findings](../ideas/juniper-trial.md)): a face needs its own anchor that is not a route's start, and routes need a position in
  the world, not only `u` on one face (Ginger Cracks runs up the edge between two faces). So routes belong to the
  area, not to a face, and which face's rock a route crosses is worked out at build time. That keeps routes and
  walls loosely coupled: a wall can be re-outlined without moving its routes (user, 2026-12-08).
  [face-outline-control](face-outline-control.md) builds on this task.

## Work log
