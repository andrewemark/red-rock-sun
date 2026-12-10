"""Fit a photo's camera to the skyline and to gullies the lidar and the photo both show: no clicked pairs. For a wall seen
from in front, where the lidar has few occluding edges for edgefit.py but chimneys, corners or gullies run down it.
Run from the repo root:
  python tools/route_match/gullyfit.py <photo> <id> <out prefix> <x,y,yaw,pitch,roll,vfov: a rough camera> <x0,y0,x1,y1: ground to
         search> <step m> "<name>=<x0>,<y0>,<x1>,<y1>" ... [--sky <copy of the photo with its title painted out>] [--terrain pine-creek]
Each "<name>=..." is one gully as a straight guess in photo pixels, top (x0,y0) to bottom (x1,y1): read it off the
picture <out>-gullies.jpg of a first run with any guess, or off the photo. How it works:
- From the rough camera the lidar is drawn as distance from the camera; a gully bottom is where the rock is further away
  than the rock either side of it along a row. Within 22 px of each guess those points are kept as a line in the world.
- In the photo the same gully is the darkest line within 18 px (a chimney is in shadow). The shadow lies to one side of a
  corner that is lit from the side: expect up to a metre or two of offset there, the same at every height.
- At each ground position of the grid, aim, tilt, roll and zoom are fitted so the skyline and every gully lie on the
  photo's, the camera 1.6 m above the ground. Three rounds: the lidar's gullies are read again from each round's best camera.
Prints the best cameras with the skyline's and each gully's offset in pixels, and writes <out>.json (`p` the best camera,
`top` the best six, for spread.py to turn into an error bar) and <out>-gullies.jpg (lidar gully points in blue, the photo's dark
line in yellow) and <out>-proof.jpg (the photo, the photo with the lidar's skyline in cyan and all its gully bottoms in
blue from the best camera, and the lidar from that camera): look at both. Put `p` into pipeline/photos/<id>.json, then cast.py.
Gullies used in the fit are no longer an independent check: keep one out of the fit when there are three, and compare
cast pitch lengths with published ones. Brass Wall, 2026-12-10: skyline 2 px, the chimney left of the Birdland buttress
0.5 px, the corner right of it 10 px on the shadow's side; Birdland's line moved 1 to 3 m between the six best cameras."""
import sys, json, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid, out = a[0], a[1], a[2]; cam = [float(v) for v in a[3].split(",")]; box = [float(v) for v in a[4].split(",")]; step = float(a[5])
seeds = [(s.split("=")[0], [float(v) for v in s.split("=")[1].split(",")]) for s in a[6:] if "=" in s and not s.startswith("--")]
sys.argv = ["pick", opt("--sky", photo), pid] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image, ImageDraw
from scipy import ndimage, optimize
IM = Image.open(photo).convert("RGB"); W, H = K.PW, K.PH
def relief(p):
    """Lidar from camera p at the photo's size: hit points, and how much further each pixel's rock is than its row's surroundings (m)."""
    C, f, rt, up, fl = K.basis(p); h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, W, H); t = h[..., 3].astype(float); ok = np.isfinite(t)
    fill = np.where(ok, t, np.nanmedian(t[ok])); return h, ok, ndimage.gaussian_filter(np.where(ok, fill - ndimage.uniform_filter1d(fill, 81, axis=1), 0), 2)
p0 = np.array(cam[:6] + [0, 0, 1.6]); gray = ndimage.gaussian_filter(np.asarray(IM).astype(float).mean(2), (6, 2.5))
def extract(pc, draw=None):
    """Each gully from camera pc: the lidar's gully bottom near the guess, as world points, and the photo's dark line near the guess (which does not depend on the camera)."""
    h, ok, res = relief(pc); G = {}
    for name, (xa, ya, xb, yb) in seeds:
        L3 = []; PX = []
        for y in range(int(ya), int(yb), 8):
            xs = int(round(xa + (xb - xa) * (y - ya) / (yb - ya)))
            if xs < 24 or xs > W - 25: continue
            g = gray[y, xs - 18:xs + 19]; xp = xs - 18 + int(g.argmin()); PX.append((xp, y))
            r = res[y, xs - 22:xs + 23]; k = int(r.argmax()); xl = xs - 22 + k
            if r[k] >= 1.0 and ok[y, xl]: L3.append(h[y, xl, :3])
            if draw:
                draw.ellipse([xp - 2, y - 2, xp + 2, y + 2], outline=(255, 255, 0))
                if r[k] >= 1.0 and ok[y, xl]: draw.ellipse([xl - 2, y - 2, xl + 2, y + 2], outline=(40, 120, 255))
        if len(L3) < 8: print(f"{name}: only {len(L3)} rows where the lidar shows a gully near the guess: left out"); continue
        G[name] = (np.array(L3), np.array(PX, float))
    return G
