"""Fetch USGS NAIP aerial imagery (public domain, ~0.6 m) around a wall's anchor, in UTM 11N.
Writes data/naip/<wall_id>.jpg and data/naip/<wall_id>.json (bbox). Run from the repo root.
usage: python tools/route_match/fetch_naip.py <face id | canyon/face id> [half_m=500]
This is one flight; if the wall is in shadow in it, fetch_naip_flights.py gets the other years."""
import sys, json, os, urllib.request, urllib.parse
from pyproj import Transformer
wid = sys.argv[1].split("/")[-1]; name = sys.argv[1]; half = int(sys.argv[2]) if len(sys.argv) > 2 else 500
sys.path.insert(0, "pipeline"); import model
w = model.pick(model.load()[1], [name])[0]                  # <face id> or <canyon>/<face id>; needs a face with an anchor (lat, lon)
x, y = (round(v) for v in Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True).transform(w["lon"], w["lat"]))
bbox = [x - half, y - half, x + half, y + half]; px = round(2 * half / 0.6)
q = urllib.parse.urlencode(dict(bbox=",".join(map(str, bbox)), bboxSR=26911, imageSR=26911, size=f"{px},{px}", format="jpgpng", f="image"))
url = "https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer/exportImage?" + q
os.makedirs("data/naip", exist_ok=True)
req = urllib.request.Request(url, headers={"User-Agent": "terrain-research/0.1"})
open(f"data/naip/{wid}.jpg", "wb").write(urllib.request.urlopen(req, timeout=120).read())
json.dump(dict(bbox=bbox, crs="EPSG:26911"), open(f"data/naip/{wid}.json", "w"))
print("saved", f"data/naip/{wid}.jpg", "bbox", bbox)
