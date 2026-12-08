"""Human review aid: hillshade of the region with every built wall's cells overlaid in its own colour and
numbered in configuration order. Writes data/overview.png. Check each wall sits on the face you expect.
  python pipeline/overview_map.py [canyon=the first] [half_size_m=1100]
The picture is the canyon's whole terrain square (centre crop of 2 x half_size_m), with every built face that lies in that
square, whatever its canyon: Pine Creek's picture also shows Juniper's faces. Other canyons write data/overview-<canyon>.png."""
import sys, json, base64, numpy as np, rasterio, model
from PIL import Image, ImageDraw
from pyproj import Transformer
region, canyons = model.load(); args = sys.argv[1:]
can = next((c for c in canyons if args and c["id"] == args[0]), canyons[0]); h = int(next((a for a in args if a.isdigit()), 1100))
faces = [w for c in canyons for w in c["faces"] if w["terrain"] == can["terrain"]]
L = rasterio.open(region["terrain"][can["terrain"]]["local_dem"]); z = L.read(1); T = L.transform; h = min(h, z.shape[0] // 2)
gy, gx = np.gradient(z); sl = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
hs = np.clip(np.cos(np.radians(45)) * np.cos(sl) + np.sin(np.radians(45)) * np.sin(sl) * np.cos(np.radians(315) - asp), 0, 1)
c = z.shape[0] // 2; s = slice(c - h, c + h); img = np.stack([np.nan_to_num(hs[s, s]) * 230] * 3, -1).astype(np.uint8)
cols = [(255,60,60),(60,200,255),(255,200,0),(120,255,120),(255,120,255),(255,140,0),(0,255,200),(200,120,255)]
tr = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True); labels = []
for k, w in enumerate(faces):
    try: d = json.load(open(f"web/walls/{w['canyon_id']}/{w['id']}.json"))
    except FileNotFoundError: continue
    px = np.frombuffer(base64.b64decode(d["px"]), np.float32); py = np.frombuffer(base64.b64decode(d["py"]), np.float32)
    col0, row0 = ~T * tr.transform(w.get("lon", d["lon"]), w.get("lat", d["lat"]))   # faces made from routes get their anchor in the build
    cc = (col0 + px - (c - h)).astype(int); rr = (row0 - py - (c - h)).astype(int); ok = (cc >= 0) & (cc < 2*h) & (rr >= 0) & (rr < 2*h)
    for dr in (0, 1):
        for dc in (0, 1): img[np.clip(rr[ok] + dr, 0, 2*h - 1), np.clip(cc[ok] + dc, 0, 2*h - 1)] = cols[k % len(cols)]
    labels.append((int(col0 - (c - h)), int(row0 - (c - h)), str(k + 1), cols[k % len(cols)]))
sc = 1100 / (2 * h); im = Image.fromarray(img).resize((1100, 1100)); d = ImageDraw.Draw(im)
for x, y, t, cl in labels:
    x, y = x * sc, y * sc; d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(0, 0, 0)); d.text((x - 4, y - 6), t, fill=cl)
out = "data/overview.png" if can is canyons[0] else f"data/overview-{can['id']}.png"; im.save(out); print("wrote", out)
