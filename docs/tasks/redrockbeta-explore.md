---
title: Explore Red Rock Beta's open data as the source for routes, starts and wall photos
status: done
priority: 1
depends: []
area: routes
kind: explore
initiative: photo-topos
created: 2026-12-08
done: 2026-12-08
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
- [x] **Access:** the full bundle (`/data/bundle.json`) is fetched once into `data/rrb/` (gitignored) with a generic
      User-Agent, and its date, size and licence fields are noted. Per-area files only if the bundle lacks something.
- [x] **Coverage:** each of our 8 walls in `pipeline/walls.json` is matched to its Red Rock Beta area (paths differ:
      Dark Shadows Wall sits under Mescalito there), with route counts. Routes they list on our walls' rock that sit
      under other areas there, and the reverse, are noted.
- [x] **Big trad shortlist:** per wall, the routes in left-to-right order with grade, stars, pitches and length, and a
      proposed shortlist of ~15 big multi-pitch trad routes for the canyon, with the rule used (e.g. 3+ pitches or
      100+ m, ranked by stars). Shortlist marked as a proposal for the user to confirm.
- [x] **Precise starts:** how many routes in Pine Creek have non-`approx` coordinates. For each, project it onto its
      wall with `tools/route_match/facade.py` and say whether it lands at the base, on the face or off the wall, and
      how far it is from our placement where we have one (Dark Shadows, Risky Business, Excellent Adventure, Sandstone
      Sandwich, Peyote Power, Birdland, Community Pillar). Are they good enough to anchor routes, or to use as control
      points for [photo-registration](photo-registration.md)?
- [x] **Order and lengths as constraints:** check `leftRightIndex` against our placements and the lidar (does the
      order agree with ours?). Say whether order + written start `location` + length + per-pitch lengths could produce
      broad-brush lines ([route-topo-lines](route-topo-lines.md)) with little hand work, and where that fails.
- [x] **Photos:** list the wall photos per wall (count, size, credit, licence), download them into `data/photos/`,
      look at each, and say which are usable for registration (whole wall in frame, skyline visible, taken from far
      out) and whether any have route lines drawn. Show the user two or three of the best.
- [x] **Their shade feature:** the user says the site has one; it was not found on the pages read so far. Open `/map`
      (it renders in the browser, so use the built-in browser) and the route pages, and describe what it shows and how
      it seems to be computed, compared with ours.
- [x] **Findings** written to `docs/ideas/redrockbeta.md`: answers to each item above with evidence (numbers, example
      records, image file names), what it means for each photo-topos task, and a recommendation: what to import and
      how (a kept `tools/` script or one-off), what to drop or reorder in the initiative's plan.
- [x] **Follow-ups:** new task files for the build work the findings recommend (`tasks.py new … -i photo-topos`),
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
### 2026-12-08
- Claimed on branch `amark/task-redrockbeta-explore-e9c9e9` (Fable session started from the photo-topos session).
- Plan: (1) fetch `/data/bundle.json` once into `data/rrb/` and note date, size, licence; (2) find Pine Creek in it and
  match our 8 walls to its areas, with route counts and cross-listings; (3) per-wall left-to-right tables and a
  proposed big-trad shortlist; (4) list non-`approx` starts and project each with `facade.py`, compare with our `u`;
  (5) check `leftRightIndex` against our order and the lidar, and whether order + start text + lengths could give
  broad-brush lines; (6) download the wall photos into `data/photos/rrb/`, look at each; (7) open `/map` and route
  pages in the built-in browser for the shade feature; (8) write `docs/ideas/redrockbeta.md`, follow-up tasks, finish.
- Setup: this worktree has no DEM or venv, so `data/pc_*.tif`, `data/naip` and `.venv` are symlinks to the main
  checkout's (untracked, not committed).
- **Access:** `curl -A "Mozilla/5.0 (compatible; route-research)" https://redrockbeta.com/data/bundle.json` once →
  `data/rrb/bundle.json`, 20,016,304 bytes, `generatedAt` 2026-12-08T04:41:41Z, `schemaVersion` 0.1.0, etag
  5e08d9b4…; headers kept in `data/rrb/headers.txt`. Whole of Red Rock + Spring Mountains: 1,123 places, 5,918 climbs,
  398 hikes, 249 peaks, 138 access points. No bundle-level licence field; every media item has `license: CC0-1.0`.
  No per-area files were needed.
