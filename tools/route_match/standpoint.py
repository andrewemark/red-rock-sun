"""Where was a photo taken from, with no clicked pairs? For a photo with sky behind the rock and a route whose foot is in
the frame. Run from the repo root:
  python tools/route_match/standpoint.py <photo> <id> <x0,y0,x1,y1: ground to search> <step m> --foot <px,py> --near <x,y>[,<m>=60]
         [--fov 30,75] [--roll 5] [--pitch 18,28,38] [--terrain pine-creek]
At each ground position of the grid (not on cliffs) the aim, tilt, roll and zoom are fitted to the photo's skyline from
several starts, with one extra condition: the sight line through the route's foot in the photo (--foot, photo pixels)
must land within <m> metres of a known point (--near, UTM 11N: the wall's map point or the route database's start).
That condition is what removes the look-alike cameras a skyline alone finds (Brass Wall, 2026-12-10: no clear winner
without it, 19 px everywhere; with it one cluster 30 m across at 2 to 3 px).
Prints the best positions as cameras (x,y,yaw,pitch,roll,vfov). Use the best as the rough camera for gullyfit.py or
edgefit.py; it is a starting point, not the registration. Search coarse first (20 m), then 10 m round the best.
<photo> must have nothing drawn on its sky: paint a title out of a copy in data/photos/scratch/ and pass the copy."""
import sys, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
box = [float(v) for v in a[2].split(",")]; step = float(a[3]); FOOT = [float(v) for v in opt("--foot").split(",")]; nr = [float(v) for v in opt("--near").split(",")]
PIN = np.array(nr[:2]); RAD = nr[2] if len(nr) > 2 else 60.0; flo, fhi = [float(v) for v in opt("--fov", "30,75").split(",")]; ROLL = float(opt("--roll", 5)); PITS = [float(v) for v in opt("--pitch", "18,28,38").split(",")]
sys.argv = ["pick", a[0], a[1]] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
def ray_hit(p, px, py):
    C, f, rt, up, fl = K.basis(p); d = f * fl + rt * (px / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - py / K.PH); d /= np.linalg.norm(d)
    t = K.hits(K.z, K.X0, K.Y0, C + d * K.NEAR, d, 4000.0); return None if t < 0 else C + d * (t + K.NEAR)
def score(p):
    e = np.abs(K.sky_err(p)); h = ray_hit(p, *FOOT); fd = 500.0 if h is None else float(np.hypot(*(h[:2] - PIN)))
    return float(np.mean(np.minimum(e, 60))) + max(0.0, fd - RAD) * 0.5, float(np.median(e)), fd
out = []; print(int(K.SKYOK.sum()), "skyline columns", flush=True)
for x in np.arange(box[0], box[2] + 1, step):
    for y in np.arange(box[1], box[3] + 1, step):
        ins = K.X0 + 30 < x < K.X0 + K.z.shape[1] - 30 and K.Y0 - K.z.shape[0] + 30 < y < K.Y0 - 30    # outside the 1 m square the camera stands on the far grid
        if ins and K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 45: continue
        best = None; yaw0 = np.degrees(np.arctan2(PIN[0] - x, PIN[1] - y)) % 360
        for fov in (np.linspace(flo + 6, fhi - 9, 4) if fhi - flo > 16 else [0.5 * (flo + fhi)]):   # a narrow range (the lens data's value held): one start in its middle
            for pit in PITS:
                p0 = np.array([x, y, yaw0 + 4, pit, 0, fov, 0, 0, 1.6])
                def cost(q):
                    if not (flo < q[3] < fhi and abs(q[2]) < ROLL): return 1e3
                    p = p0.copy(); p[2:6] = q; return score(p)[0]
                x0 = p0[2:6]; sim = np.vstack([x0] + [x0 + np.array([3, 3, 1.5, 4]) * np.eye(4)[i] for i in range(4)])
                r = optimize.minimize(cost, x0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=0.02, fatol=0.01, maxiter=160))
                if best is None or r.fun < best[0]: p = p0.copy(); p[2:6] = r.x; best = (r.fun, p)
        s = score(best[1]); out.append((s[0], s[1], s[2], best[1]))
out.sort(key=lambda t: t[0])
for sc, med, fd, p in out[:14]: print(f"score {sc:.1f}  skyline median {med:.0f} px  foot {fd:.0f} m from the point   --cam " + ",".join("%.1f" % v for v in p[:6]))
