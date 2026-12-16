# Red Rock wall sun

Predicts when each part of a climbing wall is in direct sun, for any date and time, from open elevation data.
Shadows from surrounding cliffs and ridges up to ~21 km away are included. A static web viewer shows the
wall's outline lit and shaded, a day curve, a plan-view shadow map and a year-round sun calendar.

Current state: five groups of walls ("canyons") in Red Rock, NV, each with its own map: 8 walls in Pine Creek Canyon (Magic Mountain's north face made
from its routes and drawn from in front, like Ginger Buttress), the two faces of Ginger
Buttress and Brownstone Wall in Juniper Canyon (made from their routes and drawn from in front, with route lines placed from registered photos),
Funk Rock in Calico Basin, and Running Man Wall and the Great Red Book area in the Calico Hills (rough drafts, placed the quick way; the two groups share
one terrain square), and on a third terrain square the pillar of the Aeolian Wall on Mt. Wilson that Inti Watana climbs (its line placed from a photo
taken 2 km away) and Resolution Arete beside it, on a page of its own (line placed from a photo 3 km away, no pitch marks). The data is organised as region → canyon → area → face → route.

## Quick start

```bash
pip install -r requirements.txt                       # numpy scipy pandas rasterio pyproj pvlib numba pillow
# 1. terrain: per terrain square in pipeline/region.json, a 1 m lidar box + 10 m DEM for the distant skyline (~70 MB, ~20 s)
python pipeline/fetch_dem.py 36.1240 -115.4930 2300 data/pc_local.tif data/pc_far.tif      # Pine Creek and Juniper
python pipeline/fetch_dem.py 36.1572 -115.4326 1300 data/cb_local.tif data/cb_far.tif      # Calico Basin and Calico Hills
python pipeline/fetch_dem.py 36.0935 -115.4800 2300 data/mw_local.tif data/mw_far.tif      # Mt. Wilson (also holds Oak Creek and First Creek)
python pipeline/fetch_dem.py 36.0350 -115.4680 2300 data/bv_local.tif data/bv_far.tif      # Black Velvet Canyon
python pipeline/fetch_dem.py 36.1437 -115.4950 2300 data/ib_local.tif data/ib_far.tif      # Icebox Canyon
# 2. build every face in pipeline/canyons/*.json (~1 min), or name a canyon, canyon/face or face:
#    build_walls.py juniper | build_walls.py pine-creek/brass-wall | build_walls.py brass-wall   (the rest is left as built)
python pipeline/build_walls.py
# 2b. one map per canyon for the viewer (run after build_walls.py); build_overview.py juniper does one
python pipeline/build_overview.py
# 3. check: map of every extracted wall, and browser sun math vs pvlib
python pipeline/overview_map.py && python tests/check_sun.py
# 4. view
python3 scripts/serve.py                              # open http://localhost:8000 (all walls), /pine-creek (map) or /pine-creek/dark-shadows
```

Network: `tnmaccess.nationalmap.gov`, `prd-tnm.s3.amazonaws.com` (USGS) and `api.openbeta.io`.
Behind a TLS-intercepting proxy set `CURL_CA_BUNDLE` (GDAL) and `SSL_CERT_FILE` (Python) to its CA bundle.

## Deploy (Vercel, static)

