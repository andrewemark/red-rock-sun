"""Propose route traces from the coloured lines drawn on a photo topo, for the picking page to show and the owner to judge.
Run from the repo root:
  python tools/route_match/autotrace.py <photo> <id> "<route name>=<colour>" ... [--box x0,y0,x1,y1] [--bridge px] [--out check.jpg]
colour: red | softred (a see-through red line, paler on light rock) | magenta | green | yellow | blue. For each route: the pixels of that colour (largest connected run, dots and
dashes bridged; --box limits where to look, in photo pixels, to keep titles and legends out; --bridge is how far paint is grown to join pieces, default 1/130 of the height: raise it where belay labels cover the line), the shortest way through them
from the lowest to the highest point, thinned to a click every ~25 px, written to pipeline/photos/<id>.json as
`traces[<route>]` (bottom first). Saturated cyan dots on the line are taken as belays and written as `traces["<route> belays"]`.
Where a line forks, the shorter branch is taken: redo that stretch by hand on the page if the other one is wanted.
Writes a check picture (default data/photos/scratch/<id>-traces.jpg). Stop the picking page first, or it will overwrite the file."""
import sys, json, os, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
a = sys.argv[1:]; photo, pid = a[0], a[1]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
routes = [t.split("=") for t in a[2:] if "=" in t and not t.startswith("--")]
IM = Image.open(photo).convert("RGB"); A = np.asarray(IM).astype(np.float32); r, g, b = A[..., 0], A[..., 1], A[..., 2]; H, W = r.shape
COL = dict(softred=(r > 150) & (r - g > 70) & (np.abs(g - b) < 35) & (r > 1.6 * g), red=(r > 150) & (r > 2.2 * g) & (r > 2.2 * b), magenta=(r > 150) & (b > 150) & (g < 0.55 * np.minimum(r, b)),
           green=(g > 170) & (r < 0.6 * g) & (b < 0.6 * g), yellow=(r > 200) & (g > 200) & (b < 90), blue=(b > 170) & (r < 0.5 * b) & (g < 0.6 * b))
cyan = (r < 90) & (g > 170) & (b > 170)
box = [int(v) for v in opt("--box", f"0,0,{W},{H}").split(",")]; inbox = np.zeros((H, W), bool); inbox[box[1]:box[3], box[0]:box[2]] = True
K = 3                                                                     # work at a third of the photo's size
out = json.load(open(f"pipeline/photos/{pid}.json")) if os.path.exists(f"pipeline/photos/{pid}.json") else {}
tr = out.setdefault("traces", {}); chk = IM.copy(); dr = ImageDraw.Draw(chk)
for name, col in routes:
    m = COL[col] & inbox; m = ndimage.binary_opening(m, iterations=1)
    big = ndimage.binary_dilation(m, iterations=int(opt("--bridge", max(6, H // 130)))); lab, n = ndimage.label(big); sz = ndimage.sum(m, lab, range(1, n + 1)); big = lab == 1 + int(np.argmax(sz))
    s = big[::K, ::K]; ys, xs = np.nonzero(s); idx = -np.ones(s.shape, int); idx[ys, xs] = np.arange(len(ys)); core = ndimage.binary_dilation(m, iterations=2)[::K, ::K]
    ii, jj, ww = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        y2, x2 = ys + dy, xs + dx; ok = (y2 < s.shape[0]) & (x2 >= 0) & (x2 < s.shape[1]); k2 = np.where(ok, idx[np.clip(y2, 0, s.shape[0] - 1), np.clip(x2, 0, s.shape[1] - 1)], -1); ok &= k2 >= 0
        cost = np.hypot(dy, dx) * np.where(core[ys, xs] & core[np.clip(y2, 0, s.shape[0] - 1), np.clip(x2, 0, s.shape[1] - 1)], 1.0, 6.0)   # off the paint (bridged gaps) costs more
        ii += list(np.nonzero(ok)[0]); jj += list(k2[ok]); ww += list(cost[ok])
    G = coo_matrix((ww + ww, (ii + jj, jj + ii)), shape=(len(ys), len(ys))).tocsr()
    onp = np.nonzero(core[ys, xs])[0]; lo = onp[np.argmax(ys[onp])]; hi = onp[np.argmin(ys[onp])]
    _, pred = dijkstra(G, indices=lo, return_predecessors=True); path = [hi]
    while path[-1] != lo and pred[path[-1]] >= 0: path.append(pred[path[-1]])
    P = np.array([[xs[k] * K + 1.0, ys[k] * K + 1.0] for k in path[::-1]]); P = ndimage.uniform_filter1d(P, 9, axis=0, mode="nearest")
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; keep = np.searchsorted(d, np.arange(0, d[-1], 25.0)); keep = np.unique(np.r_[keep, len(P) - 1]); T = P[keep]
    tr[name] = T.round(1).tolist(); dr.line([tuple(p) for p in T], fill=(0, 255, 255), width=4)
    cl, nc = ndimage.label(ndimage.binary_closing(cyan, iterations=2)); bel = []
    for c in ndimage.center_of_mass(cyan, cl, range(1, nc + 1)):
        dd = np.hypot(P[:, 0] - c[1], P[:, 1] - c[0]); k = int(dd.argmin())
        if dd[k] < 14 and (not bel or all(abs(d[k] - d[q]) > 40 for q in bel)): bel.append(k)
    bel.sort(); tr[name + " belays"] = P[bel].round(1).tolist()
    for q in bel: dr.ellipse([P[q, 0] - 14, P[q, 1] - 14, P[q, 0] + 14, P[q, 1] + 14], outline=(255, 255, 0), width=4)
    print(f"{name}: {len(T)} clicks, {d[-1]:.0f} px long, foot {P[0].round()} top {P[-1].round()}, {len(bel)} belays")
json.dump(out, open(f"pipeline/photos/{pid}.json", "w"), indent=1)
o = opt("--out", f"data/photos/scratch/{pid}-traces.jpg"); chk.thumbnail((1600, 1600)); chk.save(o, quality=88); print("check picture:", o)
