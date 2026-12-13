"""Scratch, 2026-12-11 (docs/tasks/black-velvet-wall.md), rw004_pairs_grid.py made general: with a few of the owner's pairs
and the field of view held to a range, fit aim, tilt, roll and zoom at every ground position on a fine grid and rank by
pairs plus skyline (photo pixels). Prints the best 12 with each pair's error and writes the best six as
data/photos/scratch/<id>-pairs-grid.json ({"top": [...]}, which spread.py reads).
Run from the repo root: .venv/bin/python tools/route_match/scratch/pairs_grid.py <photo, sky clean> <id> <x0,y0,x1,y1> <step> <fov lo,hi> [--terrain <square>] [--roll 10] [--thin-sky] [--no-sky: rank by the pairs alone, for a photo whose sky the tools cannot read]"""
import sys, json, numpy as np
a = sys.argv[1:]; a_ = list(a); box = [float(v) for v in a[2].split(",")]; step = float(a[3]); flo, fhi = [float(v) for v in a[4].split(",")]
NOSKY = "--no-sky" in a
ROLL = float(a[a.index("--roll") + 1]) if "--roll" in a else 10.0
sys.argv = ["pick", a[0], a[1]] + (["--terrain", a[a.index("--terrain") + 1]] if "--terrain" in a else [])
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
if "--thin-sky" in a_:                                                   # a thin strip of sky painted (70, 110, 200) on the copy: pick.py's sky_mask() does not read it (under 2 % of the frame); read the paint itself
    A_ = np.asarray(K.IM).astype(int)[..., :3]; blue = np.abs(A_ - np.array([70, 110, 200])).sum(-1) < 60; cols = np.linspace(0, K.PW - 1, K.NCOL).astype(int); rows = np.full(K.NCOL, np.nan)
    for k_, c_ in enumerate(cols):
        ns = np.nonzero(~blue[:, c_])[0]
        if blue[:6, c_].all() and len(ns) and ns[0] > 12: rows[k_] = ns[0] / K.PH
    K.SKY = rows; K.SKYOK = np.isfinite(rows); print(int(K.SKYOK.sum()), "skyline columns")
d = json.load(open(K.OUT)); P = np.array([[q["X"], q["Y"], q["Z"]] for q in d["pairs"]]); px = np.array([[q["px"], q["py"]] for q in d["pairs"]]); out = []
for x in np.arange(box[0], box[2] + 0.1, step):
    for y in np.arange(box[1], box[3] + 0.1, step):
        v = P.mean(0) - np.array([x, y, K.ground(x, y) + 1.6])
        p0 = np.array([x, y, np.degrees(np.arctan2(v[0], v[1])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))), 0, (flo + fhi) / 2, 0, 0, 1.6])
        def res(q):
            p = p0.copy(); p[[2, 3, 4, 5]] = q; uv, zc = K.project(p, P); return np.where(zc[:, None] > 1, uv - px, 3000.0).ravel()
        r = optimize.least_squares(res, p0[[2, 3, 4, 5]], bounds=([-720, -30, -ROLL, flo], [720, 89, ROLL, fhi]), x_scale=[2, 2, 1, 3], max_nfev=100)
        p = p0.copy(); p[[2, 3, 4, 5]] = r.x; each = np.hypot(*(K.project(p, P)[0] - px).T); sk = np.abs(K.sky_err(p)) if NOSKY is False else np.zeros(1)
        out.append((float(np.sqrt((each ** 2).mean())) + float(np.median(sk)), float(np.median(sk)), each, p, float(K.B.slope[int(K.Y0 - y), int(x - K.X0)])))
out.sort(key=lambda t: t[0])
for sc, sk, each, p, sl in out[:12]: print(f"{p[0]:.0f},{p[1]:.0f} yaw {p[2]:.2f} pitch {p[3]:.2f} roll {p[4]:+.2f} fov {p[5]:.2f} ground {sl:.0f} deg: pairs {[round(float(t), 1) for t in each]} px, skyline {sk:.1f} px, score {sc:.1f}")
print("worst of the grid:", round(out[-1][0], 1), " median:", round(out[len(out) // 2][0], 1))
json.dump({"top": [[float(t) for t in o[3]] for o in out[:6]]}, open(f"data/photos/scratch/{a[1]}-pairs-grid.json", "w"))
