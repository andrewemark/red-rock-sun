"""Carry belay marks from one topo to another that draws the same route without them. Run from the repo root:
  python tools/route_match/line2line.py <id with the belays> <registered id> "<route>" ["<route's name in the registered id>"] [--end-at-last-belay]
For two topos of one route seen from about the same side: one registered to the lidar, its line drawn bare; the other
closer, with the belays marked, but not registered (Rainbow Wall's Bird Hunter Buttress, 2026-12-11: the closer photo has
no readable sky, was taken in other light so its rock did not match the first photo's patch by patch, and its rock edges
alone did not fix its camera). The closer photo's traced line is laid on the registered photo's traced line by a turn, a
zoom and a shift (fitted so every point of the first lies on the second, both feet together, for several guesses of
how far up the registered line the closer one reaches), its belays go with it and are put on the
nearest point of the registered line. Prints how well the two drawings agree after the fit (registered photo's pixels):
they are two drawings by hand, so a few pixels is expected; a belay's place along the route is good to about that.
Writes traces "<route>" (the registered photo's own line) and "<route> belays" into pipeline/photos/<registered id>.json."""
import sys, json, numpy as np
from scipy import optimize
from scipy.spatial import cKDTree
a = [t for t in sys.argv[1:] if not t.startswith("--")]; ib, ia, route = a[:3]; ra = a[3] if len(a) > 3 else route
db = json.load(open(f"pipeline/photos/{ib}.json")); fa = f"pipeline/photos/{ia}.json"; da = json.load(open(fa))
def dense(P):
    P = np.array(P, float); out = [P[:1]]
    for p, q in zip(P[:-1], P[1:]): n = max(1, int(np.hypot(*(q - p)))); out.append(p + (q - p) * np.linspace(0, 1, n + 1)[1:, None])
    return np.vstack(out)
A = dense(da["traces"][ra]); B = dense(db["traces"][route]); BL = np.array(db["traces"][route + " belays"], float); tree = cKDTree(A)
def T(q, P): s, th, tx, ty = q; c, sn = np.cos(th), np.sin(th); return np.c_[s * (c * P[:, 0] - sn * P[:, 1]) + tx, s * (sn * P[:, 0] + c * P[:, 1]) + ty]
la = np.hypot(*np.diff(A, axis=0).T).sum(); lb = np.hypot(*np.diff(B, axis=0).T).sum(); best = None
for frac in np.linspace(0.7, 1.0, 7):                                     # the closer line may stop short of the other's top: try several lengths
    s0 = frac * la / lb; q0 = np.array([s0, 0.0, A[0, 0] - s0 * B[0, 0], A[0, 1] - s0 * B[0, 1]])
    r = optimize.least_squares(lambda q: np.r_[tree.query(T(q, B))[0], 3 * np.hypot(*(T(q, B[:1])[0] - A[0]))], q0, x_scale=[0.05, 0.02, 20, 20], loss="soft_l1", f_scale=3.0,
                               bounds=([0.92 * s0, -0.09, -np.inf, -np.inf], [1.08 * s0, 0.09, np.inf, np.inf]))   # a line shrunk onto a straight piece of the other fits anything: hold the size near what was tried
    d = tree.query(T(r.x, B))[0]
    if best is None or np.mean(d) < best[0]: best = (np.mean(d), r.x, d)
_, q, d = best; bl = T(q, BL); dist, idx = tree.query(bl); order = np.all(np.diff(idx) > 0)
print(f"{route}: the closer line is {q[0]:.3f} x its size on the registered photo, turned {np.degrees(q[1]):+.1f} degrees; after the fit its points lie {np.median(d):.1f} px from the registered line at the median, {np.percentile(d, 90):.1f} at 90 %, {d.max():.1f} at worst; its top reaches {100 * tree.query(T(q, B[-1:]))[1][0] / len(A):.0f} % of the way up the registered line")
print("belays, bottom first: distance from the registered line before being put on it (px): " + ", ".join("%.1f" % v for v in dist) + ("" if order else "   NOT IN ORDER along the line: look at it"))
line = A[: idx[-1] + 1] if "--end-at-last-belay" in sys.argv else A
da["traces"][route] = [[round(float(x), 1), round(float(y), 1)] for x, y in line[::8].tolist() + [line[-1].tolist()]]
da["traces"][route + " belays"] = [[round(float(x), 1), round(float(y), 1)] for x, y in A[idx]]
da["belays_from"] = dict(id=ib, fit=[float(v) for v in q], median_px=float(np.median(d)), p90_px=float(np.percentile(d, 90)))
json.dump(da, open(fa, "w"), indent=1); print("wrote", fa)
