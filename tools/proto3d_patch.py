"""Throwaway (3D prototype): cut a 1 m elevation patch round one built face, for web/proto3d.html.
usage: .venv/bin/python tools/proto3d_patch.py pine-creek/dark-shadows [margin_m=120]
Writes web/proto3d-<canyon>-<face>.json: {x0, y0, w, h, zmin, z}. Sample (r, c) is the centre of a lidar cell,
x0 + c metres east and y0 - r metres north of the face's anchor (the same origin as px/py in the wall file);
z is uint16 decimetres above zmin, base64."""
import base64, json, os, sys
import numpy as np, rasterio
from pyproj import Transformer

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
place = sys.argv[1]; margin = int(sys.argv[2]) if len(sys.argv) > 2 else 120
canyon, face = place.split("/")
W = json.load(open(f"{ROOT}/web/walls/{place}.json"))
reg = json.load(open(f"{ROOT}/pipeline/region.json"))
sq = reg["terrain"][json.load(open(f"{ROOT}/pipeline/canyons/{canyon}.json"))["terrain"]]
f32 = lambda k: np.frombuffer(base64.b64decode(W[k]), np.float32)
px, py = f32("px"), f32("py")
ax, ay = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True).transform(W["lon"], W["lat"])
L = rasterio.open(os.path.join(ROOT, sq["local_dem"])); z = L.read(1); T = L.transform; lx0, ly0 = T.c, T.f
# the wall's cells are lidar cell centres: column = x - lx0 - 0.5
c = np.round(ax + px - lx0 - 0.5).astype(int); r = np.round(ly0 - (ay + py) - 0.5).astype(int)
c0, c1 = max(0, c.min() - margin), min(z.shape[1], c.max() + margin + 1)
r0, r1 = max(0, r.min() - margin), min(z.shape[0], r.max() + margin + 1)
zp = z[r0:r1, c0:c1].astype(np.float64); zmin = float(np.floor(zp.min()))
out = dict(x0=float(lx0 + c0 + 0.5 - ax), y0=float(ly0 - r0 - 0.5 - ay), w=int(c1 - c0), h=int(r1 - r0), zmin=zmin,
           z=base64.b64encode(np.round((zp - zmin) * 10).astype(np.uint16).tobytes()).decode())
path = f"{ROOT}/web/proto3d-{canyon}-{face}.json"; json.dump(out, open(path, "w"))
print(path, out["w"], "x", out["h"], "m,", os.path.getsize(path) // 1024, "KB; wall cell offsets from a lidar centre (m):",
      float(np.abs(ax + px - lx0 - 0.5 - c).max()), float(np.abs(ly0 - (ay + py) - 0.5 - r).max()))
