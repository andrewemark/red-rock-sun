"""Put one traced route line on the rock as a single continuous path, for a line that runs along a ramp, a crest or the
edge of a pillar, where cast.py's single sight lines flip between near rock and rock far behind. Run from the repo root:
  python tools/route_match/pathcast.py <photo> <id> "<route>" [--retrace red x0,y0,x1,y1] [--width 5] [--terrain pine-creek]
--retrace <colour> <box>: first replace the route's trace with the centre of the topo's drawn line, pixel by pixel (the
  shortest way from the lowest to the highest paint in the box, kept to the middle of the band; autotrace.py's colours).
  autotrace.py leaves a click every 25 px, which cuts the line's bends, and can run along the band's edge (Rainbow Wall's
  Bird Hunter Buttress, 2026-12-11: the owner saw the cast line "off her line quite a lot in many spots").
Then: the trace is walked every 2 px. At each step every pixel across the line, up to --width px either side of its centre
(see --width below), is a candidate with its own point on the lidar.
One candidate per step is chosen so that the whole path is as short as it can be on the rock (metres between
neighbouring points, a jump beyond 6 m counted five times, plus 0.1 m for each pixel off the centre and --turn metres for each
pixel the offset changes from one step to the next (--turn 2.0: the path comes back to the centre slowly; 0.5 let it hook back in one step), and sky never). Set --width to what the registration is good to in
this photo's pixels (spread.py), not to the drawn line's width: Bird Hunter Buttress's first pitch landed on a pillar's
flank in front, in pieces; 16 px (4 m) to the left it is one 40 m pitch on the wall, the published length. A real step in the route (it goes out of
sight) remains as a jump and is printed. Belays (trace "<route> belays") are put at the nearest step.
Writes the route into pipeline/photos/<id>-lines.json as cast.py does (other routes there are kept) and prints the
length, pitch lengths, how far off the centre the path runs, and any jump over 8 m."""
import sys, json, os, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid, route = a[:3]; R = int(opt("--width", 5)); TURN = float(opt("--turn", 2.0))
sys.argv = ["pick", photo, pid, "--no-skyline"] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from numba import njit, prange
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
d = json.load(open(K.OUT)); p = np.array(d["p"], float); C, f, rt, up, fl = K.basis(p)
if "--retrace" in a:
    i = a.index("--retrace"); col = a[i + 1]; x0, y0, x1, y1 = [int(v) for v in a[i + 2].split(",")]
    A = np.asarray(Image.open(photo).convert("RGB")).astype(np.float32)[y0:y1, x0:x1]; r, g, b = A[..., 0], A[..., 1], A[..., 2]
    M = dict(red=(r > 150) & (r > 2.2 * g) & (r > 2.2 * b), softred=(r > 150) & (r - g > 70) & (np.abs(g - b) < 35) & (r > 1.6 * g), magenta=(r > 150) & (b > 150) & (g < 0.55 * np.minimum(r, b)),
             green=(g > 150) & (g > 1.6 * r) & (g > 1.6 * b), yellow=(r > 180) & (g > 180) & (b < 110), blue=(b > 150) & (b > 1.8 * r) & (b > 1.4 * g))[col]
    M = ndimage.binary_closing(M, iterations=2); lab, n = ndimage.label(M, np.ones((3, 3))); M = lab == (1 + np.argmax(ndimage.sum(M, lab, range(1, n + 1)))); dt = ndimage.distance_transform_edt(M)
    ys, xs = np.nonzero(M); idx = -np.ones(M.shape, int); idx[ys, xs] = np.arange(len(ys)); I = []; J = []; Wt = []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        yy, xx = ys + dy, xs + dx; ok = (yy < M.shape[0]) & (xx >= 0) & (xx < M.shape[1]); ok[ok] &= M[yy[ok], xx[ok]]
        I += [idx[ys[ok], xs[ok]]]; J += [idx[yy[ok], xx[ok]]]; Wt += [np.hypot(dy, dx) * (1 + 30 / (dt[ys[ok], xs[ok]] + dt[yy[ok], xx[ok]]) ** 2)]   # far dearer along the band's edge than down its middle
    I, J, Wt = np.concatenate(I), np.concatenate(J), np.concatenate(Wt); G = coo_matrix((np.r_[Wt, Wt], (np.r_[I, J], np.r_[J, I])), shape=(len(ys),) * 2).tocsr()
    core = dt[ys, xs] >= 0.6 * np.percentile(dt[ys, xs], 90); lo = np.nonzero(core)[0][ys[core].argmax()]; hi = np.nonzero(core)[0][ys[core].argmin()]
    _, pred = dijkstra(G, indices=lo, return_predecessors=True); path = [hi]
    while path[-1] != lo and pred[path[-1]] >= 0: path.append(pred[path[-1]])
    P = np.c_[xs[path[::-1]] + x0 + 0.5, ys[path[::-1]] + y0 + 0.5].astype(float); P = np.c_[ndimage.uniform_filter1d(P[:, 0], 7, mode="nearest"), ndimage.uniform_filter1d(P[:, 1], 7, mode="nearest")]
    d["traces"][route] = [[round(float(x), 1), round(float(y), 1)] for x, y in P[::3].tolist() + [P[-1].tolist()]]; json.dump(d, open(K.OUT, "w"), indent=1)
    print(f"{route}: retraced down the middle of the {col} line: {len(P)} px, foot {P[0].round(0).tolist()}, top {P[-1].round(0).tolist()}, band {2 * np.median(dt[ys[path], xs[path]]):.0f} px wide")
