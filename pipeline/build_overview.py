"""Canyon overview for the viewer's map screen -> web/walls/overview.json.

Contains a 4 m DEM of a square box around all built walls (north up), the skyline beyond the box seen from its
centre, and per wall: its points as overview pixel indices, a label anchor, and its precomputed year maps.
Run after build_walls.py.   python pipeline/build_overview.py
"""
import json, base64, numpy as np, rasterio, model
from scipy import ndimage
from pyproj import Transformer

REGION, CANYONS = model.load(); SQ = CANYONS[0]["terrain"]; REG = REGION["terrain"][SQ]; RES = 4
FACES = [w for c in CANYONS for w in c["faces"] if w["terrain"] == SQ]; REG = {**REG, "name": CANYONS[0]["name"]}
L = rasterio.open(REG["local_dem"]); z = L.read(1).astype(np.float64); T = L.transform; n = z.shape[0]
F = rasterio.open(REG["far_dem"]); zf = F.read(1).astype(np.float64); TF = F.transform
z = np.where(np.isfinite(z), z, np.nanmean(z)); zf = np.where(np.isfinite(zf), zf, np.nanmean(zf))
tr = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True)
b64d = lambda s, t: np.frombuffer(base64.b64decode(s), t)
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()

walls = []
for w in FACES:
    if w.get("draft"): continue                                  # not on the canyon map until published
    try: d = json.load(open(f"web/walls/{w['id']}.json"))
    except FileNotFoundError: continue
    ax, ay = tr.transform(w.get("lon", d["lon"]), w.get("lat", d["lat"]))   # walls made from routes get their anchor in the build
    walls.append((w, d, ax + b64d(d["px"], np.float32), ay + b64d(d["py"], np.float32)))
X = np.concatenate([x for *_, x, _ in walls]); Y = np.concatenate([y for *_, y in walls])
cx, cy = (X.min() + X.max()) / 2, (Y.min() + Y.max()) / 2
half = int(min(n / 2 - 20, max(X.max() - X.min(), Y.max() - Y.min()) / 2 + 350) // RES * RES)
col0, row0 = (int(v) for v in ~T * (cx, cy))
zp = ndimage.uniform_filter(z, RES)[row0 - half:row0 + half:RES, col0 - half:col0 + half:RES]
size = zp.shape[0]; zmin = float(np.floor(zp.min()))
ox, oy = T * (col0 - half, row0 - half)                          # top-left corner of the overview grid (UTM)

# skyline beyond the box from its centre (far DEM only), 1-degree steps
d = np.geomspace(half * 1.1, 21000, 200); curv = d ** 2 / (2 * 6371000) * 0.87
az = np.radians(np.arange(360)); z0 = float(z[row0, col0]) + 2
xs = cx + np.sin(az)[:, None] * d; ys = cy + np.cos(az)[:, None] * d
c, r = ~TF * (xs, ys)
zz = ndimage.map_coordinates(zf, [r - 0.5, c - 0.5], order=1, mode="nearest") - curv
hzc = np.degrees(np.arctan2(zz - z0, d)).max(1)

out_walls = []
for w, dj, x, y in walls:
    pc = np.clip(((x - ox) / RES).astype(int), 0, size - 1); pr = np.clip(((oy - y) / RES).astype(int), 0, size - 1)
    pix = np.unique(pr * size + pc).astype(np.uint32)
    out_walls.append(dict(id=w["id"], name=w["name"], canyon=w["canyon"], aspect=dj["aspect"], n=dj["n"], **({"rough": True} if w.get("rough") else {}),
                          lx=round(float(pc.mean()) / size, 4), ly=round(float(pr.mean()) / size, 4),
                          pix=b64(pix), year=dj["year"], year80=dj["year80"], year90=dj["year90"]))
json.dump(dict(region=REG["name"], lat=REG["lat"], lon=REG["lon"], res=RES, size=size, zmin=zmin,
               z=b64(np.round((zp - zmin) * 10).astype(np.uint16)),
               hzc=b64(np.clip(np.round(hzc * 2.5), 0, 255).astype(np.uint8)), walls=out_walls),
          open("web/walls/overview.json", "w"))
print("overview", size, "px at", RES, "m =", size * RES, "m square;", len(out_walls), "walls")
