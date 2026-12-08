# Red Rock wall sun

Predicts when each part of a climbing wall is in direct sun, for any date and time, from open elevation data.
Shadows from surrounding cliffs and ridges up to ~21 km away are included. A static web viewer shows the
wall's outline lit and shaded, a day curve, a plan-view shadow map and a year-round sun calendar.

Current state: 8 walls in Pine Creek Canyon and the two faces of Ginger Buttress in Juniper Canyon, Red Rock, NV. The
Ginger Buttress faces are made from their routes and drawn from in front, with route lines placed from registered photos.

## Quick start

```bash
pip install -r requirements.txt                       # numpy scipy pandas rasterio pyproj pvlib numba pillow
# 1. terrain: 1 m lidar box around the canyon + 10 m DEM for the distant skyline (~70 MB, ~20 s)
python pipeline/fetch_dem.py 36.1240 -115.4930 2300 data/pc_local.tif data/pc_far.tif
# 2. build all walls in pipeline/walls.json (~1 min on 2 cores), or name some: build_walls.py brass-wall
python pipeline/build_walls.py
# 2b. canyon map for the viewer's landing page (run after build_walls.py)
python pipeline/build_overview.py
# 3. check: map of every extracted wall, and browser sun math vs pvlib
python pipeline/overview_map.py && python tests/check_sun.py
# 4. view
python3 scripts/serve.py                              # open http://localhost:8000 (canyon map) or /dark-shadows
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

`/` is the canyon map, `/how-it-works` the method page, and `/<wall-id>` a wall (`web/vercel.json` rewrites those paths to `index.html`; locally
`scripts/serve.py` does the same). The query holds the moment and settings, and updates as you use the page:
`date=YYYY-MM-DD`, `time=HH:MM` (Las Vegas time), `view=hours|energy` (wall
colouring by hours of sun or by daily sun energy). Example: `/brass-wall?date=2026-12-21&time=10:30`. Old `#<wall-id>` links redirect.

## Docs and work tracking

[docs/README.md](docs/README.md) maps the docs. The feature list is [docs/tasks/](docs/tasks/README.md), one file
per feature with its own work log; `python3 scripts/tasks.py` shows the board and `python3 scripts/tasks.py next`
what to pick up. What landed on main, day by day: [docs/implementation-log/](docs/implementation-log/README.md).

## Layout

```
pipeline/walls.json        region + per-wall config (anchor lat/lon, selection params, optional routes)
                           a wall with `from_routes` {margin, near} is made from its `routes` instead of an anchor: each route
                           has `line` ("pipeline/photos/<file>#<name>", cast from a registered photo) or `lat`/`lon` (fall
                           line from the start), `pitches` (m), `fit`; `view` {bearing, dist, frame, aerial} frames the front view
pipeline/walls_calico.json a second config with its own `region` (terrain square around Ash Spring canyon, Calico Basin) and one draft wall;
                           build it with `WALLS_CONFIG=pipeline/walls_calico.json python pipeline/build_walls.py` (stop-gap until docs/tasks/canyon-data-model.md)
pipeline/fetch_dem.py      finds USGS tiles via TNM API, reads only the needed window of each COG, -> UTM 11N grids
pipeline/build_walls.py    wall selection, face layout, skyline per point (Numba), year maps, plan view -> web/walls/
pipeline/build_overview.py canyon map data for the landing page -> web/walls/overview.json
pipeline/openbeta_areas.py list walls under an OpenBeta area as walls.json stubs
pipeline/overview_map.py   review image: all walls on a hillshade (data/overview.png)
tests/check_sun.py         web/sun.js vs pvlib
tools/route_match/pick.py  picking page: match a photo to the lidar by clicking pairs, solve its camera -> pipeline/photos/<id>.json
tools/route_match/         also persp.py/drape.py (lidar renders), fetch_naip*.py (aerial flights), register.py (skyline-only solver, superseded)
pipeline/photos/           solved cameras, control points and lines cast from photos (no photo data; photos stay in data/photos/)
web/index.html             viewer (single file; canyon map at /, wall pages at /<id>, see "Addresses"; reads walls/index.json,
                           walls/overview.json, walls/<id>.json, walls/<id>.plan.json)
web/sun.js                 readable copy of the sun code that index.html inlines
web/how-it-works.html      public method page (/how-it-works): method, limits, checks, data; update it when the calcs change
data/                      downloaded DEMs (not packaged), build_stats.json, overview.png
```

## How it works

The terrain is **airborne lidar: laser pulses fired down from a plane**, gridded to one elevation per square metre.
That sees the tops of cliffs and ridges well and vertical faces poorly.

