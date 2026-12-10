"""fit3.py <photo> <id> gully.npz x0,y0,x1,y1 step out.json : at each standpoint fit aim, tilt, roll, zoom to the skyline and to the two gullies beside the buttress"""
import sys, json, numpy as np
a = sys.argv[1:]; G = np.load(a[2]); box = [float(v) for v in a[3].split(",")]; step = float(a[4])
sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
def gul(p, name):
    L3, PH = G[name + " 3d"], G[name + " px"]; uv, zc = K.project(p, L3)
    return np.interp(uv[:, 1], PH[:, 1], PH[:, 0]) - uv[:, 0]            # photo valley minus lidar gully, px, at the gully's own height in the photo
def parts(p): return K.sky_err(p), gul(p, "left chimney"), gul(p, "right corner")
def cost(q, b):
    p = b.copy(); p[2:6] = q; s, l, r = parts(p); return np.minimum(np.abs(s), 40).mean() + np.minimum(np.abs(l), 40).mean() + 0.5 * np.minimum(np.abs(r - 6), 40).mean()
res = []; x0 = np.array([313.8, 29.1, 1.6, 38.7])
for x in np.arange(box[0], box[2] + .1, step):
    for y in np.arange(box[1], box[3] + .1, step):
        if K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 45: continue
        b = np.array([x, y, 0, 0, 0, 0, 0, 0, 1.6]); s0 = x0 + np.array([-(x - 635950) * 0.2 - (y - 3998780) * 0.1, 0, 0, 0])
        sim = np.vstack([s0] + [s0 + np.array([1.0, 1.0, 1.0, 1.5]) * np.eye(4)[i] for i in range(4)])
        r = optimize.minimize(cost, s0, args=(b,), method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=5e-3, fatol=1e-3, maxiter=300))
        p = b.copy(); p[2:6] = r.x; s, l, rr = parts(p); res.append((r.fun, p, float(np.median(np.abs(s))), float(np.median(l)), float(np.median(rr))))
res.sort(key=lambda t: t[0])
for c, p, s, l, r in res[:12]: print(f"cost {c:.2f}  sky {s:.0f} px  left chimney {l:+.1f} px  right corner {r:+.1f} px   cam {p[0]:.0f},{p[1]:.0f} elev {K.ground(p[0], p[1]):.0f}  yaw {p[2]:.2f} pitch {p[3]:.2f} roll {p[4]:.2f} fov {p[5]:.2f}")
json.dump(dict(p=[float(v) for v in res[0][1]], top=[[float(v) for v in r[1]] for r in res[:6]], cost=[float(r[0]) for r in res]), open(a[5], "w"))
