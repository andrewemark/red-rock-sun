"""Is a registered photo's route line where the rock says it should be? Two checks that need no clicked pairs, for a route
that follows a feature the lidar shows. Run from the repo root:
  python tools/route_match/control.py <photo> <id> "<route>" [--from <belay n>] [--to <belay n>] [--turn <px>] [--terrain pine-creek]
Reads the camera and the route's trace (and its belays) from pipeline/photos/<id>.json; --from/--to limit the stretch
(belay numbers from the photo; 0 = the foot).
- **Corner or chimney:** across the line, every 15 px along it, the rock's distance from the camera is read from 60 px left
  to 180 px right. A corner is a step in that distance; printed: how far from the line the step sits (pixels and
  metres, median and quartiles). A steady offset means the photo's aim is off sideways by that much.
- **Arete or rim:** how many of the trace's sight lines pass the rim into the air (land more than 10 m beyond the distance
  the line was running at), with the trace moved 0 to 66 px left and right. The fewest within 36 px marks where the line is on rock
  (a few always remain where the route really steps back onto a ledge).
--turn <px> writes the correction: the camera's aim is turned so the trace lands <px> to the right (negative: left) of
where it does now, and a note is added to the file's `error`. Then run cast.py again, and rebuild the wall.
Brownstone Wall, 2026-12-09: The Nightcrawler's corner was a steady 70 px (4.5 m) right of its line; Armatron's arete
wanted 15 px (2.6 m) left. Both were inside the fit's 2 to 6 m spread, and both were visible to the owner on the page."""
import sys, json, numpy as np
a = sys.argv[1:]; photo, pid, route = a[0], a[1], a[2]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
sys.argv = ["pick", photo, pid, "--no-skyline"] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
d = json.load(open(K.OUT)); p = d["p"]; C, f, rt, up, fl = K.basis(p); ifov = p[5] / K.PH
if opt("--turn") is not None:
    px = float(opt("--turn")); p[2] += px * ifov; e = d.get("error") if isinstance(d.get("error"), dict) else {}; e.setdefault("turned", []).append(f"aim turned {px * ifov:+.2f} degrees ({px:+.0f} px) after control.py on {route}")
    d["error"] = e; json.dump(d, open(K.OUT, "w"), indent=1); sys.exit(f"aim turned {px * ifov:+.2f} degrees; now run cast.py and rebuild")
def dist(px, py):
    dd = f * fl + rt * ((px + .5) / K.PH - .5 * K.ASP - p[6]) + up * (.5 + p[7] - (py + .5) / K.PH); dd /= np.linalg.norm(dd); t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0); return t + K.NEAR if t > 0 else np.nan
T = np.array(d["traces"][route], float); Bl = np.array(d["traces"].get(route + " belays", []), float).reshape(-1, 2)
s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; at = lambda k: 0.0 if k == 0 else s[np.hypot(T[:, 0] - Bl[k - 1, 0], T[:, 1] - Bl[k - 1, 1]).argmin()]
lo, hi = at(int(opt("--from", 0))), (at(int(opt("--to"))) if opt("--to") else s[-1])
samp = lambda step: (lambda q: np.stack([np.interp(q, s, T[:, 0]), np.interp(q, s, T[:, 1])], 1))(np.arange(lo, hi, step))
mpp = np.nanmedian([dist(x, y) for x, y in samp(60)]) * np.radians(ifov); offs = np.arange(-60, 181, 4); R = []
for x, y in samp(15.0):
    pr = np.array([dist(x + o, y) for o in offs]); sm = np.convolve(pr, np.ones(5) / 5, "same"); a_, b_ = np.nanmedian(pr[:10]), np.nanmedian(pr[-10:])
    if b_ - a_ > 3: R.append((offs[np.argmax(sm > (a_ + b_) / 2)], b_ - a_))
print(f"{route}: about {mpp:.2f} m per photo pixel")
if len(R) >= 8:
    R = np.array(R); q1, md, q3 = np.percentile(R[:, 0], [25, 50, 75]); print(f"corner: a step of {np.median(R[:, 1]):.0f} m in depth at {len(R)} samples, {md:+.0f} px ({md * mpp:+.1f} m) from the line, quartiles {q1:+.0f} to {q3:+.0f} px  (to put the line on it: --turn {md:.0f})")
else: print("corner: no steady step in depth beside this stretch")
P = samp(3.0); out = []
for sh in range(-66, 67, 6):
    D = np.array([dist(x + sh, y) for x, y in P]); base = D[0]; n = 0
    for v in D[1:]:
        if v - base > 10: n += 1
        else: base = v
    out.append((sh, n))
near = [t for t in out if abs(t[0]) <= 36]; best = min(near, key=lambda t: (t[1], abs(t[0])));   # further than 36 px the trace is on other rock altogether
print("rim: sight lines of", len(P), "that pass the rim, by how far the trace is moved (px):", " ".join(f"{sh:+d}:{n}" for sh, n in out))
print(f"     fewest ({best[1]}) at {best[0]:+d} px ({best[0] * mpp:+.1f} m); now {dict(out)[0]}" + ("" if best[0] == 0 or dict(out)[0] - best[1] < 5 else f"  (to move the line there: --turn {-best[0]})"))