1. **Wall selection.** Around the wall's anchor point: cells steeper than 50°, within ±75° of the dominant facing
   direction of steep rock within 40 m of the anchor, no more than `height` m (450) above its base, inside the search
   area: a circle of `radius` m in front of the anchor that continues `depth` m (300) back into the wall as a strip
   `2 × radius` wide, so a tall face's top, which lies far behind its base, is kept without widening the wall.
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
   vs pvlib), lit test and W/m² run live for the chosen moment; the day chart, hours and daily energy (kWh/m²) per point
   and per route come from one live pass over the day in 10-minute steps; the year calendar comes from the precomputed
   maps; plan view ray-marches a 4 m DEM.

### `web/walls/<id>.json`

Arrays are base64 of little-endian typed arrays.
`n` points; `nx ny nz` int8 normal ×127; `px py` float32 metres east/north of the anchor; `pz` float32 elevation;
`hz` uint8 [n × 180] skyline ×2.5 (degrees); `face` int16 [faceH × faceW] point index or −1; `year year80 year90`
uint8 [365 × 144] lit share ×250; `svf svf80 svf90` uint8 [n] tilted sky-view factor ×250 for each steepness
setting. Also `tl` (12 monthly Linke turbidities, Jan–Dec), `albedo`, `aspect` (deg, clockwise from north), `base`, `umin`, `vmin`, `cell`,
`hzStep`, `routes` (`n` name, `g` grade, `u` metres along the face, `up` metres above the base, `range`; a route's `src` in `walls.json` is our own record of where its position comes from and is not written to the site), `unplaced` (text: routes on the wall not placed yet, and why).
Walls made from their routes (`from_routes` in `walls.json`) also carry `canyon` and `view`: `w h` size of the front view,
`idx` int16 [h × w] point index per pixel (−1 = other rock or sky), `tone` uint8 [h × w] grey per pixel (0 = sky),
`bearing` `dist` `fov` `cam` (where the camera is). Their `routes` have `fit` (`traced` | `approx`), `len` m,
`vl` (the line in view pixels as x, y, 1 = in sight / 0 = hidden, repeated), `vt` (pitch marks, view pixels) and
`cells` (indices of the points the route's numbers average over) besides `n g u`. `index.json` has one entry per wall:
`id name aspect n`, `routes` (how many routes the wall's file has), `view` (`[w, h]` of the front view, when there is one) and
`canyon`, plus `rough` and `offmap` where they apply; the viewer lays a wall page out from it (picture shape, route rows,
rough-draft banner) and the canyon map's wall list (which walls go under "Not on this map") before the larger files arrive. Entries with
`draft: true` are left out of the wall list and the canyon map (none at present). `rough: true` (on a wall in the config, its
`<id>.json`, its `index.json` entry and its `overview.json` entry) is the opposite of hidden: the wall is shown, and labelled
"Rough draft" on its page (banner under the title), in the wall menu and list, and on its map label: its outline and route
positions were placed quickly and not checked. A listed wall that is outside the overview's terrain square (built from another
config, `offmap: true` in `index.json`) gets a row under "Not on this map" in the list; the viewer reads its `year` maps from its own `<id>.json`.
`<id>.plan.json`: `z` uint16 [size²] (m − zmin) ×10 at `res` m, north up, centred on the anchor; `hzc` uint8 [360] far skyline.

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

- **Top-down lidar softens vertical rock** (Dark Shadows measures a median 69°), so high summer sun reaches faces
  too much. The viewer shows rock as measured; its steepness control (at least 80° / vertical, which brackets this) is
  hidden since 2026-12-08 but still built, and the year/svf maps for it are still made. Real fix: photogrammetry meshes.
- No overhangs or roofs (one height per grid cell), no trees (bare-earth DEM).
- Wall outlines are automatic. Flight Path overlaps Stick Gully and Brass Wall includes lower-angle rock above the
  crag: review each wall on `data/overview.png` and tune `radius`/`depth`/`height`/`aspect_tol` or move the anchor.
- Route positions: OpenBeta has one point per wall, so only Dark Shadows has routes, placed by hand.

## Next steps

1. Offline mobile site: static hosting + service worker (PWA), downloadable per-canyon packs (~0.1–0.5 MB gz per wall).
   Claude artifacts can't do this (sandbox blocks service workers and external fetches); use GitHub Pages or similar.
2. More canyons: run `openbeta_areas.py`, add walls, `fetch_dem.py` per canyon, review the overview map.
3. One skyline pass for the whole region (horizon-sweep algorithm) instead of per wall.
4. Trees: first-return surface model from the lidar point cloud (PDAL, USGS EPT on AWS).
5. Radiation: clear-sky W/m² is in (see "How it works" 6). Still to do: clouds (Open-Meteo), reflected light from
   only the terrain in view that is actually lit, and an energy version of the year calendar.
6. Route starts: community-contributed positions, ideally fed back to OpenBeta.
7. Comfort estimate: add the weather (temperature, wind, cloud) and combine it with the sun and radiation model into a
   crude "is it comfortable to climb this now" band per route. Notes: [docs/ideas/climbing-comfort.md](docs/ideas/climbing-comfort.md).
