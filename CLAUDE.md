# Notes for agents working on this repo

Read README.md first, then docs/README.md (map of the docs). These are the conventions and traps that are easy to get wrong.
Work is tracked as one file per feature in docs/tasks/ with its own work log; branches task/<slug> are claims
(`python3 scripts/tasks.py` shows the board; how: .claude/skills/worklist/SKILL.md). On a task branch, log in the
task file; the daily log in docs/implementation-log/ is written on main (how: .claude/skills/implementation-log/SKILL.md).
Before choosing what to work on, read the coordinator's current view of what matters and what is running:
`/Users/andrewmark/local-projects/red_rock_sun/docs/coordinator/STATUS.md` (full path on purpose: the folder is not in git, so a worktree does not have it;
skip it if the file is missing). What it is: `/Users/andrewmark/local-projects/red_rock_sun/docs/coordinator/README.md`.

## Conventions
- Projected CRS: EPSG:26911 (NAD83 / UTM 11N), metres. x east, y north. DEM row 0 = north edge.
- Azimuth: degrees clockwise from true north (sun, aspect, skyline index). `aspect` = downslope direction = way the rock faces.
- Face view: `u` increases to the right of a viewer standing in front of the wall, facing it. For a north-facing
  wall that is west. `face` raster row 0 is the TOP of the wall.
- Skyline index k covers azimuth k·hzStep degrees; the browser interpolates between bins.
- Times: America/Los_Angeles with DST. The browser implements US DST rules itself (no Intl), see `offH` in index.html.
- Year maps use a fixed typical year (2027) and are indexed by day-of-year 0..364; Dec 31 of leap years maps to 364.

## Keep in sync
- `web/how-it-works.html` (public page at `/how-it-works`) explains the method, its limits and why they are fine for
  choosing when to climb, plus the checks and data sources. Whenever you change a calculation, a parameter (spacing,
  thresholds, albedo, steps), a data source, a check or its numbers, update the matching section of that page in the
  same change: plain bullets for a non-engineer, specifics under its "* The details". Say so in the day's log.
- `web/sun.js` is the readable sun code (`sunPos`, `clearSky`); `web/index.html` inlines a minified copy. Change both,
  then run `python tests/check_sun.py` (position < 0.05°, clear-sky < 10 W/m²; it tests sun.js only, so also diff
  the inline copy's output, see docs/implementation-log/2026-12-08.md).
- The W/m² formula (direct + DHI × svf + albedo × GHI × (1 − svf)) exists in `day_energy()` in build_walls.py and
  `eRock` in index.html; keep them the same.
- Data format in README "web/walls/<id>.json" must match `build_walls.py` output and `loadWall()` in index.html.

## Never on the site
- Where a wall, route start or line comes from (which database, whose photo or topo, a named climber or guidebook) is
  our own record: it lives in `walls.json` (`src`), `pipeline/photos/` and the task logs. The viewer and
  `web/how-it-works.html` never name a source for route or wall positions, and never say what is verified.
  `build_walls.py` drops `src` from what it writes. (User, 2026-12-08.)

## Adding an area
- Two ways (user, 2026-12-08; decision in docs/tasks/initiatives/photo-topos.md). **Detailed** for big, popular multi-pitch
  trad walls: photos registered to the lidar (`tools/route_match/pick.py`), route lines traced with pitch marks, the
  face made from those lines, a front view, the user's check. Ginger Buttress is the example. **Quick** for sport
  crags and same-day answers: starts by eye, fall lines, published as a rough draft. Funk Rock is the example.
- Do not give a big trad wall the quick treatment because it is faster. If unsure which a wall is, ask the user.
  Steps for both are to be written in docs/adding-an-area.md (task `area-procedure`).

## Traps
- Do not name a script `inspect.py` (shadows the stdlib module and breaks numpy/attrs imports).
- `np.max(...)` / `Math.max(...arr)` on a 160k-element array overflows the JS stack: use a loop (see `prepPlan`).
- `aspect-ratio` + `min-height` on the face figure forces width wider than a phone: don't add min-height back.
- Python urllib to api.openbeta.io needs a User-Agent header (403 without it).
- Behind a proxy: GDAL /vsicurl/ needs CURL_CA_BUNDLE; Python urllib needs SSL_CERT_FILE.
- USGS `publicationDate` does not track survey year; `fetch_dem.py` sorts by the survey-year suffix (D23 > A16).
- Addresses are paths (`/<wall-id>`) with the moment in the query, so the site needs a server that rewrites
  wall paths to index.html: `web/vercel.json` on Vercel, `scripts/serve.py` locally (plain `http.server` 404s on
  `/dark-shadows`). Data is fetched from absolute `/walls/...` paths; the site must be served at a domain root.

## Validating changes
1. `python tests/check_sun.py`
2. `python pipeline/build_walls.py dark-shadows` should print sun_h_jun21 ≈ 9.3 and sun_h_dec21 ≈ 0.1,
   kwh_jun21 ≈ 4.7 and kwh_dec21 ≈ 0.6 (the viewer's "Sun energy" for Jun 21 should show the same 4.7)
   (north face, now including the upper face to the top of Mescalito; guidebooks call it shady all day in winter). Challenger Wall should face ~355° with 0 h on Dec 21.
   `python pipeline/build_walls.py ginger-buttress-east ginger-buttress-northeast` (faces made from their routes, with a front view:
   `/ginger-buttress-east`) should print sun_h_dec21 ≈ 2.7 / sun_h_jun21 ≈ 7.8 and 0.6 / 6.8.
3. `python pipeline/overview_map.py`, then look at data/overview.png: each colour must sit on the named face.
4. `python3 scripts/serve.py`, load the canyon map (`/`), `/dark-shadows` and one other wall, and an old `#dark-shadows`
   link; no console errors, and the address keeps up as you move the slider.
   After changing any wall, rerun `python pipeline/build_overview.py` so the map's outlines and sun numbers match.
