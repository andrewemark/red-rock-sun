import sys, json, numpy as np
src = open("tools/route_match/pick.py").read().split('\nif __name__ == "__main__":')[0]
sys.argv = ["x", "data/photos/trip-reports/pine-creek/red-rocks-2018/007_route-overlay-blade-runner.jpg", "ginger-buttress-007"]; exec(src)
SKY = photo_sky(); SKYOK = np.isfinite(SKY); USE_SKY = True
d = json.load(open(OUT)); p0 = np.array(d["p"]); P = np.array([[q["X"], q["Y"], q["Z"]] for q in d["pairs"]]); px = np.array([[q["px"], q["py"]] for q in d["pairs"]]); n = len(P)
free = [2, 3, 4, 5, 6, 7]; lo = np.array([-720, -30, -12, 4, -0.6, -0.6]); hi = np.array([720, 89, 12, 110, 0.6, 0.6])
def res(q, base):
    p = base.copy(); p[free] = q; uv, zc = project(p, P); return np.concatenate([(uv - px).ravel(), SKYW * np.clip(sky_err(p), -200, 200)])
a = np.radians(p0[2]); fw = np.array([np.sin(a), np.cos(a)]); sd = np.array([np.cos(a), -np.sin(a)]); out = []
for along in (-250, -180, -120, -60, 0, 60, 120, 180):
    for across in (-120, -60, 0, 60, 120):
        b = p0.copy(); b[0] += fw[0] * along + sd[0] * across; b[1] += fw[1] * along + sd[1] * across; b[8] = 1.6
        v = P.mean(0) - np.array([b[0], b[1], ground(b[0], b[1]) + 1.6]); b[2] = np.degrees(np.arctan2(v[0], v[1])) % 360; b[3] = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
        dist0 = np.linalg.norm(P.mean(0)[:2] - p0[:2]); b[5] = p0[5] * dist0 / np.linalg.norm(P.mean(0)[:2] - b[:2])
        r = optimize.least_squares(res, b[free], args=(b,), bounds=(lo, hi), loss="soft_l1", f_scale=15.0, x_scale=[2, 2, 1, 3, 0.03, 0.03], max_nfev=80)
        p = b.copy(); p[free] = r.x; uv, zc = project(p, P); e = np.hypot(*(uv - px).T); sk = np.abs(sky_err(p)).mean(); out.append((r.cost, along, across, np.sqrt((e ** 2).mean()), sk, p.tolist()))
        print(f"along {along:5d} across {across:5d}  cost {r.cost:8.0f}  pairs {np.sqrt((e**2).mean()):5.1f} px  skyline {sk:5.1f} px  fov {p[5]:.1f}", flush=True)
out.sort(key=lambda t: t[0]); json.dump(out, open("data/photos/scratch/posgrid.json", "w"))
