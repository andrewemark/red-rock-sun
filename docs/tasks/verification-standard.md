---
title: Write the evidence standard for walls and route starts, and carry it in the data
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Write the evidence standard for walls and route starts, and carry it in the data

## Why
The site's value is that its answers can be trusted. Today nothing says how well a wall or a route is known: walls
are steep rock near one map pin, and routes are placed from a mix of photos, written distances and GPS points. Before
more canyons are added, "verified" needs a written meaning, and the data needs to carry it, so that unverified
output is never published by accident ([red-rock-wide](initiatives/red-rock-wide.md)).

## Done when
- [ ] The standard is written in `docs/evidence-standard.md` and summarised for the public on
      `web/how-it-works.html`:
      - **Route start, verified:** two independent sources agree within 20 m once both are on the lidar, and the
        point is at the foot of steep rock (not on the valley floor or mid-face, unless the route starts from a
        ledge and the sources say so).
      - **Wall, verified:** its outline has been checked against a photo or aerial image by eye, it contains its
        verified route's start, and its height is at least the longest route's length.
      - **Provisional:** one source, or sources that disagree. Shown with a label, or not shown.
      - What counts as a source, and which pairs are independent (see Notes).
- [ ] `pipeline/walls.json` can carry, on each wall and each route, a `status` (`verified` / `provisional`) and an
      `evidence` list (kind, where it came from, date, and for a point its position). `build_walls.py` checks them
      (a `verified` item without two sources fails the build) and passes `status` to the output.
- [ ] The viewer labels provisional walls and routes in plain words. README "web/walls/<id>.json" and `loadWall()`
      updated.
- [ ] Pine Creek's 8 walls and 7 routes are classified as they stand today, without new work: expect most to be
      provisional. The table (item, status, evidence, what would verify it) is in the work log and feeds
      [pine-creek-to-standard](pine-creek-to-standard.md).
- [ ] Checks from CLAUDE.md "Validating changes" pass; sun numbers unchanged.

## Notes
- Kinds of source, strongest first: a photo matched to the lidar with the route drawn on it
  ([photo-registration](photo-registration.md)); a coordinate set by hand by Red Rock Beta's maintainers (its
  `edits` list shows who changed `coordinates` and when; about ±10–15 m); a named feature that is unmistakable in the
  lidar (a great corner, a tower, a ramp); the user's own knowledge or GPS point from being there; a written distance
  from a verified neighbour ("50 ft left of…"). Weak: precise-looking starts on climbers' route databases, which
  are sometimes right but can't be depended on (user, 2026-12-08). A weak source can be the second that confirms a
  strong one; two weak sources don't make a start verified. Not sources: coordinates marked `approx`, and precise-looking points
  that are a copy of the area pin (seed data never edited).
- Independence: two things read off the same page are one source. A hand-set coordinate and a written description
  by the same maintainers are weakly independent; say so in the evidence rather than pretending.
- Where the photos come from: one climber's trip-report site has whole-wall topos for many routes (user,
  2026-12-08); [topo-photos-from-trip-reports](topo-photos-from-trip-reports.md) collects the ones for our areas.
- Why 20 m: [docs/ideas/redrockbeta.md](../ideas/redrockbeta.md), "How much route position matters".
- Don't name individual climbers or topo authors in evidence (repo rule); "a climber's published photo topo".
- The user accepted this bar as a proposal on 2026-12-08. Tune the wording with them when the standard is written;
  it's theirs to set.

## Work log
