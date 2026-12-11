"""Scratch, 2026-12-11: as rw004_pairs_grid.py, but only the pair at the route's top holds the aim (the two pairs are 26 m
apart, too close to give the roll); the roll is the one with the best skyline. Keeps positions whose traced foot lands
at 1785 to 1810 m (the base bench is at about 1797 m). Run: .venv/bin/python tools/route_match/scratch/rw004_anchor_grid.py [step] [fov] [box]"""
import sys, json, numpy as np
a = sys.argv[1:]; step = float(a[0]) if a else 5.0; FOV = float(a[1]) if len(a) > 1 else 33.4
box = [float(v) for v in (a[2] if len(a) > 2 else "635380,3997200,635620,3997440").split(",")]
sys.argv = ["pick", "data/photos/trip-reports/juniper/rainbow-wall/004_overlay-rainbow-wall-1.jpg", "rw-004"]
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
d = json.load(open(K.OUT)); q = d["pairs"][0]; P = np.array([[q["X"], q["Y"], q["Z"]]]); px = np.array([[q["px"], q["py"]]]); P2 = np.array([[d["pairs"][1][k] for k in "XYZ"]]); px2 = np.array([d["pairs"][1]["px"], d["pairs"][1]["py"]])
T = np.array(d["traces"]["The Original Route"], float); Bl = np.array(d["traces"]["The Original Route belays"], float); pts = np.vstack([T[:1], Bl])
pub = {0: 43, 1: 24, 2: 21, (3, 4): 40, 5: 21, 9: 21, 10: 18, 11: 24, 12: 27}
def cast(p, uv):
    C, f, rt, up, fl = K.basis(p); dd = f * fl + rt * ((uv[0] + 0.5) / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - (uv[1] + 0.5) / K.PH); dd /= np.linalg.norm(dd)
    t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0); return None if t < 0 else C + dd * (t + K.NEAR)
out = []
for x in np.arange(box[0], box[2] + 1, step):
    for y in np.arange(box[1], box[3] + 1, step):
        v = P[0] - np.array([x, y, K.ground(x, y) + 1.6])
        if np.hypot(v[0], v[1]) < 60: continue
        best = None
        for roll in np.arange(-3, 9.1, 1.5):
            p0 = np.array([x, y, np.degrees(np.arctan2(v[0], v[1])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))), roll, FOV, 0, 0, 1.6])
            def res(t):
                p = p0.copy(); p[[2, 3]] = t; uv, zc = K.project(p, P); return (uv - px).ravel() if zc[0] > 1 else np.array([3000.0, 3000.0])
            r = optimize.least_squares(res, p0[[2, 3]], x_scale=[2, 2], max_nfev=60); p = p0.copy(); p[[2, 3]] = r.x
            if np.abs(r.fun).max() > 3: continue
            F = cast(p, pts[0])
            if F is None or not 1785 < F[2] < 1810: continue
            sk = float(np.median(np.abs(K.sky_err(p))))
            if best is None or sk < best[0]: best = (sk, p)
        if best is None: continue
        sk, p = best; W = [cast(p, uv) for uv in pts]
        if any(w is None for w in W): continue
        W = np.array(W); ch = np.linalg.norm(np.diff(W, axis=0), axis=1); e2 = float(np.hypot(*(K.project(p, P2)[0][0] - px2)))
        err = float(np.mean([abs((ch[k] if isinstance(k, int) else ch[k[0]] + ch[k[1]]) - m) / m for k, m in pub.items()]))
        out.append(dict(p=[float(t) for t in p], sky=sk, pair2_px=e2, foot=[float(t) for t in W[0]], chords=[float(t) for t in ch], err=err))
print(len(out), "positions with the foot on the bench"); out.sort(key=lambda o: o["sky"])
for o in out[:30]:
    p = o["p"]; print(f"--cam {p[0]:.0f},{p[1]:.0f},{p[2]:.2f},{p[3]:.2f},{p[4]:.1f},{p[5]:.1f}  skyline {o['sky']:.0f} px, second pair {o['pair2_px']:.0f} px, foot {o['foot'][0]:.0f},{o['foot'][1]:.0f} z {o['foot'][2]:.0f}, total {sum(o['chords']):.0f} m, pitch error {100 * o['err']:.0f} %, chords {[round(c) for c in o['chords']]}")
json.dump(out, open("data/photos/scratch/rw-004-anchor.json", "w"))
