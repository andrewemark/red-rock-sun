"""Fetch every NAIP aerial flight (public domain, USDA; 0.6-1 m) covering a box, one image per flight, in UTM 11N.
The USGS ImageServer that fetch_naip.py uses serves only the newest mosaic (2022-06-11 here, flown in the afternoon:
east- and north-facing walls are black shadow). Other flights have other light: for Juniper Canyon 2024-05-16 has
morning sun on east faces and 2015/2017 are near midday. Look at all of them and use the one that lights your wall.
Flights are listed by a public STAC catalogue (Microsoft Planetary Computer, collection "naip"); only the window
asked for is read from each cloud-optimized GeoTIFF. Run from the repo root.
usage: python tools/route_match/fetch_naip_flights.py <name> <xmin> <ymin> <xmax> <ymax>
       -> data/naip/<name>_<YYYY>.jpg and .json (bbox, flight date) per flight; prints what it wrote
example: python tools/route_match/fetch_naip_flights.py juniper 635150 3996950 636450 3998350"""
import sys, json, os, urllib.request, numpy as np, rasterio
from rasterio.windows import from_bounds
from rasterio.warp import transform_bounds
from PIL import Image
name = sys.argv[1]; x0, y0, x1, y1 = map(float, sys.argv[2:6])
HDR = {"User-Agent": "terrain-research/0.1", "Content-Type": "application/json"}
API = "https://planetarycomputer.microsoft.com/api"
lon0, lat0, lon1, lat1 = transform_bounds("EPSG:26911", "EPSG:4326", x0, y0, x1, y1)
body = json.dumps({"collections": ["naip"], "intersects": {"type": "Point", "coordinates": [(lon0 + lon1) / 2, (lat0 + lat1) / 2]}, "limit": 50}).encode()
flights = json.load(urllib.request.urlopen(urllib.request.Request(API + "/stac/v1/search", body, HDR), timeout=60))["features"]
token = json.load(urllib.request.urlopen(urllib.request.Request(API + "/sas/v1/token/naip", headers=HDR), timeout=60))["token"]
os.makedirs("data/naip", exist_ok=True)
for f in flights:                                    # one tile per flight covers a canyon; a box across tiles needs a mosaic
    date = f["properties"]["datetime"][:10]
    with rasterio.open(f["assets"]["image"]["href"] + "?" + token) as ds:
        if ds.crs.to_epsg() != 26911: print("skipped", date, "not UTM 11N:", ds.crs); continue
        a = ds.read([1, 2, 3], window=from_bounds(x0, y0, x1, y1, ds.transform), boundless=True)
    out = f"data/naip/{name}_{date[:4]}"
    Image.fromarray(np.moveaxis(a, 0, -1)).save(out + ".jpg", quality=88)
    json.dump(dict(bbox=[x0, y0, x1, y1], crs="EPSG:26911", flight=date, gsd=f["properties"].get("gsd")), open(out + ".json", "w"))
    print("saved", out + ".jpg", a.shape[2], "x", a.shape[1], "flight", date, "gsd", f["properties"].get("gsd"))