- **Coverage:** scratch `cover.py` (imports `build_walls.select()`) measures each RRB coordinate's distance to every
  wall's selected cells. All 8 walls match an RRB area; their area pins sit 0–16 m from our cells (most of our anchors
  *are* the same OpenBeta points). 210 RRB routes on our 8 walls (9 RRB areas: Stick Gully maps to stick-gully 29 +
  stickler-tower 6). Cross-listings: Out of Control Area's precise route start lands on our
  Brass Wall cells (u −83, 64 m above the foot: the upper tier); Beer and Ice Gully's pin is 9 m from Straight Shooter
  cells, Little Joe's 13 m and Crabby Appleton's 60 m from Magic Mountain North, The Hog Wart's 0 m from both Flight Path
  and Stick Gully (those two walls of ours overlap there). Mescalito South Face / Southeast Buttress pins are 14–32 m
  from our Mescalito East cells.
- **Precise starts:** 12 of 286 Pine Creek routes with coordinates are non-approx. Scratch `pts.py` + `facade.py`
  renders: the five on Dark Shadows Wall (set by an RRB maintainer on 2026-12-02, issues 870–874) all sit at the
  wall's foot (−4…+6 m from the foot at their `u`), in the same order as ours, spread wider: PG −43, RB −32 (ours −15),
  EA −21 (ours −10), DS −8 (ours 0; RRB's is 16 m out from the anchor, on the "big boulder at the base"), SM −3.
  Birdland's "precise" point is u +5, 7 m from the OpenBeta wall point (ours from a photo: u −38): inherited from the
  OpenBeta seed, not independent. Cookie Monster +43 m and River Styx +25 m above the foot (raised starts, consistent
  with their location text); Cat in the Hat 38 m off our Mescalito East cells (it's on the SE Buttress).
- **Exposure:** every Pine Creek area carries a hand-written `exposure` block (pattern per month range, e.g. Brass Wall
  "morning-sun, shade arrives early afternoon", Oct–Apr), mostly `source: original, verified: true` by one maintainer;
  59 routes Red-Rock-wide carry their own (Pine Creek: Dark Shadows, Dark Shadows (Full), Cookie Monster, Cat in the
  Hat, Out of Control, River Styx, Straight Shooter), some with clock times and `modeled-community`. Scratch
  `oursun.py` (our skylines from `web/walls/*.json`, 15th of Oct–Apr): all 8 agree in kind with theirs.
- **Their shade feature (found):** not on `/map` (its "Shade" button colours slope >30°, and there's a 3D view and
  USGS lidar contours). It's the "Sun & shade" section of each area page (`/area/…#sun-shade`) and route page: the
  written exposure, plus a shade map with Today/Midwinter/Spring-fall/Midsummer, a date, a time slider and a
  per-wall bar "Sun until 3:00 PM, then shade". Computed in the browser (`shade.worker-*.js`): Terrain-RGB DEM tiles
  from their own `/dem/15/x/y.webp` (~3.9 m/px at this latitude) plus a coarser far grid 2 zooms out over a
  "ridgeBounds" box; for each sample point (the wall's route pins, 2 m above the ground) it marches toward the sun
  and calls it shaded if terrain rises above the ray; share = fraction of pins lit. No face normal, no far skyline
  beyond their tiles, no energy. Today (2026-12-08) theirs vs ours (scratch `today.py`, ours ≥50 % of the wall lit):
  Brass until 14:05 vs 13:55; Flight Path until 12:45 vs 12:45; Straight Shooter until 15:00 vs 14:20 (14:55 at
  their pin); Stick Gully 8:35–12:40 vs 8:10–13:10 (9:05–12:40 at their pin); Dark Shadows, MMN, Challenger shade
  all day in both; Mescalito East 9:40–10:15 vs shade all day (our upper third gets ~2.8 h early morning in Dec).
- **Photos:** 80 Pine Creek media (11 area-level, 69 on routes) downloaded to `data/photos/rrb/` with 1.5 s spacing,
  all 80 sha256 match the bundle, 31 MB. Looked at every one (contact sheets in scratch). Nearly all are climbers
  mid-pitch or close-ups; whole-formation views: Jet Stream Wall 05/06 (labelled lines), Stickler Tower 01, Mescalito
  South Face 01/05. Drawn lines on 12. `challenger-wall/01.jpg` is a TV-series still labelled CC0 and
  `gemstone-gully/01.jpg` a Google Earth screenshot: don't reuse those.
- **Order and lengths:** `leftRightIndex` is monotonic in our `u` on Dark Shadows Wall and agrees with our order; of
  72 routes of 3+ pitches on our walls, 32 have all pitch lengths (30 sum to `totalM` within 10 %; Birthday Party
  and Orange Clonus don't), 60 a written start, 38 a start naming a neighbour, 15 a distance, 21 a raised start, and
  69 mention left/right/traverse. Conclusion in the findings: approx bands from order between photo-placed anchors
  work on open face, fail at shared/high starts, corners and long single-anchor walls.
- **Comparison artifact** for the user (asked mid-task: "show what you learned from RRB walls versus ours, so we can
  check against other sources"): https://claude.ai/artifact/FvTRfoaeXhhAXfpfX2fB3m. Today's timelines side by side,
  month table, Dark Shadows starts strip and facade, shortlist with route-page and guidebook links, six photos, method
  comparison. Built from scratch files; not in the repo. Corrected one figure after publishing (210 routes, not 226:
  I had miscounted in an early message).
- Findings: `docs/ideas/redrockbeta.md`; per-wall route lists generated into `docs/ideas/redrockbeta-routes.md`
  (210 rows). Corrected the "shade feature not found" bullet in `docs/ideas/prior-art.md`.
- Follow-ups created: `rrb-route-import` (p1, photo-topos), `confirm-trad-shortlist` (parked on the user,
  photo-topos), `rrb-sun-check` (p3, checks), `shortlist-walls` (p3, photo-topos, depends on the shortlist).
  `tasks.py check` OK.
- Dead ends: `/map` has no sun feature (its "Shade" is slope colouring). The artifact page can't be previewed in the
  built-in browser (claude.ai sign-in; local file:// tabs can't be read), so its layout is unchecked by eye; its script
  passed `node --check`.

**Review notes**
- What changed: findings `docs/ideas/redrockbeta.md` + appendix `redrockbeta-routes.md`; one bullet in
  `docs/ideas/prior-art.md`; this task file; four new task files. No `web/`, `pipeline/`, `walls.json` or generated
  data touched. Cached data (gitignored): `data/rrb/bundle.json` + headers, `data/photos/rrb/` (80 photos, 31 MB).
- How checked: every number comes from the cached bundle or our `web/walls/*.json` via scratch scripts (cover, tables,
  pts, oursun, today); photo hashes verified; RRB's timelines read live from 8 wall pages on 2026-12-08; facade renders
  looked at for Dark Shadows and Brass Wall.
- Look at: the shortlist (a proposal; the user decides), the Birdland disagreement (ours −38 vs their OpenBeta-seeded
  +5), and Mescalito East (their 9:40–10:15 AM window vs our whole-wall shade on Dec 8).
- Recommendations for existing tasks (apply on main at merge): see "What it means for each photo-topos task" in the
  findings. In short, slot rrb-route-import before place-more-routes, and drop the RRB-photos hope from
  wall-photos-from-user. Not verified: popularity (tick counts on the published route pages) behind the stars.

**Follow-up analysis (2026-12-08, after the review notes; asked by the user)**
- Questions: is our model and usability better than RRB's, and can RRB's data place routes with broad brushstrokes?
  Answer in the findings, new section "How much route position matters, and whether RRB can supply it".
- Measured from `web/walls/*.json` (scratch scripts, not kept; method in the findings): RMS error of a route strip's
  direct-sun hours, Oct–Apr. Wall average 0.6–1.3 h; ±80 m no better; ±40 m 0.45–0.8 h; ±20 m 0.3–0.5 h; ±10 m
  0.2–0.3 h; right place but first 30 m only (today's box) 0.4–1.0 h.
- RRB toward that: `approx` coordinates are all the wall pin; order interpolation put Slot Machine 76 m off; lengths
  (205 of 210) fix the height error; area and start text name features the lidar shows (zones, about ±30–40 m, not
  checked against a photo). The page topos are permission-only, not CC0 (6 of 14 shortlist routes on our walls).
- Looked at both sites for one question ("when is Birdland in the sun?"): RRB's route page repeats the wall's note and
  links to the wall's shade map; ours gives per-route numbers but only for 7 placed routes on 8 walls.
- Changed: findings ("In short", new section, the route-topo-lines bullet, Recommendation items 1 and 5, new 7–9);
  `rrb-route-import` priority 1 → 3 with a note. No `web/`, `pipeline/` or data touched.
- Decision: don't interpolate route starts by `leftRightIndex`. Recommend showing approximate routes' sun numbers as a
  range over their uncertainty band.
- Not verified: any text-to-lidar feature match (needs a photo); the error table uses straight strips and today's
  automatic wall extents.
- Before merge: reworded the findings, the routes appendix, confirm-trad-shortlist and this file so they follow the
  repo's naming rules (the route-page site and individual contributors are not named; user's decisions of 2026-12-07
  and 2026-12-08). Wording only, no numbers changed.
