---
title: Write the evidence standard for walls and route starts, and carry it in the data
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
# Write the evidence standard for walls and route starts, and carry it in the data

## Why
The site's value is that its answers can be trusted. Today nothing says how well a wall or a route is known: walls
are steep rock near one map pin, and routes are placed from a mix of photos, written distances and GPS points. Before
more canyons are added, "verified" needs a written meaning, and the data needs to carry it, so that unverified
output is never published by accident ([red-rock-wide](initiatives/red-rock-wide.md)).

## Done when
- [ ] The standard is written in `docs/evidence-standard.md`:
      - **Route start, verified:** two independent sources agree within 20 m once both are on the lidar, and the
        point is at the foot of steep rock (not on the valley floor or mid-face, unless the route starts from a
        ledge and the sources say so).
      - **Wall, verified:** its outline covers the whole of what climbers call that wall, has been checked against a
        photo or aerial image by eye, and contains its verified route from start to top.
      - **Candidate:** anything else (one source, or sources that disagree). Kept in the configuration with its
        evidence, and not published.
      - What counts as a source, and which pairs are independent (see Notes).
- [ ] `pipeline/walls.json` can carry, on each wall and each route, a `status` (`verified` / `candidate`) and an
      `evidence` list (kind, where it came from, date, and for a point its position). `build_walls.py` checks them
      (a `verified` item without two sources fails the build) and writes only verified walls and routes to the
      site's files. Status and evidence never reach `web/`.
- [ ] The site shows nothing about verification: no labels, no status, no evidence. A wall or route is either good
      enough to be on the site or it isn't there. `web/how-it-works.html` says in general terms how walls and routes
      are placed and checked, without listing what did or didn't pass.
- [ ] Pine Creek's 8 walls and 7 routes are classified as they stand today, without new work: expect most to be
      candidates. Nothing that is live today is removed by this task. The table (item, status, evidence, what would
      verify it) is in the work log and feeds [pine-creek-to-standard](pine-creek-to-standard.md).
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
- Verification is an internal gate, not something visitors see (user, 2026-12-08, after looking at a preview of the
  Juniper trial's faces): don't show routes that aren't verified, and don't disclose verification state on the site.
  An earlier draft of this task had the viewer label "provisional" items; that was wrong and is removed.
- **Changed 2026-12-08, later the same day** (user, relayed by the coordinator while Funk Rock was being made the quick
  way, [funk-wall](funk-wall.md)): "we should put it in a 'rough draft' state very obviously on the site." A wall can now be
  published unchecked if it carries `rough: true`, and the site labels it "Rough draft" on its page, in the wall list and on
  the map. So the site does disclose one thing: that a wall is a rough draft. It still shows no evidence and names no source.
  The boxes above that say "writes only verified walls" and "the site shows nothing about verification" need rewording to
  match when this task is picked up.
- The user accepted this bar as a proposal on 2026-12-08. Tune the wording with them when the standard is written;
  it's theirs to set.

- From the Juniper trial ([findings](../ideas/juniper-trial.md), "What to change in the standard"), to work into the standard when it is written:
  - Name the feature source properly: a feature found by us in the lidar or in a dated aerial flight, tied to the
    route by someone's written description. Toes, boulders over about 8 m, cols, water streaks and ledges work;
    pillars and corners on rock steeper than about 80° don't, unless seen in a render from in front.
  - A photo matched to the lidar has two grades: read by eye against a render (±10–15 m only where the line starts
    at a feature the lidar has, otherwise ±25–30 m and not a pass), and registered with a solved camera.
  - Red Rock Beta's coordinates come in three kinds: set by hand (strong; 5, 5, 7 and 12 m from a feature in the
    trial, 27 m on a wall in shadow); not marked approximate but never edited (weak); a copy of the area pin (not a
    source; test by equality with the pin, not by the flag).
  - GPS points on published route pages are weak and not independent of the unedited kind: none of the four tested
    was within 20 m (27, 30, 56, 191 m).
  - Say what happens when a third source disagrees (Rainbow Wall: two agree, a hand-set point is 27 m away).
  - Walls are faces, verified per face; "covers the anchor route from start to top", since rope length isn't height.
  - The aerial check needs a flight in which the face is lit; record the flight's date.

## Work log
