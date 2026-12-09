"""Put the route lines traced on a registered photo onto the rock. Run from the repo root:
  python tools/route_match/cast.py <photo> <id> [--check "<name>=<x>,<y>" ...] [--terrain pine-creek]
Reads the camera and `traces` from pipeline/photos/<id>.json (made on the picking page or by autotrace.py). Each trace is
walked every 3 photo pixels and each pixel's ray is cast into the 1 m lidar. Points where the ray slips past an edge onto
rock far behind (more than 20 m from its neighbours' distance) are dropped and counted. A trace named "<route> belays"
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
def ray(px, py):
    dd = f * fl + rt * ((px + 0.5) / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - (py + 0.5) / K.PH); dd /= np.linalg.norm(dd)
    t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0)
    return None if t < 0 else np.r_[C + dd * (t + K.NEAR), t + K.NEAR]
out = dict(source=f"photo {pid} (camera in {pid}.json); lines traced on the photo and cast into the 1 m lidar by tools/route_match/cast.py",
           fields="lines: x, y, elevation (UTM 11N, m), bottom first; pitches: metres along the rock between the belays marked on the photo; belays: x, y, elevation",
           camera_error=d.get("error"), lines={}, pitches={}, belays={})
for name, T in d.get("traces", {}).items():
    if name.endswith(" belays"): continue
    T = np.array(T, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; q = np.arange(0, s[-1], 3.0); P = np.stack([np.interp(q, s, T[:, 0]), np.interp(q, s, T[:, 1])], 1)
    W = [ray(*xy) for xy in P]; ok = np.array([w is not None for w in W]); W = np.array([w for w in W if w is not None]); P = P[ok]
    med = ndimage.median_filter(W[:, 3], 15, mode="nearest"); slip = np.abs(W[:, 3] - med) > 20; W, P = W[~slip], P[~slip]
    keep = [0]
    for i in range(1, len(W)):
        if np.linalg.norm(W[i, :3] - W[keep[-1], :3]) >= 1.5: keep.append(i)
    L = W[keep, :3]; Lp = P[keep]; seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; out["lines"][name] = L.round(1).tolist()
    print(f"{name}: {len(L)} points, {seg[-1]:.0f} m along the rock, foot {L[0].round(0).tolist()}, top {L[-1].round(0).tolist()}, {int((~ok).sum())} missed, {int(slip.sum())} slipped")
    jump = np.linalg.norm(np.diff(L, axis=0), axis=1)
    if (jump > 12).any(): print("   gaps over 12 m at", [f"{seg[i]:.0f} m ({jump[i]:.0f} m)" for i in np.nonzero(jump > 12)[0]])
    B_ = d["traces"].get(name + " belays")
    if B_:
        ks = sorted({int(np.hypot(Lp[:, 0] - x, Lp[:, 1] - y).argmin()) for x, y in B_}); ks = [k for k in ks if seg[k] > 3]
        ends = [seg[k] for k in ks] + ([seg[-1]] if seg[-1] - seg[ks[-1]] > 5 else []); out["pitches"][name] = [round(float(v)) for v in np.diff(np.r_[0, ends])]
        out["belays"][name] = L[ks].round(1).tolist(); print("   pitches (m):", out["pitches"][name], " belays at", [round(float(L[k, 2])) for k in ks], "m elevation")
    for cn, (x, y) in checks.items():
        dd = np.hypot(L[:, 0] - x, L[:, 1] - y); k = int(dd.argmin()); print(f"   check {cn}: {dd[k]:.1f} m from the line (at {seg[k]:.0f} m up it), {dd[0]:.1f} m from its foot")
json.dump(out, open(K.OUT.replace(".json", "-lines.json"), "w")); print("saved", K.OUT.replace(".json", "-lines.json"))