def gul(p, name):
    L3, PX = G[name]; uv, zc = K.project(p, L3); return np.interp(uv[:, 1], PX[:, 1], PX[:, 0]) - uv[:, 0]
def cost(q, b):
    p = b.copy(); p[2:6] = q; return np.minimum(np.abs(K.sky_err(p)), 40).mean() + sum(np.minimum(np.abs(gul(p, n)), 40).mean() for n in G) * min(2, len(G)) / len(G)
pc = p0
for rnd in (1, 2, 3):                                                       # the lidar's gullies are read again from each round's best camera
    G = extract(pc)
    if not G: sys.exit("no gully found: check the guesses against the photo")
    for n in G: d = gul(pc, n); print(f"round {rnd}, {n}: {len(G[n][0])} rows, {np.median(np.linalg.norm(G[n][0] - K.basis(pc)[0], axis=1)):.0f} m away; photo's dark line {np.median(d):+.1f} px from the lidar's gully (quartiles {np.percentile(d, 25):+.1f} to {np.percentile(d, 75):+.1f})", flush=True)
    resl = []; tgt = np.vstack([v[0] for v in G.values()]).mean(0)
    for x in np.arange(box[0], box[2] + .1, step):
        for y in np.arange(box[1], box[3] + .1, step):
            if K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 45: continue
            b = np.array([x, y, 0, 0, 0, 0, 0, 0, 1.6]); v0 = tgt - K.basis(pc)[0]; v1 = tgt - np.array([x, y, K.ground(x, y) + 1.6])
            s0 = np.array(pc[2:6]); s0[0] += np.degrees(np.arctan2(v1[0], v1[1]) - np.arctan2(v0[0], v0[1]))    # keep aiming at the gullies from the new position
            sim = np.vstack([s0] + [s0 + np.array([1.0, 1.0, 1.0, 1.5]) * np.eye(4)[i] for i in range(4)])
            r = optimize.minimize(cost, s0, args=(b,), method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=5e-3, fatol=1e-3, maxiter=300))
            p = b.copy(); p[2:6] = r.x; resl.append((r.fun, p))
    resl.sort(key=lambda t: t[0]); pc = resl[0][1]
chk = IM.copy(); extract(pc, ImageDraw.Draw(chk)); chk.save(out + "-gullies.jpg", quality=88)
for c, p in resl[:10]:
    print(f"cost {c:.2f}  skyline {np.median(np.abs(K.sky_err(p))):.0f} px  " + "  ".join(f"{n} {np.median(gul(p, n)):+.1f} px" for n in G) + f"   cam {p[0]:.0f},{p[1]:.0f}  yaw {p[2]:.2f} pitch {p[3]:.2f} roll {p[4]:.2f} fov {p[5]:.2f}")
p = resl[0][1]; json.dump(dict(p=[float(v) for v in p], top=[[float(v) for v in r[1]] for r in resl[:6]], gullies={n: [float(np.median(gul(p, n))), len(G[n][0])] for n in G}), open(out + ".json", "w"))
e = K.sky_err(p); cols = np.linspace(0, W - 1, K.NCOL)[K.SKYOK]; bad = [(int(c), int(-v)) for c, v in zip(cols, e) if abs(v) > 8]
print(f"skyline: {len(e)} columns, median {np.median(np.abs(e)):.1f} px, 80% within {np.percentile(np.abs(e), 80):.0f} px; columns more than 8 px off (photo x: px): {bad}")
h, ok, res = relief(p); im = np.asarray(IM).copy(); sky = ok & ~np.roll(ok, 1, axis=0); sky[0] = False; sky |= ok & (~np.roll(ok, 1, axis=1) | ~np.roll(ok, -1, axis=1))
im[ndimage.binary_dilation((res == ndimage.maximum_filter1d(res, 25, axis=1)) & (res > 1.5) & ok & (h[..., 3] > 150))] = (60, 140, 255); im[ndimage.binary_dilation(sky, iterations=2)] = (0, 255, 255)
rr = np.clip((K.Y0 - np.where(ok, h[..., 1], K.Y0 - 5)).astype(int), 0, K.z.shape[0] - 1); cc = np.clip((np.where(ok, h[..., 0], K.X0 + 5) - K.X0).astype(int), 0, K.z.shape[1] - 1)
C, f, rt, up, fl = K.basis(p); L = rt * -0.55 + up * 0.45 - f * 0.7; L /= np.linalg.norm(L); sh = 0.25 + 0.75 * np.clip(K.B.nrm[rr, cc] @ L, 0, 1); lid = np.zeros((H, W, 3), np.uint8); lid[...] = (70, 100, 170); lid[ok] = (sh[ok] * 255)[:, None] * np.array([1.0, 0.95, 0.86])
Image.fromarray(np.concatenate([np.asarray(IM), im, lid], 1)).save(out + "-proof.jpg", quality=88); print("wrote", out + ".json,", out + "-gullies.jpg,", out + "-proof.jpg")
