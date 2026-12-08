---
title: Import Red Rock Beta route lists for our walls
status: todo        # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Import Red Rock Beta route lists for our walls

## Why
Each wall's route list (which routes, in what order, how long, how many pitches, where they start) is pieced
together by hand today from theCrag, which blocks after ~40 page loads. Red Rock Beta publishes all of it as CC0 JSON
for every one of our walls (210 routes; [findings](../ideas/redrockbeta.md)). Route lines
([route-topo-lines](route-topo-lines.md)) need lengths and pitch lengths, and
[place-more-routes](place-more-routes.md) needs the candidate list.

## Done when
- [ ] `tools/rrb_import.py` (usage line at the top) reads `data/rrb/bundle.json`, fetching it once with a User-Agent
      only when missing or when asked (`--refresh`), and writes `pipeline/rrb_routes.json`: per wall id, the routes of
      its Red Rock Beta area(s) in left-to-right order with RRB id and URL, name, grade, stars, pitches, total and
      per-pitch lengths, written start, and coordinates only where not `approx`, with their provenance.
- [ ] The wall → area mapping lives in one place (`walls.json` gets an `rrb` field per wall, e.g.
      `mescalito/dark-shadows-wall`; Stick Gully maps to two areas).
- [ ] Each wall's `unplaced` text is built from the import, not hand-written (routes on the wall not yet placed).
- [ ] Red Rock Beta credited in `src` lines and on `web/how-it-works.html` (data sources). Beta used with an author's
      permission is not imported (it isn't in the bundle; keep it that way).
- [ ] Walls and overview rebuilt; "Validating changes" passes.

## Notes
- Priority lowered from 1 to 3 on 2026-12-08: the follow-up analysis in the findings ("How much route position
  matters") showed RRB's data doesn't locate routes (coordinates are wall pins, order is 76 m off in the one test). The
  import supplies names, lengths and start text. Do the shortlist's walls first; route lengths for the routes already
  placed can be typed into `walls.json` by hand if route-topo-lines needs them sooner.
- Findings and field completeness: [docs/ideas/redrockbeta.md](../ideas/redrockbeta.md). Pitch lengths are
  complete for only 32 of the 72 routes of 3+ pitches on our walls; keep missing ones as null, don't guess.
- Precise starts: only the five maintainer-set ones on Dark Shadows Wall are worth keeping as a second source; the
  OpenBeta-seeded ones (Birdland, Straight Shooter…) are wall pins in disguise. Keep `provenance` and `edits` dates.
- Cross-listings to flag in the output: Out of Control Area sits on our Brass Wall's upper tier; The Hog Wart sits where
  Flight Path and Stick Gully overlap.
- Be gentle with the site: one fetch, cache, never per-route requests.

## Work log
