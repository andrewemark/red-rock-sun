# Notes for agents working on this repo

Read README.md first. These are the conventions and traps that are easy to get wrong.

## Conventions
- Projected CRS: EPSG:26911 (NAD83 / UTM 11N), metres. x east, y north. DEM row 0 = north edge.
- Azimuth: degrees clockwise from true north (sun, aspect, skyline index). `aspect` = downslope direction = way the rock faces.
- Face view: `u` increases to the right of a viewer standing in front of the wall, facing it. For a north-facing
  wall that is west. `face` raster row 0 is the TOP of the wall.
- Skyline index k covers azimuth k·hzStep degrees; the browser interpolates between bins.
- Times: America/Los_Angeles with DST. The browser implements US DST rules itself (no Intl), see `offH` in index.html.
- Year maps use a fixed typical year (2027) and are indexed by day-of-year 0..364; Dec 31 of leap years maps to 364.

## Keep in sync
- `web/sun.js` is the readable sun code; `web/index.html` inlines a minified copy. Change both, then run
  `python tests/check_sun.py` (must stay < 0.05°).
- Data format in README "web/walls/<id>.json" must match `build_walls.py` output and `loadWall()` in index.html.

## Traps
- Do not name a script `inspect.py` (shadows the stdlib module and breaks numpy/attrs imports).
- `np.max(...)` / `Math.max(...arr)` on a 160k-element array overflows the JS stack: use a loop (see `prepPlan`).
- `aspect-ratio` + `min-height` on the face figure forces width wider than a phone: don't add min-height back.
- Python urllib to api.openbeta.io needs a User-Agent header (403 without it).
- Behind a proxy: GDAL /vsicurl/ needs CURL_CA_BUNDLE; Python urllib needs SSL_CERT_FILE.
- USGS `publicationDate` does not track survey year; `fetch_dem.py` sorts by the survey-year suffix (D23 > A16).
- Claude artifacts: pages cannot fetch other hosts and cannot register service workers. The viewer only loads its
  own files by relative path, which works both as an artifact and on any static host.

## Validating changes
1. `python tests/check_sun.py`
2. `python pipeline/build_walls.py dark-shadows` should print sun_h_jun21 ≈ 9.3 and sun_h_dec21 ≈ 0.1
   (north face, now including the upper face to the top of Mescalito; guidebooks call it shady all day in winter). Challenger Wall should face ~355° with 0 h on Dec 21.
3. `python pipeline/overview_map.py`, then look at data/overview.png: each colour must sit on the named face.
4. Serve `web/` and load the canyon map (no hash), `#dark-shadows` and one other wall; no console errors.
   After changing any wall, rerun `python pipeline/build_overview.py` so the map's outlines and sun numbers match.
