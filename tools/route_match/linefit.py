"""Tie a second photo's camera to a first photo through a route that both draw. Run from the repo root:
  python tools/route_match/linefit.py <photo> <id> "<route>" <lines file of the first photo> <x0,y0,x1,y1: ground to search> <step m>
         [--sky <copy with labels painted out>] [--fov lo,hi] [--terrain pine-creek] [--write]
The first photo's cast line (world points, from its -lines.json) is projected into this photo and should fall on this
photo's own drawing of the same route (`traces[<route>]` in pipeline/photos/<id>.json). At each ground position aim, tilt,
roll and zoom are fitted to the skyline (as standpoint.py) plus that distance in pixels. For a far telephoto whose skyline
fit leaves the foot of the wall loose (Mt. Wilson photo 015: right at the skyline, 30 m off 300 m lower, because nothing in
farfit.py's edge score held the camera's place sideways). It assumes both drawings mean the same line on the rock: check
the result with localshift.py and proof.py, which do not use the route. --write puts the best camera in <id>.json."""
import sys, json, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid, route, lf = a[0], a[1], a[2], a[3]; box = [float(v) for v in a[4].split(",")]; step = float(a[5]); flo, fhi = [float(v) for v in opt("--fov", "3,90").split(",")]
sys.argv = ["pick", opt("--sky", photo), pid] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
d = json.load(open(K.OUT)); p0 = np.array(d["p"], float); T = np.array(d["traces"][route], float); L = np.array(json.load(open(lf))["lines"][route], float)[::3]
s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; q = np.arange(0, s[-1], 2.0); TD = np.stack([np.interp(q, s, T[:, 0]), np.interp(q, s, T[:, 1])], 1)   # this photo's drawing, every 2 px
def line_px(p):
    uv, zc = K.project(p, L); return np.sqrt(((uv[:, None, :] - TD[None]) ** 2).sum(2)).min(1)
def ends_px(p):
    uv, _ = K.project(p, L[[0, -1]]); return np.hypot(*(uv - TD[[0, -1]]).T)
def cost(q, bse):
    if not (flo <= q[3] <= fhi): return 1e3
    p = bse.copy(); p[2:6] = q; return float(np.minimum(np.abs(K.sky_err(p)), 40).mean() + 2.0 * np.minimum(line_px(p), 60).mean() + 0.5 * np.minimum(ends_px(p), 80).mean())
tgt = L.mean(0); res = []
for x in np.arange(box[0], box[2] + .1, step):
    for y in np.arange(box[1], box[3] + .1, step):
        bse = np.array([x, y, 0, 0, 0, 0, 0, 0, 1.6]); v0 = tgt - K.basis(p0)[0]; v1 = tgt - np.array([x, y, K.ground(x, y) + 1.6]); s0 = np.array(p0[2:6])
        s0[0] += np.degrees(np.arctan2(v1[0], v1[1]) - np.arctan2(v0[0], v0[1])); s0[1] += np.degrees(np.arctan2(v1[2], np.hypot(*v1[:2])) - np.arctan2(v0[2], np.hypot(*v0[:2])))
        s0[3] = min(max(s0[3] * np.linalg.norm(v0) / np.linalg.norm(v1), flo + .05), fhi - .05)
        sim = np.vstack([s0] + [s0 + np.array([0.3, 0.3, 0.5, 0.4]) * np.eye(4)[i] for i in range(4)])
        r = optimize.minimize(cost, s0, args=(bse,), method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=3e-3, fatol=1e-3, maxiter=400)); p = bse.copy(); p[2:6] = r.x; res.append((r.fun, p))
res.sort(key=lambda t: t[0])
for c, p in res[:10]:
    print(f"cost {c:.2f}  skyline {np.median(np.abs(K.sky_err(p))):.1f} px  line {np.median(line_px(p)):.1f} px median, {line_px(p).max():.1f} max; foot, top {ends_px(p).round(1).tolist()}   --cam " + ",".join("%.2f" % v for v in p[:6]))
print(f"as it was: skyline {np.median(np.abs(K.sky_err(p0))):.1f} px  line {np.median(line_px(p0)):.1f} px median, {line_px(p0).max():.1f} max; foot, top {ends_px(p0).round(1).tolist()}")
json.dump(dict(p=[float(v) for v in res[0][1]], top=[[float(v) for v in t[1]] for t in res[:6]]), open(f"data/photos/scratch/{pid}-linefit.json", "w"))
if "--write" in a: d["p"] = [float(v) for v in res[0][1]]; json.dump(d, open(K.OUT, "w"), indent=1); print("camera written to", K.OUT)
