"""Where did the photographer stand? For a photo with a few pairs already picked (even clustered ones, or all on far cliffs).
Run from the repo root:
  python tools/route_match/posgrid.py <photo> <id> [--box x0,y0,x1,y1] [--step 20] [--roll 6] [--terrain pine-creek] [--cliffs] [--fov lo,hi] [--save]
On a grid of ground positions (default: 700 m each way round the saved camera), aim, tilt, roll and zoom are fitted to the
picked pairs at each position, and the position is scored by how well the lidar's skyline then lies on the photo's.
Pairs on distant rock fix the aim and zoom almost whatever the position; the nearer skyline then moves against them as
the position changes (parallax), which is what picks the position out. Prints the best few and writes
data/photos/scratch/<id>-pos-N.jpg (photo with the lidar skyline in yellow, beside the plain lidar view). --save writes
the best camera into pipeline/photos/<id>.json for the picking page (stop the page first)."""
import sys, json, io, os, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
sys.argv = ["pick", a[0], a[1]] + (["--terrain", opt("--terrain")] if "--terrain" in a else [])
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
from PIL import Image, ImageDraw
d = json.load(open(K.OUT)); pairs = [q for q in d["pairs"] if not q.get("hold")]; P = np.array([[q["X"], q["Y"], q["Z"]] for q in pairs]); px = np.array([[q["px"], q["py"]] for q in pairs])
c = d["p"]; box = [float(v) for v in opt("--box", f"{c[0] - 700},{c[1] - 700},{c[0] + 700},{c[1] + 700}").split(",")]; step = float(opt("--step", 20))
EF = K.exif_fov(); flo, fhi = (0.5 * EF, 1.05 * EF) if EF else (5, 90); out = []
if "--fov" in a: flo, fhi = [float(v) for v in opt("--fov").split(",")]      # an uncropped frame has its lens data's field of view: hold it (Rainbow Wall, 2026-12-11)
ROLL = float(opt("--roll", 6)); free = [2, 3, 5] + ([4] if len(P) >= 3 or "--fov" in a else [])
for x in np.arange(box[0], box[2] + 1, step):
    for y in np.arange(box[1], box[3] + 1, step):
        if not (K.X0 + 30 < x < K.X0 + K.z.shape[1] - 30 and K.Y0 - K.z.shape[0] + 30 < y < K.Y0 - 30): continue
        g = K.ground(x, y); v = P.mean(0) - np.array([x, y, g + 1.6])
        if (K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 40 and "--cliffs" not in a) or np.hypot(v[0], v[1]) < 60: continue      # nobody stands on a cliff, unless the photo was taken from a route (--cliffs)
        p0 = np.array([x, y, np.degrees(np.arctan2(v[0], v[1])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))), 0, min(fhi, max(flo, 28.0)), 0, 0, 1.6])
        def res(q):
            p = p0.copy(); p[free] = q; uv, zc = K.project(p, P); return np.where(zc[:, None] > 1, uv - px, 3000.0).ravel()
        lo = np.array([-720, -30, -ROLL, flo]); hi = np.array([720, 89, ROLL, fhi]); ix = [[2, 3, 4, 5].index(i) for i in free]
        r = optimize.least_squares(res, p0[free], bounds=(lo[ix], hi[ix]), x_scale=np.array([2, 2, 1, 3])[ix], max_nfev=100)
        p = p0.copy(); p[free] = r.x; pe = float(np.sqrt((r.fun ** 2).mean() * 2))
        if pe > 40: continue                                               # the pairs cannot be seen like this from here
        sk = np.abs(K.sky_err(p)); out.append((float(np.median(sk)) + pe, float(np.median(sk)), pe, p))
out.sort(key=lambda t: t[0]); os.makedirs("data/photos/scratch", exist_ok=True); shown = []
print(f"{len(out)} positions where the pairs fit; lens data: {'at most %.1f degrees high' % EF if EF else 'none'}")
for sc, sk, pe, p in out:
    if all(np.hypot(p[0] - q[0], p[1] - q[1]) > 60 for q in shown):
        n = len(shown); shown.append(p); print(f"{n}: skyline median {sk:.0f} px, pairs {pe:.0f} px   --cam " + ",".join("%.1f" % v for v in p[:6]), flush=True)
        K.S["cam"] = list(p); K.S["pairs"] = []; K.redraw(); L = Image.open(io.BytesIO(K.S["match"])); ph = K.IM.resize(L.size); dr = ImageDraw.Draw(ph); s = L.height / K.PH; C, f, rt, up, fl = K.basis(p)
        lid = K.sky_rows(K.z, K.X0, K.Y0, C, f, rt, up, fl, 0.0, 0.0, K.ASP, K.NCOL) * K.PH; cols = np.linspace(0, K.PW - 1, K.NCOL)
        dr.line([(cols[k] * s, lid[k] * s) for k in range(K.NCOL)], fill=(255, 255, 0), width=3)
        for (u, v) in px: dr.ellipse([u * s - 5, v * s - 5, u * s + 5, v * s + 5], outline=(0, 255, 0), width=2)
        both = Image.new("RGB", (L.width * 2, L.height)); both.paste(ph, (0, 0)); both.paste(L, (L.width, 0)); both.resize((both.width * 2 // 3, both.height * 2 // 3)).save(f"data/photos/scratch/{a[1]}-pos-{n}.jpg", quality=85)
    if len(shown) == 4: break
if "--save" in a and shown: d["p"] = [float(v) for v in shown[0]]; d["error"] = None; json.dump(d, open(K.OUT, "w"), indent=1); print("saved the best camera to", K.OUT)
