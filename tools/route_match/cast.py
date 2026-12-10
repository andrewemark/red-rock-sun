"""Put the route lines traced on a registered photo onto the rock. Run from the repo root:
  python tools/route_match/cast.py <photo> <id> [--check "<name>=<x>,<y>" ...] [--terrain pine-creek]
Reads the camera and `traces` from pipeline/photos/<id>.json (made on the picking page or by autotrace.py). Each trace is
walked every 3 photo pixels and each pixel's ray is cast into the 1 m lidar. Points where the ray slips past an edge onto
rock far behind (more than 10 m beyond the distance the line was running at; --slip) are put back on the near rock (the nearest
pixel within 40 whose ray hits it; failing that, their own ray at that distance) and counted, and a line that steps more than
30 m at once (the route goes out of sight) is ended there. --steps <n> is for an arete or a ridge of towers seen from
below, where the route itself keeps stepping onto rock further back: a run of n or more points (try 8: 24 px) that stays
behind, each a small move from the last, is taken as the route and not as a slip; shorter runs are slips and go back on
the edge in front. Steps over 12 m are kept, printed, and joined over the ground by the way that loses the least height, over a
notch's high point and not through its bottom (that stretch is out of the camera's sight: the join is not from the photo). n = 8 follows every step; n = 60 keeps the line on the features in
front through runs that graze an edge (the owner's call on Resolution Arete, where 8 sent it 79 m back "in almost a line") (Resolution Arete: without it 569 of 600 points were "put back" up to 190 m in front of the rock). A trace named "<route> belays"
gives one click per belay: the route's pitch lengths are then measured along the rock between them.
Writes pipeline/photos/<id>-lines.json: `lines` (x, y, elevation, bottom first), `pitches` (metres, where belays were
marked) and `belays` (x, y, elevation). Prints each line's length along the rock, where its foot and top are, and how far
each --check point (UTM 11N) is from the nearest line and from its foot: use points that were NOT used in the solve."""
import sys, json, numpy as np
a = sys.argv[1:]; photo, pid = a[0], a[1]
checks = {t.split("=")[0]: [float(v) for v in t.split("=")[1].split(",")] for i, t in enumerate(a) if i and a[i - 1] == "--check"}
sys.argv = ["pick", photo, pid] + (["--terrain", a[a.index("--terrain") + 1]] if "--terrain" in a else []) + ["--no-skyline"]
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import ndimage
d = json.load(open(K.OUT)); p = d["p"]; C, f, rt, up, fl = K.basis(p)
STEPS = int(a[a.index("--steps") + 1]) if "--steps" in a else 0           # see the docstring
SLIP = float(a[a.index("--slip") + 1]) if "--slip" in a else 10.0       # metres beyond the line's running distance that count as a slip
def ray(px, py):
    dd = f * fl + rt * ((px + 0.5) / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - (py + 0.5) / K.PH); dd /= np.linalg.norm(dd)
    t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0)
    return None if t < 0 else np.r_[C + dd * (t + K.NEAR), t + K.NEAR]
