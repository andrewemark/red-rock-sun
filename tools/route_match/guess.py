"""A first camera guess for a photo with sky in it, to start the picking page from. Run from the repo root:
  python tools/route_match/guess.py <photo> <id> <x,y of the wall (UTM 11N)> [--bearings 300,60] [--dist 150,700] [--terrain pine-creek]
On a fan of ground positions in front of the wall (bearing = direction from the wall to the camera), fits aim, roll and
zoom to the photo's skyline and prints the best few as --cam strings, and writes data/photos/scratch/<id>-guess-N.jpg
(photo beside the lidar from that camera) to choose from by eye. A skyline alone can fit a wrong camera: this is a
starting view for picking pairs, never the registration."""
import sys, os, numpy as np
a = sys.argv[1:]; wall = [float(v) for v in a[2].split(",")]; rest = a[3:]
g = lambda k, d: [float(v) for v in rest[rest.index(k) + 1].split(",")] if k in rest else d
BR, DS = g("--bearings", [300, 60]), g("--dist", [150, 700])
sys.argv = ["pick", a[0], a[1]] + [t for i, t in enumerate(rest) if t == "--terrain" or (i and rest[i - 1] == "--terrain")]
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
from PIL import Image
wz = K.ground(*wall); out = []
span = (BR[1] - BR[0]) % 360 or 360
for b in BR[0] + np.arange(0, span + 1, 10):
    for d in np.geomspace(DS[0], DS[1], 7):
        x, y = wall[0] + np.sin(np.radians(b)) * d, wall[1] + np.cos(np.radians(b)) * d
        if not (K.X0 + 30 < x < K.X0 + K.z.shape[1] - 30 and K.Y0 - K.z.shape[0] + 30 < y < K.Y0 - 30): continue
        v = np.array([wall[0] - x, wall[1] - y, wz + 100 - K.ground(x, y)]); yaw = np.degrees(np.arctan2(v[0], v[1])) % 360; pit = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
        best = None
        for fov in (25, 40, 60):
            p0 = np.array([x, y, yaw, pit, 0, fov, 0, 0, 1.6])
            def res(q): p = p0.copy(); p[2:6] = q; return np.clip(K.sky_err(p), -300, 300)
            try: r = optimize.least_squares(res, p0[2:6], bounds=([yaw - 60, -20, -8, 8], [yaw + 60, 80, 8, 100]), x_scale=[2, 2, 1, 3], diff_step=[1e-3] * 4, max_nfev=60)
            except Exception: continue
            if best is None or r.cost < best[0]: p = p0.copy(); p[2:6] = r.x; best = (r.cost, p)
        if best: out.append((float(np.abs(K.sky_err(best[1])).mean()), b % 360, d, best[1])); print("bearing %3.0f dist %4.0f  skyline %5.1f px" % (b % 360, d, out[-1][0]), flush=True)
out.sort(key=lambda t: t[0]); os.makedirs("data/photos/scratch", exist_ok=True)
for n, (e, b, d, p) in enumerate(out[:4]):
    K.S["cam"] = list(p); K.redraw(); import io
    L = Image.open(io.BytesIO(K.S["match"])); ph = K.IM.resize(L.size); both = Image.new("RGB", (L.width * 2, L.height)); both.paste(ph, (0, 0)); both.paste(L, (L.width, 0))
    both.resize((both.width * 2 // 3, both.height * 2 // 3)).save(f"data/photos/scratch/{a[1]}-guess-{n}.jpg", quality=85)
    print("guess %d: skyline %.1f px, bearing %.0f, %.0f m out   --cam %s" % (n, e, b, d, ",".join("%.1f" % v for v in p[:6])))