T = np.array(d["traces"][route], float); seg = np.hypot(*np.diff(T, axis=0).T); s = np.r_[0, np.cumsum(seg)]; u = np.arange(0, s[-1], 2.0); P = np.c_[np.interp(u, s, T[:, 0]), np.interp(u, s, T[:, 1])]
tg = np.gradient(ndimage.uniform_filter1d(P, 5, axis=0, mode="nearest"), axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None] + 1e-9; nrm = np.c_[-tg[:, 1], tg[:, 0]]
@njit(parallel=True)
def casts(px, py, z, x0, y0, C, f, rt, up, fl, cx, cy, asp, H):
    out = np.full((len(px), 4), np.nan)
    for i in prange(len(px)):
        dd = f * fl + rt * (px[i] / H - 0.5 * asp - cx) + up * (0.5 + cy - py[i] / H); dd = dd / np.sqrt((dd ** 2).sum()); t = K.hits(z, x0, y0, C + dd * K.NEAR, dd, 5000.0)
        if t > 0: out[i, :3] = C + dd * (t + K.NEAR); out[i, 3] = t + K.NEAR
    return out
ks = np.arange(-R, R + 1); n, m = len(P), len(ks); Q = P[:, None, :] + ks[None, :, None] * nrm[:, None, :]
X = casts(Q[..., 0].ravel(), Q[..., 1].ravel(), K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, K.PH).reshape(n, m, 4); bad = ~np.isfinite(X[..., 3])
node = 0.1 * np.abs(ks)[None, :] + np.where(bad, 1e6, 0.0); turn = TURN * np.abs(ks[None, :] - ks[:, None]); cost = node[0].copy(); back = np.zeros((n, m), int); XX = np.where(bad[..., None], 0.0, X[..., :3])
for i in range(1, n):                                                     # `turn`: a line that is off sideways is off by about the same from one step to the next
    D = np.linalg.norm(XX[i][None, :, :] - XX[i - 1][:, None, :], axis=2); D = D + 4.0 * np.maximum(D - 6.0, 0)     # a jump costs five times its length beyond 6 m
    tot = cost[:, None] + D + turn; back[i] = tot.argmin(0); cost = tot.min(0) + node[i]
k = np.zeros(n, int); k[-1] = cost.argmin()
for i in range(n - 1, 0, -1): k[i - 1] = back[i, k[i]]
W = X[np.arange(n), k, :3]; ok = ~bad[np.arange(n), k]; W, Pk, kk = W[ok], P[ok], ks[k][ok]; keep = [0]
for i in range(1, len(W)):
    if np.linalg.norm(W[i] - W[keep[-1]]) >= 1.5: keep.append(i)
L = W[keep]; Lp = Pk[keep]; sg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; jump = np.linalg.norm(np.diff(L, axis=0), axis=1)
print(f"{route}: {len(L)} points, {sg[-1]:.0f} m along the rock, foot {L[0].round(0).tolist()}, top {L[-1].round(0).tolist()}; the path runs {np.abs(kk).mean():.1f} px from the trace's centre on average, {np.abs(kk).max()} at most (allowed {R}); {int((~ok).sum())} steps saw only sky")
if (jump > 8).any(): print("   jumps over 8 m (the route is out of sight there, or the line is off the rock):", [f"{jump[i]:.0f} m at {L[i, 2]:.0f} m elevation" for i in np.nonzero(jump > 8)[0]])
fn = K.OUT.replace(".json", "-lines.json"); out = json.load(open(fn)) if os.path.exists(fn) else dict(lines={}, pitches={}, belays={})
out["source"] = f"photo {pid} (camera in {pid}.json); lines traced on the photo and put on the 1 m lidar by tools/route_match/cast.py or, as one continuous path, pathcast.py"
out.setdefault("fields", "lines: x, y, elevation (UTM 11N, m), bottom first; pitches: metres along the rock between the belays marked on the photo; belays: x, y, elevation"); out["lines"][route] = L.round(1).tolist()
B_ = d["traces"].get(route + " belays")
if B_:
    ix = sorted({int(np.hypot(Lp[:, 0] - x, Lp[:, 1] - y).argmin()) for x, y in B_ if np.hypot(Lp[:, 0] - x, Lp[:, 1] - y).min() < 30}); ix = [i for i in ix if sg[i] > 3]
    ends = [sg[i] for i in ix] + ([sg[-1]] if sg[-1] - sg[ix[-1]] > 5 else []); out["pitches"][route] = [round(float(v)) for v in np.diff(np.r_[0, ends])]; out["belays"][route] = L[ix].round(1).tolist()
    print("   pitches (m):", out["pitches"][route], " belays at", [round(float(L[i, 2])) for i in ix], "m elevation")
json.dump(out, open(fn, "w")); print("saved", fn)
