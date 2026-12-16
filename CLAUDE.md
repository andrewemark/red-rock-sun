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
- The data is region (Red Rock) → canyon → area → face → route (`pipeline/model.py` explains the files). A canyon is a group of
  areas with a map of its own (Calico Basin is one, though not a canyon) and names its terrain square in `pipeline/region.json`;
  canyons can share a square (Juniper uses Pine Creek's, the Calico Hills use Calico Basin's; Mt. Wilson's square also holds Oak Creek and First Creek). An area is what climbers call the place; a face is one stretch of rock,
  the thing that is built and has a page ("wall" on the site). Routes belong to the area. A face's id is its area's id, plus
  `-<face>` when the area has several (`ginger-buttress-east`), unique within its canyon; `<canyon>/<face id>` is its address
  and the path of its data under `web/walls/`.

## Keep in sync
- `web/how-it-works.html` (public page at `/how-it-works`) is a short, conceptual page for a climber: the physics, the
  basic computation, and the limits and why they are fine for choosing when to climb. It is not a specification or a
  record of changes (user, 2026-12-10: it had gathered far too much detail). Touch it only when a change makes a
  sentence on it wrong, or changes the idea of the method or a limit a climber should know about; then change that
  sentence, replacing rather than adding. Do not add parameters, per-wall numbers, how a control or view behaves, file
  formats or notes on new features: those go in README, the task file and the log. If a change needed no edit there,
  that is the normal case; nothing to say in the log.
  Its wording is direct statements for an adult who is not an engineer: no analogies, asides or reassurance (user, 2026-12-10).
- `web/sun.js` is the readable sun code (`sunPos`, `clearSky`); `web/index.html` inlines a minified copy. Change both,
  then run `python tests/check_sun.py` (position < 0.05°, clear-sky < 10 W/m²; it tests sun.js only, so also diff
  the inline copy's output, see docs/implementation-log/2026-12-08.md).
- The front page's sun dial (`sunDial`/`drawHome` in index.html: `sun` hours from `index.json` over the day's daylight, one ray per
  eighth, none under 5 %) is described in README (`index.json`); change the two together.
- The fit tools' skyline exists twice in `tools/route_match/pick.py`: cast rays (`sky_rows`) and a table read once per ground
  position (`Horizon`, which `sky_err` uses from the fourth camera in a row at one place; `farfit.py` reads its edges the same
  way from `sweep.py`). Change one and `python tests/check_skyline_table.py` must still pass on every terrain square.
  `ROUTE_MATCH_SLOW=1` in the environment runs any fit tool the old way, casting rays, to compare.
- The W/m² formula (direct + DHI × svf + albedo × GHI × (1 − svf)) exists in `day_energy()` in build_walls.py and
  `eRock` in index.html; keep them the same.
- The 3D view (beta): `web/wall3d.js` draws it, `d3open`/`cellCols` in index.html load it on demand and hand it the wall's colours
  (`cellCols` repeats the colour rules of `drawFace`/`drawView`: change the three together), and `build_walls.py` writes its
  `<id>.3d.json`. Its file format, what it shows and how rough the surrounding rock's shadows are, are in
  README. A wall page opens in 3D (owner, 2026-12-10); `3d=0` or "Flat" gives the flat
  picture. Only wall pages load it: never the front page or a map.
- Data format in README "web/walls/<canyon>/<id>.json" must match `build_walls.py` output and `loadWall()` in index.html;
  `index.json` and `<canyon>/overview.json` there must match `build_walls.py`, `build_overview.py` and the viewer's start-up and `getOv()`.

## Never on the site
- Where a wall, route start or line comes from (which database, whose photo or topo, a named climber or guidebook) is
  our own record: it lives in `pipeline/canyons/*.json` (`src`), `pipeline/photos/` and the task logs. The viewer and
  `web/how-it-works.html` never name a source for route or wall positions, and never say what is verified.
  `build_walls.py` drops `src` from what it writes. (User, 2026-12-08.) Mountain Project in particular may be named in our notes
  but never under `web/` (user, 2026-12-16).

## Words on the site
- Explanatory text cannot excuse bad UX (owner, 2026-12-11, on removing the front page's paragraph that explained the sun dial).
  If a control, picture or number needs a sentence beside it to be understood, the design is wrong: fix the thing (its label,
  its unit, its shape, what it sits next to) instead of writing the sentence. Do not add instructions ("Tap a wall for…"),
  definitions of what a graphic means, or caveats as paragraphs on a page. A short label, a column heading or a tooltip is
  the most a thing gets; how the method works belongs on `/how-it-works`.

## Adding an area
- **A wall is "Detailed" only with a carefully traced topo line** (owner, 2026-12-16), whether or not the topo marks its pitches. Approximate
  lines, fall lines and starts by eye do not count, so a rough draft such as Funk Rock is not. The build decides it from the
  wall's own file (`detailed()` in `pipeline/model.py`: a front view and a route with `fit: "traced"` and its line); never set it by hand.
- Two ways (user, 2026-12-08; decision in docs/tasks/initiatives/photo-topos.md). **Detailed** for big, popular multi-pitch
  trad walls: photos registered to the lidar (`tools/route_match/pick.py`), route lines traced with pitch marks, the
  face made from those lines, a front view, the user's check. Ginger Buttress is the example. **Quick** for sport
  crags and same-day answers: starts by eye, fall lines, published as a rough draft. Funk Rock is the example.
- Do not give a big trad wall the quick treatment because it is faster. If unsure which a wall is, ask the user.
  Steps: docs/adding-an-area.md (both ways are written: Magic Mountain is the detailed way's second example, Running Man Wall the quick way's; `tools/quick_area.py` is the quick way's helper).

## Traps
- The tools in `tools/route_match/` load Pine Creek's terrain unless given `--terrain <square>`. On another square a tool without it
  still runs, over the coarse far grid, and prints plausible numbers that are wrong (Mt. Wilson: a spread of 5 to 17 m that was really 0.5 to 2.8).
- A camera fitted from far away can fit the skyline and still be 30 m off at the wall's foot (Mt. Wilson's second photo: 300 m out of place
  sideways). Fit with `farfit.py --each` and check with `localshift.py` low, middle and high before casting anything.
- Do not name a script `inspect.py` (shadows the stdlib module and breaks numpy/attrs imports).
- `np.max(...)` / `Math.max(...arr)` on a 160k-element array overflows the JS stack: use a loop (see `prepPlan`).
- `aspect-ratio` + `min-height` on the face figure forces width wider than a phone: don't add min-height back.
- Python urllib to api.openbeta.io needs a User-Agent header (403 without it).
- Behind a proxy: GDAL /vsicurl/ needs CURL_CA_BUNDLE; Python urllib needs SSL_CERT_FILE.
- USGS `publicationDate` does not track survey year; `fetch_dem.py` sorts by the survey-year suffix (D23 > A16).
- Addresses are paths (`/<canyon>` for a map, `/<canyon>/<wall-id>` for a wall) with the moment in the query, so the site needs
  a server that rewrites one- and two-word paths to index.html: `web/vercel.json` on Vercel, `scripts/serve.py` locally (plain
  `http.server` 404s on `/pine-creek/dark-shadows`). Old addresses (`/dark-shadows`, `#dark-shadows`) are turned into new ones by
  the viewer (`placeFromPath`), which looks a single word up as a canyon first, then as a wall id in every canyon: don't give a
  canyon the id of an existing wall.
- The year maps' sun positions are computed at the terrain square's centre (`use_terrain` in build_walls.py), not the canyon's or
  the wall's. Moving a canyon to another square, or changing a square's centre, changes every number in it slightly. Data is fetched from absolute `/walls/...` paths; the site must be served at a domain root.

## Validating changes
1. `python tests/check_sun.py`
2. `python pipeline/build_walls.py dark-shadows` (a bare face id, `pine-creek/dark-shadows`, or `pine-creek` for the whole canyon) should print sun_h_jun21 ≈ 10.1 and sun_h_dec21 ≈ 0.1,
   kwh_jun21 ≈ 4.8 and kwh_dec21 ≈ 0.6, 6382 cells (the viewer shows no daily energy; sun strength there is 0 to 10, or W/m² by the switch under the route table)
   (north face inside a set outline, `outline` in the canyon file: from the rib left of the route to 130 m right of it, to the top of Mescalito; guidebooks call it shady all day in winter). Challenger Wall should face ~355° with 0 h on Dec 21.
   `python pipeline/build_walls.py juniper` (Ginger Buttress's two faces, made from their routes, with a front view:
   `/juniper/ginger-buttress-east`) should print sun_h_dec21 ≈ 2.7 / sun_h_jun21 ≈ 7.8 and 0.6 / 6.8.
   The same command builds Brownstone Wall (three routes from two photos taken from Cloud Tower, with a front view): sun_h_jun21 ≈ 8.8 and
   sun_h_dec21 ≈ 4.3, 4407 cells, facing 131°.
   And the Rainbow Wall (from The Original Route up its middle, placed from a photo below the wall with three clicked pairs, to Bird Hunter Buttress at its right end, from a photo 440 m out): 8.1 and 0.2, 4518 cells, facing 63°.
   `python pipeline/build_walls.py pine-creek/magic-mountain-north` (made from three routes placed from one registered photo, with a front view)
   should print sun_h_jun21 ≈ 6.9 and sun_h_dec21 ≈ 0.1, 1614 cells.
   `python pipeline/build_walls.py calico-basin` (Funk Rock, a rough draft on its own terrain square) should print sun_h_jun21 ≈ 10.7 and sun_h_dec21 ≈ 0.1.
   `python pipeline/build_walls.py calico-hills` (Running Man Wall, a rough draft on Calico Basin's square, 414 m from its edge, with a front
   view wider than the usual shape) should print sun_h_jun21 ≈ 8.9 and sun_h_dec21 ≈ 7.1, 1907 cells, facing 218°; and for the
   Great Red Book area (a slab, rough draft; Great Red Book's own line follows its corner) 9.0 and 6.7, 1669 cells, facing 237°.
   The same command builds Cactus Massacre (First Pullout, starts only, inside a set outline and under a height limit, 155 m from the square's edge):
   8.4 and 6.5, 160 cells, facing 237°.
   `python pipeline/build_walls.py mt-wilson` (the pillar of the Aeolian Wall that Inti Watana climbs, on Mt. Wilson's own terrain square, one
   route from a photo taken 2 km away, front view from there) should print sun_h_jun21 ≈ 7.3 and sun_h_dec21 ≈ 0.8, 945 cells, facing 51°;
   and for Resolution Arete beside it (a page of its own, one route from a photo 3 km away, no pitch marks) 8.0 and 2.9, 5163 cells, facing 81°.
   `python pipeline/build_walls.py icebox` (Frigid Air Buttress, one route from a photo taken on the approach 340 m out, no pitch marks, on
   Icebox Canyon's own terrain square) should print sun_h_jun21 ≈ 8.4 and sun_h_dec21 ≈ 0.0, 975 cells, facing 61°; and for La Cierta Edad
   (Refrigerator Wall, a page named for the route, from a photo looking up 45 degrees placed with three clicked pairs) 6.4 and 0.0, 391 cells, facing 12°.
   A restructuring that should not change numbers: every `web/walls/<canyon>/<id>.json` and `.plan.json` must come out byte-identical (`git status` clean after a rebuild).
3. `python pipeline/overview_map.py` (Pine Creek's terrain square; `overview_map.py calico-basin 400` for another canyon's), then look at
   data/overview.png: each colour must sit on the named face.
4. `python3 scripts/serve.py`, load the front page (`/`: every wall by canyon, with a sun dial each; Dark Shadows should show 10.1 h on Jun 21
   and 0.1 h on Dec 21), a canyon's map (`/calico-basin`),
   `/pine-creek/dark-shadows` and one other wall, and the old addresses `/dark-shadows` and `#dark-shadows` (both must end up at
   `/pine-creek/dark-shadows` with the query kept); no console errors, and the address keeps up as you move the slider.
   A wall page opens in 3D (`/juniper/ginger-buttress-east?date=2026-06-21&time=11:30`): the wall turns under a drag, shows 98 % in sun and its three
   routes; "Flat" on the switch gives the flat picture and puts `3d=0` in the address. The front page, a map, and a wall page opened with `3d=0`
   must show no `wall3d.js` or `.3d.json` in the network list.
   After changing any wall, rerun `python pipeline/build_overview.py <canyon>` so that canyon's map outlines and sun numbers match.
