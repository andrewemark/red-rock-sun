"""One map per canyon for the viewer's map pages -> web/walls/<canyon>/overview.json.

Each contains a DEM of a square box around the canyon's built faces (north up; 4 m cells, 2 m when the box is under
1.3 km), the skyline beyond the box seen from its centre, and per face: its points as map pixel indices, a label
anchor, and its precomputed year maps. Run after build_walls.py.
  python pipeline/build_overview.py [<canyon> ...]      (nothing named = every canyon)
"""
import sys, json, base64, numpy as np, rasterio, model
from scipy import ndimage
from pyproj import Transformer

REGION, CANYONS = model.load()
tr = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True)
to_ll = Transformer.from_crs("EPSG:26911", "EPSG:4326", always_xy=True)
b64d = lambda s, t: np.frombuffer(base64.b64decode(s), t)
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
_sq = {}

def terrain(name):
    """The two elevation grids of a terrain square, read once per run."""
    if name not in _sq:
        REG = REGION["terrain"][name]
        L = rasterio.open(REG["local_dem"]); z = L.read(1).astype(np.float64)
        F = rasterio.open(REG["far_dem"]); zf = F.read(1).astype(np.float64)
        _sq[name] = (np.where(np.isfinite(z), z, np.nanmean(z)), L.transform, np.where(np.isfinite(zf), zf, np.nanmean(zf)), F.transform)
    return _sq[name]

def overview(c):
    walls = []
    for w in c["faces"]:
        if w.get("draft"): continue                                  # not on the map until published
        try: d = json.load(open(f"web/walls/{c['id']}/{w['id']}.json"))
        except FileNotFoundError: continue
        ax, ay = tr.transform(w.get("lon", d["lon"]), w.get("lat", d["lat"]))   # faces made from routes get their anchor in the build
        walls.append((w, d, ax + b64d(d["px"], np.float32), ay + b64d(d["py"], np.float32)))
    if not walls: print(c["id"], "has no built faces: no map"); return
    z, T, zf, TF = terrain(c["terrain"]); n = z.shape[0]
    X = np.concatenate([x for *_, x, _ in walls]); Y = np.concatenate([y for *_, y in walls])
    cx, cy = (X.min() + X.max()) / 2, (Y.min() + Y.max()) / 2
    half = min(n / 2 - 20, max(X.max() - X.min(), Y.max() - Y.min()) / 2 + 350)
    RES = 2 if half < 650 else 4; half = int(half // 4 * 4)
    col0, row0 = (int(np.clip(v, half + 2, n - half - 2)) for v in ~T * (cx, cy))   # the box stays inside the terrain square
    zp = ndimage.uniform_filter(z, RES)[row0 - half:row0 + half:RES, col0 - half:col0 + half:RES]
    size = zp.shape[0]; zmin = float(np.floor(zp.min()))
    ox, oy = T * (col0 - half, row0 - half)                          # top-left corner of the map grid (UTM)
    cx, cy = T * (col0, row0); lon, lat = to_ll.transform(cx, cy)

    # skyline beyond the box from its centre (far DEM only), 1-degree steps
    d = np.geomspace(half * 1.1, 21000, 200); curv = d ** 2 / (2 * 6371000) * 0.87
    az = np.radians(np.arange(360)); z0 = float(z[row0, col0]) + 2
    xs = cx + np.sin(az)[:, None] * d; ys = cy + np.cos(az)[:, None] * d
    cc, rr = ~TF * (xs, ys)
    zz = ndimage.map_coordinates(zf, [rr - 0.5, cc - 0.5], order=1, mode="nearest") - curv
    hzc = np.degrees(np.arctan2(zz - z0, d)).max(1)

    out_walls = []
    for w, dj, x, y in walls:
        pc = np.clip(((x - ox) / RES).astype(int), 0, size - 1); pr = np.clip(((oy - y) / RES).astype(int), 0, size - 1)
        pix = np.unique(pr * size + pc).astype(np.uint32)
        out_walls.append(dict(id=w["id"], name=w["name"], aspect=dj["aspect"], n=dj["n"], **({"rough": True} if w.get("rough") else {}), **({"detailed": True} if model.detailed(dj) else {}),
                              lx=round(float(pc.mean()) / size, 4), ly=round(float(pr.mean()) / size, 4),
                              pix=b64(pix), year=dj["year"], year80=dj["year80"], year90=dj["year90"]))
    json.dump(dict(id=c["id"], name=c["name"], lat=round(lat, 5), lon=round(lon, 5), res=RES, size=size, zmin=zmin,
                   z=b64(np.round((zp - zmin) * 10).astype(np.uint16)),
                   hzc=b64(np.clip(np.round(hzc * 2.5), 0, 255).astype(np.uint8)), walls=out_walls),
              open(f"web/walls/{c['id']}/overview.json", "w"))
    print(c["id"], "map", size, "px at", RES, "m =", size * RES, "m square;", len(out_walls), "walls")

if __name__ == "__main__":
    names = sys.argv[1:]; unknown = set(names) - {c["id"] for c in CANYONS}
    if unknown: raise SystemExit(f"no canyon called {sorted(unknown)}")
    for c in CANYONS:
        if not names or c["id"] in names: overview(c)
