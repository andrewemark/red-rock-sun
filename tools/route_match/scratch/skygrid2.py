"""skygrid2.py <photo> <id> x0,y0,x1,y1 step : skyline fit at each position with the route's foot held within 60 m of the wall pin; many starts"""
import sys, numpy as np
a = sys.argv[1:]; box = [float(v) for v in a[2].split(",")]; step = float(a[3])
sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
PIN = np.array([635784.0, 3998890.0]); FOOT = (328.0, 1048.0); out = []
def ray_hit(p, px, py):
    C, f, rt, up, fl = K.basis(p); d = f * fl + rt * (px / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - py / K.PH); d /= np.linalg.norm(d)
    t = K.hits(K.z, K.X0, K.Y0, C + d * K.NEAR, d, 4000.0); return None if t < 0 else C + d * (t + K.NEAR)
def score(p):
    e = np.abs(K.sky_err(p)); h = ray_hit(p, *FOOT); fd = 500.0 if h is None else float(np.hypot(*(h[:2] - PIN)))
    return float(np.mean(np.minimum(e, 60))) + max(0.0, fd - 60) * 0.5, float(np.median(e)), fd
for x in np.arange(box[0], box[2] + 1, step):
    for y in np.arange(box[1], box[3] + 1, step):
        if K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 45: continue
        g = K.ground(x, y) + 1.6; best = None; yaw0 = np.degrees(np.arctan2(PIN[0] - x, PIN[1] - y)) % 360
        for fov in (36, 46, 56, 66):
          for pit in (18, 28, 38):
            p0 = np.array([x, y, yaw0 + 4, pit, 0, fov, 0, 0, 1.6])
            def cost(q):
                p = p0.copy(); p[2:6] = q
                if not (25 < q[3] < 80 and abs(q[2]) < 5): return 1e3
                return score(p)[0]
            x0 = p0[2:6]; sim = np.vstack([x0] + [x0 + np.array([3, 3, 1.5, 4]) * np.eye(4)[i] for i in range(4)])
            r = optimize.minimize(cost, x0, method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=0.02, fatol=0.01, maxiter=160))
            if best is None or r.fun < best[0]: p = p0.copy(); p[2:6] = r.x; best = (r.fun, p)
        s = score(best[1]); out.append((s[0], s[1], s[2], best[1])); 
out.sort(key=lambda t: t[0])
for sc, med, fd, p in out[:14]: print(f"score {sc:.1f}  sky median {med:.0f} px  foot {fd:.0f} m from pin   " + ",".join("%.1f" % v for v in p[:6]))