`web/` is uploaded as-is to the Vercel project `red-rock-sun` (https://red-rock-sun.vercel.app); no git host involved.
Node comes from the Nix dev shell (`flake.nix`); the CLI version is pinned in `scripts/deploy.sh`.

```bash
scripts/deploy.sh             # production
scripts/deploy.sh --preview   # separate preview URL
```

Each deploy writes `web/version.json` (a hash of the uploaded files, gitignored). The viewer re-reads it when a tab
comes back into view and reloads if it changed, so tabs left open pick up a redeploy; nothing else is cached
(Vercel's default `max-age=0, must-revalidate`).

First time on a machine: `nix develop -c npx --yes vercel@68.7.0 login`, then
`nix develop -c npx --yes vercel@68.7.0 link --yes --project red-rock-sun --cwd web`. `link` writes a token to
`web/.env.local`: delete it (the script refuses to deploy while it exists; `web/.vercelignore` also excludes `.env*`).

## Addresses

`/` is the front page (every wall under its canyon, a name filter, and a sun dial per wall for the chosen date), `/<canyon>` a canyon's map with
its own walls (`/pine-creek`, `/juniper`, `/calico-basin`, `/calico-hills`), `/<canyon>/<wall-id>` a wall,
and `/how-it-works` the method page (`web/vercel.json` rewrites one- and two-word paths to `index.html`; locally `scripts/serve.py` does the same). The query holds the moment and settings, and updates as you use the page:
`date=YYYY-MM-DD`, `time=HH:MM` (Las Vegas time), `3d=0` (a wall page opens with the flat picture instead of the 3D view), `cam=<bearing>,<tilt>,<distance>,<east>,<north>,<up>` (where the 3D view was left, written when a drag or zoom ends and absent while the view is where it starts: the side it is seen from in degrees from north, degrees above level, metres away, and the point looked at in the wall's own metres; kept while the flat picture shows, dropped on going to another wall), `view=hours` (wall
colouring by hours of sun; the old `view=energy` opens the same). Sun strength shows as a whole number from 0 to 10, the W/m² divided by 100 and capped at 10 (`STR10` and `s10` in index.html), or as the W/m² itself: the switch under the route table, kept in the browser's `localStorage` (`units`), not in the address. The viewer shows no daily energy (kWh/m²); the pipeline still computes it. Example: `/pine-creek/brass-wall?date=2026-12-21&time=10:30`. Addresses from before the canyons (`/<wall-id>`, `#<wall-id>`) are looked up
across the canyons and rewritten in the browser, keeping the query; `/<canyon>/<area>` opens the area's first face.

## Docs and work tracking

[docs/README.md](docs/README.md) maps the docs. The feature list is [docs/tasks/](docs/tasks/README.md), one file
per feature with its own work log; `python3 scripts/tasks.py` shows the board and `python3 scripts/tasks.py next`
what to pick up. What landed on main, day by day: [docs/implementation-log/](docs/implementation-log/README.md).
How to add an area, the detailed way for big trad walls and the quick way for the rest: [docs/adding-an-area.md](docs/adding-an-area.md).

## Layout

```
pipeline/region.json       the region: `defaults` for face selection, `terrain` (named terrain squares: centre lat/lon, half-width,
                           1 m and far elevation files) and `canyons` (ids in the order the site lists them)
pipeline/canyons/<id>.json one canyon: `id`, `name`, `terrain` (the square it lies in; canyons can share one) and `areas`. An area
                           (what climbers call the place) has `id`, `name`, optional `rough` (and `show_lines`), `unplaced`, `rrb`, its `routes` and
                           its `faces`. A face is what is built and has a page: an anchor (`lat`/`lon`, selection params) or
                           `from_routes` {margin, near, below: optional, metres under the lowest route point that still count} (made from the routes it lists by name in `routes`), optional `view`
                           {bearing, dist, frame, aerial} for the front view, and `src`. With one face, the face has no id or
                           name and takes all the area's routes. A route has `n`, `g` and a position: `line`
                           ("pipeline/photos/<file>#<name>", cast from a registered photo) or `lat`/`lon` (fall line from the
                           start) with `pitches` (m) and `fit`, or `u`/`up` (metres along and up the area's face)
pipeline/model.py          reads the two above; gives the build one flat record per face (id = area id, plus -<face id>)
pipeline/fetch_dem.py      finds USGS tiles via TNM API, reads only the needed window of each COG, -> UTM 11N grids
pipeline/build_walls.py    wall selection, face layout, skyline per point (Numba), year maps, plan view -> web/walls/<canyon>/, index.json;
                           one terrain square is loaded at a time, and only those the named faces need
pipeline/build_overview.py one map per canyon -> web/walls/<canyon>/overview.json
pipeline/openbeta_areas.py list walls under an OpenBeta area as stubs for a canyon file
pipeline/overview_map.py   review image: the faces of one terrain square on a hillshade (data/overview.png)
tests/check_sun.py         web/sun.js vs pvlib
tests/check_skyline_table.py  the fit tools' skyline table vs cast rays, on every terrain square (needs data/)
tools/route_match/pick.py  picking page: match a photo to the lidar by clicking pairs, solve its camera -> pipeline/photos/<id>.json
tools/quick_area.py        the quick way's helper: an area's routes and map point, pictures to find the crag, starts on the cliff foot,
                           and the picture of the selected rock for the owner's check (docs/adding-an-area.md)
tools/route_match/farfit.py  a photo's camera from a kilometre or more away, no pairs: lidar skyline and occluding rock edges on the photo's edges
                           (standpoint.py gives it a rough camera; a camera may stand outside the 1 m square, on the far grid; --each reads the
                           edges afresh at every position, slower and needed to hold the camera's place sideways)
tools/route_match/localshift.py  is a fitted camera right in one part of the frame? slides the lidar's edges over the photo's inside a box
                           (a camera can fit the skyline and be 30 m off at the wall's foot: run it on the lower, middle and upper wall)
tools/route_match/linefit.py  ties a second photo's camera to a first through a route both draw (a test more than a fit: if no camera holds
                           both the skyline and the line, the cameras or the drawings disagree)
tools/route_match/pathcast.py  one route line as a continuous path on the rock, for a line beside a pillar's edge or along a crest; --retrace takes the
                           centre of the topo's drawn line pixel by pixel
tools/route_match/line2line.py  carries belay marks from one topo's drawing of a route onto another topo's drawing of it
tools/route_match/sweep.py  the lidar's occluding edges read once from one place (for farfit.py)
tools/route_match/proof.py  the pictures for the owner's check of a placed route: photo, lidar laid on it with the cast lines drawn back, lidar alone
tools/route_match/         also persp.py/drape.py (lidar renders), fetch_naip*.py (aerial flights), register.py (skyline-only solver, superseded)
pipeline/photos/           solved cameras, control points and lines cast from photos (no photo data; photos stay in data/photos/)
web/index.html             viewer (single file; maps at / and /<canyon>, wall pages at /<canyon>/<id>, see "Addresses"; reads walls/index.json,
                           walls/<canyon>/overview.json, walls/<canyon>/<id>.json, walls/<canyon>/<id>.plan.json)
web/wall3d.js              the wall page's 3D view (beta), the picture a wall page opens with. index.html loads it, and
                           walls/<canyon>/<id>.3d.json, on a wall page unless the address says 3d=0 (then when the switch is set to 3D)
web/sun.js                 readable copy of the sun code that index.html inlines
web/how-it-works.html      public method page (/how-it-works): the physics, the basic computation, the limits; kept short and conceptual
data/                      downloaded DEMs (not packaged), build_stats.json, overview.png
```

## How it works

The terrain is **airborne lidar: laser pulses fired down from a plane**, gridded to one elevation per square metre.
That sees the tops of cliffs and ridges well and vertical faces poorly.

1. **Wall selection.** Around the wall's anchor point: cells steeper than 50°, within ±75° of the dominant facing
   direction of steep rock within 40 m of the anchor, no more than `height` m (450) above its base, inside the search
   area: a circle of `radius` m in front of the anchor that continues `depth` m (300) back into the wall as a strip
   `2 × radius` wide, so a tall face's top, which lies far behind its base, is kept without widening the wall.
   A face may carry `outline`, a closed list of `[lat, lon]` points: only rock inside it counts (Dark Shadows Wall:
   left end on the rib 45 m left of the route Dark Shadows, right end 130 m right of it).
   Largest connected patch touching the anchor; thinned to one point per `cell` m (2 m).
2. **Rock normal.** From the gradient of the lightly smoothed (σ = 1 m) DEM.
3. **Face layout.** `u` = metres along the wall, increasing to the right of a viewer facing the wall; `v` = elevation.
   Each point is painted into a 1 m face raster (`face`, row 0 = top) spanning the vertical extent its slope implies.
4. **Skyline.** From each point (offset 1.2 m out and 0.6 m up), march outward in 180 directions (2°): 1 m steps to
   60 m, then 260 log-spaced steps to 21 km (~330 samples). Height comes from the 1 m grid inside the local box and
   from the 30 m-resampled 1/3" DEM beyond it, minus earth curvature with refraction (k = 0.13). Max elevation angle
   per direction = skyline. Stored as uint8, 0.4° steps.
5. **Sun test.** Lit when sun altitude > skyline at the sun's azimuth and the rock normal faces the sun (n·s > 0).
   `year*` maps: share of wall lit for 365 days × 144 ten-minute slots (typical year 2027, pvlib positions), for
   three steepness settings: as measured, at least 80°, vertical (normals tilted toward horizontal, skyline unchanged).
6. **Sun on the rock (W/m², clear sky).** Direct = DNI × cos(incidence) when lit; diffuse = DHI × the point's tilted
   sky-view factor `svf` ((1/π)∫ max(0, n·d) dΩ over the sky above its skyline: 1 for open flat ground, 0.5 for a
   vertical wall with a flat horizon); reflected = albedo 0.25 × GHI × (1 − `svf`), which assumes the terrain in view is
   sunlit, so it runs high in deep shade. DNI/DHI/GHI from the Ineichen model with monthly Linke turbidity
   (pvlib's climatology, stored per wall as `tl`) at the wall's base elevation. No clouds yet.
7. **Browser.** Sun position (NOAA algorithm, < 0.02° vs pvlib, US Pacific DST rules), clear-sky irradiance (< 2 W/m²
   vs pvlib), lit test and W/m² run live for the chosen moment; the day chart and the hours per point
   and per route come from one live pass over the day in 10-minute steps; the year calendar comes from the precomputed
   maps; plan view ray-marches a 4 m DEM.

### `web/walls/<canyon>/<id>.json`

Arrays are base64 of little-endian typed arrays.
`n` points; `nx ny nz` int8 normal ×127; `px py` float32 metres east/north of the anchor; `pz` float32 elevation;
`hz` uint8 [n × 180] skyline ×2.5 (degrees); `face` int16 [faceH × faceW] point index or −1; `year year80 year90`
uint8 [365 × 144] lit share ×250; `yearE` uint8 [365 × 144] wall-average sun on the rock in W/m² ÷5 (as measured only; `year_strength()` in build_walls.py, the formula of `day_energy()`; the year calendar is coloured from it); `svf svf80 svf90` uint8 [n] tilted sky-view factor ×250 for each steepness
setting. Also `tl` (12 monthly Linke turbidities, Jan–Dec), `albedo`, `aspect` (deg, clockwise from north), `base`, `umin`, `vmin`, `cell`,
`hzStep`, `routes` (`n` name, `g` grade, `u` metres along the face, `up` metres above the base, `range`; a route's `src` in the canyon's file is our own record of where its position comes from and is not written to the site), `unplaced` (text: routes on the wall not placed yet, and why).
Walls made from their routes (`from_routes` in the canyon's file) also carry `canyon` and `view`: `w h` size of the front view,
`idx` int16 [h × w] point index per pixel (−1 = other rock or sky), `tone` uint8 [h × w] grey per pixel (0 = sky),
`bearing` `dist` `fov` `cam` (where the camera is). Their `routes` have `fit` (`traced` | `approx`), `len` m,
`vl` (the line in view pixels as x, y, 1 = in sight / 0 = hidden, repeated), `vt` (pitch marks, view pixels) and
`cells` (indices of the points the route's numbers average over) besides `n g u`. On a rough draft, a route that is not
traced comes as its start alone, unless its area has `show_lines` (Funk Rock): `line: false`, `vl` one point, `vt` and `cells`
empty, no `len`. The page then draws only its numbered start mark, flat and in 3D, and gives it no numbers of its own (the
wall's sun is the one to go by); the face is still made from the whole line, so the outline and the wall's sun are the same.

`web/walls/index.json` is `{region, lat, lon, canyons, walls}` (`lat`/`lon`: where the front page works out the day's length): `canyons` is `[{id, name}]` in the order the site lists them, and `walls` has one
row per face in configuration order: `canyon` (id), `area` (id), `id`, `name aspect n`, `routes` (how many routes the face's file has),
`view` (`[w, h]` of the front view, when there is one), `sun` (uint8 [365]: hours of direct sun ×10, wall average, per day of the
typical year: the row sums of `year`; the front page's sun dial lights one of its 8 rays per eighth of the day's daylight hours this covers, none under 5 %), plus `rough` or `detailed` where it applies. `<canyon>/<id>` is the face's address and the
path of its files. The viewer lays a wall page out from its row (picture shape, route rows, rough-draft banner), draws the front page from the
rows alone, and draws a map page's wall list before the larger files arrive. Rows with
`draft: true` are left out of the wall list and the maps (none at present). `rough: true` (on a wall in the config, its
`<id>.json`, its `index.json` entry and its `overview.json` entry) is the opposite of hidden: the wall is shown, and labelled
"Rough draft" on its page (banner under the title), in the wall menu and list, and on its map label: its outline and route
positions were placed quickly and not checked; the banner says the outline and its sun are a good guide, and whether the
routes have lines. `detailed: true` (in `index.json` and `overview.json` only; never with `rough`) is worked out by the build
(`model.detailed()`) from the face's own file: it has a front view (`view`) and at least one route with a carefully mapped
topo line (`fit: "traced"` and `vl`), with or without pitch marks. The viewer tags it "Detailed" beside the name in the front page's and the map page's wall lists
and in the wall page's title. 
`<canyon>/overview.json` is one canyon's map: `id name lat lon` (the box's centre), `res` (m per cell: 4, or 2 when the box is under
1.3 km), `size`, `zmin`, `z` uint16 [size²] (m − zmin) ×10, north up, a square around the canyon's faces plus 350 m, kept inside its terrain
square; `hzc` uint8 [360] skyline beyond the box; and `walls`: `id name aspect n lx ly` (label anchor, 0–1), `pix` uint32 (map cells the
face covers), `year year80 year90` as in the face's file, `rough`, `detailed`.

`<canyon>/<id>.plan.json`: `z` uint16 [size²] (m − zmin) ×10 at `res` m, north up, centred on the anchor; `hzc` uint8 [360] far skyline.

`<canyon>/<id>.3d.json` (for the 3D view, fetched by a wall page that shows it): `z` uint16 [h × w] (m − `zmin`) ×10, the 1 m elevations from 120 m
before the face's first cell to 120 m past its last, row 0 north; sample (r, c) is `x0 + c` m east and `y0 − r` m north of the
anchor, the origin of `px`/`py`. `routes`: one entry per route of the face, in the wall file's order, for faces made from their
routes (empty otherwise): `l` = the line on the ground as flat [east, north, elevation] metres (east and north from the anchor),
`t` = the pitch marks in the same form. A route that comes as its start alone (`line: false` in the wall file) has one point in
`l` and no `t`.
What the 3D view shows (`web/wall3d.js`): the canyon's plan square at 4 m with this 1 m patch set into it. The wall's points take
their colour from the per-cell sun test, the same numbers as the flat picture. Other rock is lit by the sun's direction and shaded
with a shadow map of the square (4096 pixels across, 2048 on phones, cast from every second point: 2 m near the wall, 8 m beyond)
plus one far-skyline test for the whole square, so its shadows can differ from the wall's by a metre or two at the wall's edge and
are used for no number on the page. One elevation per point means overhangs and truly vertical rock appear as steep, stretched
slopes. Route lines follow the line on the ground where the wall has one; other routes show the first 30 m above their start; a
part of a line with rock between it and the viewer is drawn faint.

## Data sources

| Data | Source | License |
| --- | --- | --- |
| 1 m terrain | USGS 3DEP lidar DEM, project NV_Southern_D23 (airborne) | Public domain |
| Distant skyline | USGS 3DEP 1/3 arc-second DEM | Public domain |
| Wall names + anchor points | OpenBeta GraphQL API (one point per wall) | CC0 |
| Route starts | Climber-shared GPS points and written descriptions ("50 ft left of…"), a climber's published photo topo (Birdland), local knowledge; ±10–15 m | Check terms before publishing |

## First run (2 CPU cores)

| Wall | Faces | Points | Face (m) | Skyline (s) | Data (MB gz) | Sun Jun 21 (h) | Sun Dec 21 (h) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dark Shadows Wall | 16° | 3,912 | 339x144 | 10.3 | 0.52 | 8.0 | 0.0 |
| Brass Wall | 132° | 1,996 | 235x142 | 5.2 | 0.28 | 8.6 | 6.8 |
| Flight Path Area | 110° | 654 | 125x94 | 1.7 | 0.1 | 8.7 | 5.5 |
| Stick Gully | 193° | 1,777 | 189x160 | 4.5 | 0.26 | 5.8 | 5.3 |
| Mescalito East Face | 64° | 1,921 | 212x134 | 4.9 | 0.28 | 8.2 | 0.3 |
| Magic Mountain North Face | 329° | 1,836 | 241x130 | 4.9 | 0.27 | 6.1 | 0.0 |
| Straight Shooter Wall | 152° | 1,763 | 171x120 | 4.7 | 0.22 | 8.2 | 7.1 |
| Challenger Wall | 355° | 2,961 | 240x159 | 7.7 | 0.37 | 8.1 | 0.0 |

Sun hours are wall averages, steepness as measured. These numbers are from before the default `height` went from 140 m
to 450 m and the strip-shaped search area was added (faces now run to the top of the steep rock); current numbers are in
`data/build_stats.json`. The first unoptimised NumPy version took 343 s for Dark Shadows at
1 m / 1° spacing; Numba plus 2 m / 2° spacing brought it to 10 s. Hundreds of walls are an overnight laptop job.

## Known limits

- **Top-down lidar softens vertical rock** (Dark Shadows measures a median 66°), so high summer sun reaches faces
  too much. The viewer shows rock as measured; its steepness control (at least 80° / vertical, which brackets this) is
  hidden since 2026-12-08 but still built, and the year/svf maps for it are still made. Real fix: photogrammetry meshes.
- No overhangs or roofs (one height per grid cell), no trees (bare-earth DEM).
- Wall outlines are automatic. Flight Path overlaps Stick Gully and Brass Wall includes lower-angle rock above the
  crag: review each wall on `data/overview.png` and tune `radius`/`depth`/`height`/`aspect_tol` or move the anchor.
- Route positions: OpenBeta has one point per wall, so only Dark Shadows has routes, placed by hand.

## Next steps

1. Offline mobile site: static hosting + service worker (PWA), downloadable per-canyon packs (~0.1–0.5 MB gz per wall).
   Claude artifacts can't do this (sandbox blocks service workers and external fetches); use GitHub Pages or similar.
2. More canyons and areas. A quick rough-draft area: add it to its canyon's file with `rough: true`, its routes (start and length) and
   one `from_routes` face; `build_walls.py <canyon>/<area>`; `build_overview.py <canyon>`. A new canyon is a new file in
   `pipeline/canyons/` and its id in `region.json`; ground outside every terrain square needs one `fetch_dem.py` run and a `terrain` entry.
3. One skyline pass for the whole region (horizon-sweep algorithm) instead of per wall.
4. Trees: first-return surface model from the lidar point cloud (PDAL, USGS EPT on AWS).
5. Radiation: clear-sky W/m² is in (see "How it works" 6). Still to do: clouds (Open-Meteo), reflected light from
   only the terrain in view that is actually lit. The wall picture and the year calendar use the same strength colours (`sCol`, `shCol`, `suCol` in index.html): blue for rock with no direct sun, orange to pale yellow for rock in direct sun, each graded by strength, with one key bar.
6. Route starts: community-contributed positions, ideally fed back to OpenBeta.
7. Comfort estimate: add the weather (temperature, wind, cloud) and combine it with the sun and radiation model into a
   crude "is it comfortable to climb this now" band per route. Notes: [docs/ideas/climbing-comfort.md](docs/ideas/climbing-comfort.md).
