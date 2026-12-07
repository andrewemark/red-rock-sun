"""Human review aid: hillshade of the region with every built wall's cells overlaid in its own colour and
numbered in walls.json order. Writes data/overview.png. Check each wall sits on the face you expect.
  python pipeline/overview_map.py [half_size_m=1100]"""
import sys, json, base64, numpy as np, rasterio
from PIL import Image, ImageDraw
from pyproj import Transformer
cfg = json.load(open("pipeline/walls.json")); h = int(sys.argv[1]) if len(sys.argv) > 1 else 1100
L = rasterio.open(cfg["region"]["local_dem"]); z = L.read(1); T = L.transform
gy, gx = np.gradient(z); sl = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
hs = np.clip(np.cos(np.radians(45)) * np.cos(sl) + np.sin(np.radians(45)) * np.sin(sl) * np.cos(np.radians(315) - asp), 0, 1)
c = z.shape[0] // 2; s = slice(c - h, c + h); img = np.stack([np.nan_to_num(hs[s, s]) * 230] * 3, -1).astype(np.uint8)
cols = [(255,60,60),(60,200,255),(255,200,0),(120,255,120),(255,120,255),(255,140,0),(0,255,200),(200,120,255)]
tr = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True); labels = []
for k, w in enumerate(cfg["walls"]):
    try: d = json.load(open(f"web/walls/{w['id']}.json"))
    except FileNotFoundError: continue
    px = np.frombuffer(base64.b64decode(d["px"]), np.float32); py = np.frombuffer(base64.b64decode(d["py"]), np.float32)
    col0, row0 = ~T * tr.transform(w["lon"], w["lat"])
    cc = (col0 + px - (c - h)).astype(int); rr = (row0 - py - (c - h)).astype(int); ok = (cc >= 0) & (cc < 2*h) & (rr >= 0) & (rr < 2*h)
    for dr in (0, 1):
        for dc in (0, 1): img[np.clip(rr[ok] + dr, 0, 2*h - 1), np.clip(cc[ok] + dc, 0, 2*h - 1)] = cols[k % len(cols)]
    labels.append((int(col0 - (c - h)), int(row0 - (c - h)), str(k + 1), cols[k % len(cols)]))
sc = 1100 / (2 * h); im = Image.fromarray(img).resize((1100, 1100)); d = ImageDraw.Draw(im)
for x, y, t, cl in labels:
    x, y = x * sc, y * sc; d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(0, 0, 0)); d.text((x - 4, y - 6), t, fill=cl)
im.save("data/overview.png"); print("wrote data/overview.png")
