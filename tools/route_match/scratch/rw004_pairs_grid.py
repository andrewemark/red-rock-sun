"""Scratch, 2026-12-11 (docs/tasks/rainbow-wall-original-route.md): with the owner's pairs at the top of The Original Route
and the field of view held, fit aim, tilt and roll at every ground position, then cast the traced foot and the thirteen
belays and print foot height, pitch chords against the published lengths and the skyline. Writes data/photos/scratch/rw-004-grid.json.
Run from the repo root: .venv/bin/python tools/route_match/scratch/rw004_pairs_grid.py [step=5] [fov=33.4] [box] [pairs to fit, e.g. 1,2,3] [largest pair error kept, px]"""
import sys, json, numpy as np
a = sys.argv[1:]; step = float(a[0]) if a else 5.0; FOV = float(a[1]) if len(a) > 1 else 33.4
box = [float(v) for v in (a[2] if len(a) > 2 else "635380,3997200,635620,3997440").split(",")]
sys.argv = ["pick", "data/photos/trip-reports/juniper/rainbow-wall/004_overlay-rainbow-wall-1.jpg", "rw-004"]
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
USE = [int(v) - 1 for v in (a[3] if len(a) > 3 else "1,2").split(",")]                    # which pairs hold the camera (1-based); the rest are check points
d = json.load(open(K.OUT)); AP = np.array([[q["X"], q["Y"], q["Z"]] for q in d["pairs"]]); Apx = np.array([[q["px"], q["py"]] for q in d["pairs"]]); P = AP[USE]; px = Apx[USE]
T = np.array(d["traces"]["The Original Route"], float); Bl = np.array(d["traces"]["The Original Route belays"], float)
foot = T[0] + (T[4] - T[0]) * 0 ; pts = np.vstack([foot[None], Bl])
pub = {0: 43, 1: 24, 2: 21, (3, 4): 40, 5: 21, 9: 21, 10: 18, 11: 24, 12: 27}
def cast(p, uv):
    C, f, rt, up, fl = K.basis(p); dd = f * fl + rt * ((uv[0] + 0.5) / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - (uv[1] + 0.5) / K.PH); dd /= np.linalg.norm(dd)
    t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0); return None if t < 0 else C + dd * (t + K.NEAR)
out = []
for x in np.arange(box[0], box[2] + 1, step):
    for y in np.arange(box[1], box[3] + 1, step):
        v = P.mean(0) - np.array([x, y, K.ground(x, y) + 1.6])
        if np.hypot(v[0], v[1]) < 60: continue
        p0 = np.array([x, y, np.degrees(np.arctan2(v[0], v[1])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))), 0, FOV, 0, 0, 1.6])
        def res(q):
            p = p0.copy(); p[[2, 3, 4]] = q; uv, zc = K.project(p, P); return np.where(zc[:, None] > 1, uv - px, 3000.0).ravel()
        r = optimize.least_squares(res, p0[[2, 3, 4]], bounds=([-720, -30, -10], [720, 89, 10]), x_scale=[2, 2, 1], max_nfev=100)
        p = p0.copy(); p[[2, 3, 4]] = r.x; pe = float(np.sqrt((r.fun ** 2).mean() * 2))
        if pe > float(a[4] if len(a) > 4 else 25): continue
        allpx = np.hypot(*(K.project(p, AP)[0] - Apx).T)
        W = [cast(p, uv) for uv in pts]
        if any(w is None for w in W): continue
        W = np.array(W); ch = np.linalg.norm(np.diff(W, axis=0), axis=1)
        err = float(np.mean([abs((ch[k] if isinstance(k, int) else ch[k[0]] + ch[k[1]]) - m) / m for k, m in pub.items()]))
        out.append(dict(p=[float(t) for t in p], pairs_px=pe, foot=[float(t) for t in W[0]], chords=[float(t) for t in ch], err=err, allpx=[float(t) for t in allpx], slope=float(K.B.slope[int(K.Y0 - y), int(x - K.X0)])))
print(len(out), "positions fit the pairs")
for o in out: o["sky"] = float(np.median(np.abs(K.sky_err(np.array(o["p"])))))
out.sort(key=lambda o: o["pairs_px"] + o["sky"])                          # both in photo pixels
for o in out[:25]:
    p = o["p"]; sk = o["sky"]
    print(f"{p[0]:.0f},{p[1]:.0f} yaw {p[2]:.1f} pitch {p[3]:.1f} roll {p[4]:+.1f} ground {o['slope']:.0f} deg: pairs {o['pairs_px']:.0f} px (each {[round(t) for t in o['allpx']]}), foot {o['foot'][0]:.0f},{o['foot'][1]:.0f} z {o['foot'][2]:.0f}, total {sum(o['chords']):.0f} m, pitch error {100 * o['err']:.0f} %, skyline {sk:.0f} px, chords {[round(c) for c in o['chords']]}")
json.dump(out, open("data/photos/scratch/rw-004-grid.json", "w"))
