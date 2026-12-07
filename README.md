# Red Rock wall sun

Predicts when each part of a climbing wall is in direct sun, for any date and time, from open elevation data.
Shadows from surrounding cliffs and ridges up to ~21 km away are included. A static web viewer shows the
wall's outline lit and shaded, a day curve, a plan-view shadow map and a year-round sun calendar.

Current state: proof of concept for 8 walls in Pine Creek Canyon, Red Rock, NV.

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
cd web && python -m http.server 8000                  # open http://localhost:8000 (canyon map) or /#dark-shadows
```

Network: `tnmaccess.nationalmap.gov`, `prd-tnm.s3.amazonaws.com` (USGS) and `api.openbeta.io`.
Behind a TLS-intercepting proxy set `CURL_CA_BUNDLE` (GDAL) and `SSL_CERT_FILE` (Python) to its CA bundle.

## Layout

```
pipeline/walls.json        region + per-wall config (anchor lat/lon, selection params, optional routes)
pipeline/fetch_dem.py      finds USGS tiles via TNM API, reads only the needed window of each COG, -> UTM 11N grids
pipeline/build_walls.py    wall selection, face layout, skyline per point (Numba), year maps, plan view -> web/walls/
pipeline/build_overview.py canyon map data for the landing page -> web/walls/overview.json
pipeline/openbeta_areas.py list walls under an OpenBeta area as walls.json stubs
pipeline/overview_map.py   review image: all walls on a hillshade (data/overview.png)
tests/check_sun.py         web/sun.js vs pvlib
web/index.html             viewer (single file; canyon map at #map or no hash, wall pages at #<id>; reads walls/index.json,
                           walls/overview.json, walls/<id>.json, walls/<id>.plan.json)
web/sun.js                 readable copy of the sun code that index.html inlines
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
6. **Browser.** Sun position (NOAA algorithm, < 0.02° vs pvlib, US Pacific DST rules) and lit test run live for
   the chosen moment; day and year charts come from the precomputed maps; plan view ray-marches a 4 m DEM.

### `web/walls/<id>.json`

Arrays are base64 of little-endian typed arrays.
`n` points; `nx ny nz` int8 normal ×127; `px py` float32 metres east/north of the anchor; `pz` float32 elevation;
`hz` uint8 [n × 180] skyline ×2.5 (degrees); `face` int16 [faceH × faceW] point index or −1; `year year80 year90`
uint8 [365 × 144] lit share ×250. Also `aspect` (deg, clockwise from north), `base`, `umin`, `vmin`, `cell`,
`hzStep`, `routes` (`n` name, `g` grade, `u` metres along the face, `up` metres above the base, `range`, `src`), `unplaced` (text: routes on the wall not placed yet, and why).
`<id>.plan.json`: `z` uint16 [size²] (m − zmin) ×10 at `res` m, north up, centred on the anchor; `hzc` uint8 [360] far skyline.

## Data sources

| Data | Source | License |
| --- | --- | --- |
| 1 m terrain | USGS 3DEP lidar DEM, project NV_Southern_D23 (airborne) | Public domain |
| Distant skyline | USGS 3DEP 1/3 arc-second DEM | Public domain |
| Wall names + anchor points | OpenBeta GraphQL API (one point per wall) | CC0 |
| Route starts | Climber-shared GPS points and written descriptions ("50 ft left of…"), Steph Abegg's photo topos (Birdland), local knowledge; ±10–15 m | Check terms before publishing |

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
  too much. The steepness setting brackets this; real fix: photogrammetry meshes of the faces.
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
5. Radiation (W/m²): direct = DNI × cos incidence (already have both pieces); diffuse = sky-view factor from the
   stored skylines; reflected ≈ albedo 0.3 × lit terrain in view. DNI/DHI from pvlib clear-sky or Open-Meteo.
6. Route starts: community-contributed positions, ideally fed back to OpenBeta.