def high_way(A, B, pad=25):
    """Between two points of the lidar, the way over the ground that loses the least height (going down costs five times
    its length), inside a box around them: over the high point of a notch, not through its bottom. Points every ~2 m."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    c0, c1 = int(min(A[0], B[0]) - K.X0) - pad, int(max(A[0], B[0]) - K.X0) + pad; r0, r1 = int(K.Y0 - max(A[1], B[1])) - pad, int(K.Y0 - min(A[1], B[1])) + pad
    Z = K.z[r0:r1, c0:c1].astype(float); h, w = Z.shape; idx = np.arange(h * w).reshape(h, w); ii, jj, ww = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1)):
        ys, xs = np.mgrid[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; dz = Z[ys + dy, xs + dx] - Z[ys, xs]
        ii.append(idx[ys, xs].ravel()); jj.append(idx[ys + dy, xs + dx].ravel()); ww.append((np.hypot(dy, dx) + 5.0 * np.maximum(-dz, 0) + 0.3 * np.maximum(dz, 0)).ravel())
    G = coo_matrix((np.concatenate(ww), (np.concatenate(ii), np.concatenate(jj))), shape=(h * w, h * w)).tocsr()
    a_, b_ = idx[int(K.Y0 - A[1]) - r0, int(A[0] - K.X0) - c0], idx[int(K.Y0 - B[1]) - r0, int(B[0] - K.X0) - c0]
    _, pred = dijkstra(G, indices=a_, return_predecessors=True); path = [b_]
    while path[-1] != a_ and pred[path[-1]] >= 0: path.append(pred[path[-1]])
    path = np.array(path[::-1][1:-1]); 
    if len(path) < 2: return np.zeros((0, 2))
    xy = np.c_[path % w + c0 + K.X0 + 0.5, K.Y0 - (path // w + r0) - 0.5]; xy = ndimage.uniform_filter1d(xy, 5, axis=0, mode="nearest")
    return xy[::2]
out = dict(source=f"photo {pid} (camera in {pid}.json); lines traced on the photo and cast into the 1 m lidar by tools/route_match/cast.py",
           fields="lines: x, y, elevation (UTM 11N, m), bottom first; pitches: metres along the rock between the belays marked on the photo; belays: x, y, elevation",
           camera_error=d.get("error"), lines={}, pitches={}, belays={})
for name, T in d.get("traces", {}).items():
    if name.endswith(" belays"): continue
    T = np.array(T, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; q = np.arange(0, s[-1], 3.0); P = np.stack([np.interp(q, s, T[:, 0]), np.interp(q, s, T[:, 1])], 1)
    W = [ray(*xy) for xy in P]; ok = np.array([w is not None for w in W]); W = np.array([w for w in W if w is not None]); P = P[ok]
    slip = np.zeros(len(W), bool); air = slip.copy(); base = W[0, 3]; RAW = W[:, 3].copy(); RING = sorted(((dx, dy) for dx in range(-40, 41, 2) for dy in range(-40, 41, 2) if dx or dy), key=lambda o: o[0] ** 2 + o[1] ** 2)
    for i in range(1, len(W)):                                            # a ray that slips past a rim lands on rock far behind, all at once. The route is on
        if STEPS and W[i, 3] - base > SLIP:                               # --steps: the line stays on the rock behind for STEPS points or more,
            j = i                                                         # each a small move from the last: the route has stepped back, not slipped
            while j + 1 < len(W) and abs(RAW[j + 1] - RAW[j]) <= SLIP and RAW[j + 1] - base > SLIP: j += 1
            if j - i + 1 >= STEPS or j + 1 == len(W): base = W[i, 3]; continue
        if W[i, 3] - base > SLIP:                                         # the near rock: take the nearest photo pixel (within 40) whose ray does hit the near
            slip[i] = True                                                # rock, so the point stays on the rim; failing that, the ray's own point at the
            for dx, dy in RING:                                           # distance the line was running at (in the air just past the rim)
                w2 = ray(P[i, 0] + dx, P[i, 1] + dy)
                if w2 is not None and abs(w2[3] - base) <= SLIP / 2: W[i] = w2; break
            else: W[i, :3] = C + (W[i, :3] - C) / W[i, 3] * base; W[i, 3] = base; air[i] = True
        else: base = W[i, 3]                                              # a line that moves away gradually (3 px at a time) is followed
    if STEPS: W, P, slip = W[~air], P[~air], slip[~air]                  # --steps: a slipped point with no rock in front near it is past the end of that rock: left out, the gap joined below
    keep = [0]
    for i in range(1, len(W)):
        if np.linalg.norm(W[i, :3] - W[keep[-1], :3]) >= 1.5: keep.append(i)
    L = W[keep, :3]; Lp = P[keep]; big = np.nonzero(np.linalg.norm(np.diff(L, axis=0), axis=1) > (12 if STEPS else 30))[0]
    if len(big) and STEPS:                                                 # a kept step is out of the camera's sight: join it over the ground, straight in plan
        parts = []; pp = []; prev = 0
        for k in big:
            xy = high_way(L[k, :2], L[k + 1, :2]); t = np.linspace(0, 1, len(xy) + 2)[1:-1]
            g = np.array([K.ground(x, y) for x, y in xy]); parts += [L[prev:k + 1], np.c_[xy, g]]; pp += [Lp[prev:k + 1], Lp[k] + t[:, None] * (Lp[k + 1] - Lp[k])]; prev = k + 1
        steps_txt = [f"{np.linalg.norm(L[k + 1] - L[k]):.0f} m at {L[k, 2]:.0f} m" for k in big]; L = np.vstack(parts + [L[prev:]]); Lp = np.vstack(pp + [Lp[prev:]]); big = big[:0]
        print(f"{name}: steps onto rock behind kept and joined over the ground (--steps):", steps_txt)
    if False: print(f"{name}: steps onto rock behind kept (--steps):", [f"{np.linalg.norm(L[k + 1] - L[k]):.0f} m at {L[k, 2]:.0f} m" for k in big])
    elif len(big):                                                        # the photo's line steps onto rock far behind (a hidden stretch): the line ends there
        print(f"{name}: a {np.linalg.norm(L[big[0] + 1] - L[big[0]]):.0f} m step at elevation {L[big[0], 2]:.0f} m: line ended there, {len(L) - big[0] - 1} points above it dropped"); L, Lp = L[:big[0] + 1], Lp[:big[0] + 1]
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; out["lines"][name] = L.round(1).tolist()
    print(f"{name}: {len(L)} points, {seg[-1]:.0f} m along the rock, foot {L[0].round(0).tolist()}, top {L[-1].round(0).tolist()}, {int((~ok).sum())} missed, {int(slip.sum())} slipped past an edge and put back on the near rock")
    jump = np.linalg.norm(np.diff(L, axis=0), axis=1)
    if (jump > 12).any(): print("   gaps over 12 m at", [f"{seg[i]:.0f} m ({jump[i]:.0f} m)" for i in np.nonzero(jump > 12)[0]])
    B_ = d["traces"].get(name + " belays")
    if B_:
        ks = sorted({int(np.hypot(Lp[:, 0] - x, Lp[:, 1] - y).argmin()) for x, y in B_ if np.hypot(Lp[:, 0] - x, Lp[:, 1] - y).min() < 30}); ks = [k for k in ks if seg[k] > 3]   # belays on a dropped stretch are left out
        ends = [seg[k] for k in ks] + ([seg[-1]] if seg[-1] - seg[ks[-1]] > 5 else []); out["pitches"][name] = [round(float(v)) for v in np.diff(np.r_[0, ends])]
        out["belays"][name] = L[ks].round(1).tolist(); print("   pitches (m):", out["pitches"][name], " belays at", [round(float(L[k, 2])) for k in ks], "m elevation")
    for cn, (x, y) in checks.items():
        dd = np.hypot(L[:, 0] - x, L[:, 1] - y); k = int(dd.argmin()); print(f"   check {cn}: {dd[k]:.1f} m from the line (at {seg[k]:.0f} m up it), {dd[0]:.1f} m from its foot")
json.dump(out, open(K.OUT.replace(".json", "-lines.json"), "w")); print("saved", K.OUT.replace(".json", "-lines.json"))
