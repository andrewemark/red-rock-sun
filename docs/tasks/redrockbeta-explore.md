---
title: Explore Red Rock Beta's open data as the source for routes, starts and wall photos
status: todo
priority: 1
depends: []
area: routes
kind: explore
initiative: photo-topos
created: 2026-12-08
done:
waiting:
---
# Explore Red Rock Beta's open data as the source for routes, starts and wall photos

## Why
The [photo-topos](initiatives/photo-topos.md) initiative needs, per wall: which routes there are, their order along the
wall, length and pitches, where each starts, and photos to register and trace on. Today that is pieced together by hand
from theCrag (which blocks after ~40 page loads) and climber GPS points (60–240 m off). Red Rock Beta
(redrockbeta.com) publishes route facts and wall photos as CC0 open JSON, with some precise route starts. Before
building on it, find out how complete and how accurate it is for our walls, and what it changes in the initiative's
plan. Big multi-pitch trad routes come first (user, 2026-12-08).

This is exploratory (`kind: explore`): answer the questions below, write findings, recommend; no site changes. See
"Exploratory tasks" in [README.md](README.md).

## Done when
- [ ] **Access:** the full bundle (`/data/bundle.json`) is fetched once into `data/rrb/` (gitignored) with a generic
      User-Agent, and its date, size and licence fields are noted. Per-area files only if the bundle lacks something.
- [ ] **Coverage:** each of our 8 walls in `pipeline/walls.json` is matched to its Red Rock Beta area (paths differ:
      Dark Shadows Wall sits under Mescalito there), with route counts. Routes they list on our walls' rock that sit
      under other areas there, and the reverse, are noted.
- [ ] **Big trad shortlist:** per wall, the routes in left-to-right order with grade, stars, pitches and length, and a
      proposed shortlist of ~15 big multi-pitch trad routes for the canyon, with the rule used (e.g. 3+ pitches or
      100+ m, ranked by stars). Shortlist marked as a proposal for the user to confirm.
- [ ] **Precise starts:** how many routes in Pine Creek have non-`approx` coordinates. For each, project it onto its
      wall with `tools/route_match/facade.py` and say whether it lands at the base, on the face or off the wall, and
      how far it is from our placement where we have one (Dark Shadows, Risky Business, Excellent Adventure, Sandstone
      Sandwich, Peyote Power, Birdland, Community Pillar). Are they good enough to anchor routes, or to use as control
      points for [photo-registration](photo-registration.md)?
- [ ] **Order and lengths as constraints:** check `leftRightIndex` against our placements and the lidar (does the
      order agree with ours?). Say whether order + written start `location` + length + per-pitch lengths could produce
      broad-brush lines ([route-topo-lines](route-topo-lines.md)) with little hand work, and where that fails.
- [ ] **Photos:** list the wall photos per wall (count, size, credit, licence), download them into `data/photos/`,
      look at each, and say which are usable for registration (whole wall in frame, skyline visible, taken from far
      out) and whether any have route lines drawn. Show the user two or three of the best.
- [ ] **Their shade feature:** the user says the site has one; it was not found on the pages read so far. Open `/map`
      (it renders in the browser, so use the built-in browser) and the route pages, and describe what it shows and how
      it seems to be computed, compared with ours.
- [ ] **Findings** written to `docs/ideas/redrockbeta.md`: answers to each item above with evidence (numbers, example
      records, image file names), what it means for each photo-topos task, and a recommendation: what to import and
      how (a kept `tools/` script or one-off), what to drop or reorder in the initiative's plan.
- [ ] **Follow-ups:** new task files for the build work the findings recommend (`tasks.py new … -i photo-topos`),
      e.g. an importer. Changes the findings imply for existing tasks go in the findings as recommendations.

## Notes
- What is known so far (2026-12-08, from the Brass Wall and Dark Shadows Wall files only): section "Red Rock Beta" in
  [docs/ideas/prior-art.md](../ideas/prior-art.md). Fields per route: `leftRightIndex`, `grade`, `stars`,
  `length.totalM`, `length.pitchCount`, `pitches[]` (per-pitch grade, `lengthM`, description), `coordinates`
  (`approx: true` for most), `content.location` (written start), `content.descent`, `fa`. Wall-level `media[]`: CC0
  photos at `media/<area path>/<n>.jpg`, 1200×1600, credited to a contributor.
- Endpoints: `/data/directory.json`, `/data/beta/<area path>.json`, `/data/bundle.json`. The site asks to "please be
  gentle": fetch the bundle once and work from the cache. robots.txt disallows only `/api/` and `/admin/`.
- Some pages carry beta used with its author's permission (named on the page), not CC0 and excluded from the
  downloads. Leave it out.
- Credit Red Rock Beta wherever its data is used, even though it's CC0. Don't name individual photo contributors in
  the site (repo convention; the findings may record the credit field).
- Our route placement procedure: 2026-12-07 log, "Place a route start from a photo topo". Wall selection and the
  face `u` axis: `select()` in `pipeline/build_walls.py`. Data and terrain setup: README.
- Do not edit `web/`, `pipeline/`, `pipeline/walls.json` or generated data on this branch. Don't contact the site;
  giving our precise starts back is the user's call, so just note whether it would be worthwhile.

## Work log
