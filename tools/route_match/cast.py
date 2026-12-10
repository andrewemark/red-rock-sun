"""Put the route lines traced on a registered photo onto the rock. Run from the repo root:
  python tools/route_match/cast.py <photo> <id> [--check "<name>=<x>,<y>" ...] [--terrain pine-creek] [--foot-down "<route>" ...]
Reads the camera and `traces` from pipeline/photos/<id>.json (made on the picking page or by autotrace.py). Each trace is
walked every 3 photo pixels and each pixel's ray is cast into the 1 m lidar. Points where the ray slips past an edge onto
rock far behind (more than 10 m beyond the distance the line was running at; --slip) are put back on the near rock (the nearest
pixel within 40 whose ray hits it; failing that, their own ray at that distance) and counted, and a line that steps more than
30 m at once (the route goes out of sight) is ended there. A trace named "<route> belays"
gives one click per belay: the route's pitch lengths are then measured along the rock between them.
Writes pipeline/photos/<id>-lines.json: `lines` (x, y, elevation, bottom first), `pitches` (metres, where belays were
marked) and `belays` (x, y, elevation). Prints each line's length along the rock, where its foot and top are, and how far
each --check point (UTM 11N) is from the nearest line and from its foot: use points that were NOT used in the solve.
--foot-down: for a route that starts in a slot or gully behind rock in front of the wall, so the photo's line begins part of
the way up (Inti Watana, 2026-12-10: 298 m cast against 347 m published). The line is carried down the rock's fall line
from its lowest cast point until the rock eases below 50 degrees; `hidden_foot_m` records how much was added unseen."""
import sys, json, numpy as np
a = sys.argv[1:]; photo, pid = a[0], a[1]
checks = {t.split("=")[0]: [float(v) for v in t.split("=")[1].split(",")] for i, t in enumerate(a) if i and a[i - 1] == "--check"}
sys.argv = ["pick", photo, pid] + (["--terrain", a[a.index("--terrain") + 1]] if "--terrain" in a else []) + ["--no-skyline"]
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import ndimage
d = json.load(open(K.OUT)); p = d["p"]; C, f, rt, up, fl = K.basis(p)
DOWN = [t for i, t in enumerate(a) if i and a[i - 1] == "--foot-down"]      # routes whose foot is hidden behind rock in front
SLIP = float(a[a.index("--slip") + 1]) if "--slip" in a else 10.0       # metres beyond the line's running distance that count as a slip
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
    slip = np.zeros(len(W), bool); base = W[0, 3]; RING = sorted(((dx, dy) for dx in range(-40, 41, 2) for dy in range(-40, 41, 2) if dx or dy), key=lambda o: o[0] ** 2 + o[1] ** 2)
    for i in range(1, len(W)):                                            # a ray that slips past a rim lands on rock far behind, all at once. The route is on
        if W[i, 3] - base > SLIP:                                         # the near rock: take the nearest photo pixel (within 40) whose ray does hit the near
            slip[i] = True                                                # rock, so the point stays on the rim; failing that, the ray's own point at the
            for dx, dy in RING:                                           # distance the line was running at (in the air just past the rim)
                w2 = ray(P[i, 0] + dx, P[i, 1] + dy)
                if w2 is not None and abs(w2[3] - base) <= SLIP / 2: W[i] = w2; break
            else: W[i, :3] = C + (W[i, :3] - C) / W[i, 3] * base; W[i, 3] = base
        else: base = W[i, 3]                                              # a line that moves away gradually (3 px at a time) is followed
    keep = [0]
    for i in range(1, len(W)):
        if np.linalg.norm(W[i, :3] - W[keep[-1], :3]) >= 1.5: keep.append(i)
    L = W[keep, :3]; Lp = P[keep]; big = np.nonzero(np.linalg.norm(np.diff(L, axis=0), axis=1) > 30)[0]
    if len(big):                                                          # the photo's line steps onto rock far behind (a hidden stretch): the line ends there
        print(f"{name}: a {np.linalg.norm(L[big[0] + 1] - L[big[0]]):.0f} m step at elevation {L[big[0], 2]:.0f} m: line ended there, {len(L) - big[0] - 1} points above it dropped"); L, Lp = L[:big[0] + 1], Lp[:big[0] + 1]
    if name in DOWN:                                                      # the wall below the lowest point the photo shows, down to where it eases
        gy, gx = np.gradient(ndimage.gaussian_filter(K.z, 1.0)); x, y = L[0, :2]; ext = []
        for _ in range(80):
            r_, c_ = int(K.Y0 - y), int(x - K.X0); g = np.array([gx[r_, c_], -gy[r_, c_]]); sl = np.hypot(*g)
            if np.degrees(np.arctan(sl)) < 50: break
            x -= g[0] / sl; y -= g[1] / sl; ext.append([x, y, K.z[int(K.Y0 - y), int(x - K.X0)]])
        ext = [e for i, e in enumerate(ext) if i % 2 == 1]
        if ext:
            E = np.array(ext[::-1]); hid = float(np.linalg.norm(np.diff(np.vstack([E, L[:1]]), axis=0), axis=1).sum()); L = np.vstack([E, L]); Lp = np.vstack([np.repeat(Lp[:1], len(E), 0), Lp])
            out.setdefault("hidden_foot_m", {})[name] = round(hid, 1); print(f"{name}: foot taken {hid:.0f} m down the rock below the photo's lowest point, to {E[0].round(0).tolist()} (not seen in the photo)")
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
