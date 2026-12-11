"""Fit a photo's camera from far away, with no clicked pairs: the lidar's skyline and its occluding rock edges against the
photo's edges. For a telephoto of a big wall from a kilometre or more (Mt. Wilson, 2026-12-10), where towers, aretes and
ribs stand in front of one another all over the frame. Run from the repo root:
  python tools/route_match/farfit.py <photo> <id> <out prefix> <x,y,yaw,pitch,roll,vfov: a rough camera, from standpoint.py>
         <x0,y0,x1,y1: ground to search> <step m> [--sky <copy with labels painted out of the sky>] [--fov lo,hi]
         [--terrain pine-creek] [--rounds 2] [--mask x0,y0,x1,y1 ...] [--each] [--jump 15] [--crop] [--cliffs]
--each: read the lidar's edges afresh at every ground position (slower). Without it every position is scored on the
edges seen from the rough camera, which favours that camera: photo 015 of Mt. Wilson kept a camera that was right at the
skyline and 30 m off at the wall's foot. Check a fit with localshift.py in the lower, middle and upper wall.
--crop: the photo is a crop of its frame (its size is not the sensor's shape, or a band of sky was added): the image centre
(cx, cy in the camera, shares of the image height) is fitted too. Without it a camera can hold the top of a wall and be
10 m off at its foot (Crimson Chrysalis, 2026-12-11). The rough camera may carry cx,cy as a 7th and 8th number.
--cliffs: also try positions on steep rock (over 45 degrees), which are skipped otherwise: a photo taken from a climb or a
rock formation across a canyon (Crimson Chrysalis: the ground positions fitted the skyline and put the wall's foot 10 m low).
--jump: metres of distance jump that make an edge (and that share of 500 m of distance; default 15 m, 3 %).
How it works:
- From the rough camera the lidar is drawn at half the photo's size; an occluding edge is where the distance jumps by
  more than 3 % (at least 15 m) between neighbouring pixels. The nearer side's point is kept, in the world.
- The photo's edges are where its brightness changes fastest (the strongest tenth of the gradient after a 2 px blur);
  lettering and route lines in saturated colours, white text and any --mask boxes are left out. Each lidar edge point is
  scored by its distance to the nearest photo edge, capped at 25 px.
- At each ground position of the grid, aim, tilt, roll and zoom are fitted to the skyline (as standpoint.py) plus those
  edges, the camera 1.6 m above the ground; --fov holds the zoom inside what the lens data allows. The edges are read
  again from each round's best camera.
The lidar is read once per ground position, not once per trial camera (pick.sky_err's table for the skyline, sweep.py for
the edges; 2026-12-11, about 20 times faster). ROUTE_MATCH_SLOW=1 in the environment runs the old way, casting rays.
A photo with no sky the tools can read (none in frame, or pale haze) is fitted on the edges alone, and says so: hold its
position with a small box round a standpoint known from another photo (Rainbow Wall's closer topo, 2026-12-11).
A telephoto cannot tell distance from zoom, so the best positions lie in a line towards the wall: that is expected, and
spread.py on <out>.json shows how little the route lines move along it.
Prints the best cameras and writes <out>.json (`p` the best, `top` the best six, for spread.py) and <out>-proof.jpg (the
photo with the lidar's edges in cyan and its skyline in magenta): look at it. Edges used in the fit are not an independent
check: compare cast pitch lengths with published ones, and a second photo's line if there is one."""
import sys, json, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid, out = a[0], a[1], a[2]; cam = [float(v) for v in a[3].split(",")]; box = [float(v) for v in a[4].split(",")]; step = float(a[5])
flo, fhi = [float(v) for v in opt("--fov", "3,90").split(",")]; ROUNDS = int(opt("--rounds", 2))
JUMP = float(opt("--jump", 15)); EACH = "--each" in a
CROP = "--crop" in a; CLIFFS = "--cliffs" in a
rects = [[int(v) for v in a[i + 1].split(",")] for i, t in enumerate(a) if t == "--mask"]
sys.argv = ["pick", opt("--sky", photo), pid] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image
from scipy import ndimage, optimize
import sweep as SW
IM = Image.open(photo).convert("RGB"); A = np.asarray(IM).astype(np.float32); r, g, b = A[..., 0], A[..., 1], A[..., 2]; W, H = K.PW, K.PH
mx = A.max(2); mn = A.min(2); drawn = ((mx - mn > 150) & ((g > 180) | (b > 170))) | (mn > 235) | (mx < 25)      # green, yellow, magenta, cyan paint; white and black lettering
drawn = ndimage.binary_dilation(ndimage.binary_opening(drawn, iterations=1), iterations=10)
for x0, y0, x1, y1 in rects: drawn[y0:y1, x0:x1] = True
G = ndimage.gaussian_gradient_magnitude(A.mean(2), 2.0); G[drawn] = 0; E = G > np.percentile(G[~drawn], 90)
D = np.minimum(ndimage.distance_transform_edt(~E), 25.0).astype(np.float32); D[drawn] = np.nan
def edges(p):
    """The lidar's occluding edges from camera p: world points on the nearer side of each jump in distance."""
    if not K.SLOW: return SW.edges(p, JUMP)                                # read once from where p stands (sweep.py); the render below is the old way
    h2, w2 = H // 2, W // 2; C, f, rt, up, fl = K.basis(p); h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, w2, h2); t = np.where(np.isfinite(h[..., 3]), h[..., 3], 9e4); pts = []
    for ax in (0, 1):
        tt = t if ax == 0 else t.T; hh = h if ax == 0 else h.transpose(1, 0, 2); near = np.minimum(tt[:-1], tt[1:]); far = np.maximum(tt[:-1], tt[1:])
        e = (far - near > np.maximum(JUMP, JUMP / 500 * near)) & (near > 150) & (far < 8e4)                       # rock in front of rock, not the skyline (that has its own term)
        pts.append(np.where((tt[:-1] < tt[1:])[..., None], hh[:-1, :, :3], hh[1:, :, :3])[e])
    P = np.concatenate(pts); return P[::max(1, len(P) // 5000)]
def edge_px(p, P):
    uv, zc = K.project(p, P); x, y = uv[:, 0], uv[:, 1]; ok = (zc > 1) & (x > 1) & (y > 1) & (x < W - 2) & (y < H - 2)
    d = D[np.where(ok, y, 0).astype(int), np.where(ok, x, 0).astype(int)]; d = d[ok & np.isfinite(d)]
    return d if len(d) > 200 else np.full(1, 25.0)
def cost(q, bse, P):
    if not (flo <= q[3] <= fhi): return 1e3
    p = bse.copy(); p[2:6] = q[:4]
    if CROP: p[6:8] = q[4:6]
    if CROP and max(abs(q[4]), abs(q[5])) > 0.3: return 1e3
    C, f, rt, up, fl = K.basis(p); return float((np.minimum(np.abs(K.sky_err(p)), 40).mean() if NSKY else 0.0) + 2.0 * SW.edge_mean(P, C, f, rt, up, fl, p[6], p[7], K.ASP, D))   # edge_px(p, P).mean() in one call
pc = np.array(cam[:6] + (cam[6:8] if len(cam) >= 8 else [0, 0]) + [1.6])
NSKY = int(K.SKYOK.sum())
if not NSKY: print('no skyline in this photo: fitting the rock edges alone. Edges do not fix the distance: keep the search box small, round a position known from another photo.')
for rnd in range(1, ROUNDS + 1):
    P = edges(pc); tgt = P.mean(0); resl = []; print(f"round {rnd}: {len(P)} edge points from {pc[0]:.0f},{pc[1]:.0f}", flush=True)
    for x in np.arange(box[0], box[2] + .1, step):
        for y in np.arange(box[1], box[3] + .1, step):
            ins = K.X0 + 30 < x < K.X0 + K.z.shape[1] - 30 and K.Y0 - K.z.shape[0] + 30 < y < K.Y0 - 30
            if ins and not CLIFFS and K.B.slope[int(K.Y0 - y), int(x - K.X0)] > 45: continue
            bse = np.array([x, y, 0, 0, 0, 0, 0, 0, 1.6]); v0 = tgt - K.basis(pc)[0]; v1 = tgt - np.array([x, y, K.ground(x, y) + 1.6])
            s0 = np.array(pc[2:6]); s0[0] += np.degrees(np.arctan2(v1[0], v1[1]) - np.arctan2(v0[0], v0[1])); s0[1] += np.degrees(np.arctan2(v1[2], np.hypot(*v1[:2])) - np.arctan2(v0[2], np.hypot(*v0[:2])))
            s0[3] = min(max(s0[3] * np.linalg.norm(v0) / np.linalg.norm(v1), flo + .05), fhi - .05)              # keep the wall the same size in the frame from the new distance
            if EACH: pe = bse.copy(); pe[2:6] = s0; pe[6:8] = pc[6:8]; P = edges(pe)                                                # the edges as they are from here, not from the rough camera
            dq = np.array([0.3, 0.3, 0.5, 0.4])
            if CROP: s0 = np.r_[s0, pc[6:8]]; dq = np.r_[dq, 0.02, 0.02]
            sim = np.vstack([s0] + [s0 + dq * np.eye(len(s0))[i] for i in range(len(s0))])
            res = optimize.minimize(cost, s0, args=(bse, P), method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=3e-3, fatol=1e-3, maxiter=420 if CROP else 260))
            p = bse.copy(); p[2:6] = res.x[:4]
            if CROP: p[6:8] = res.x[4:6]
            resl.append((res.fun, p))
    resl.sort(key=lambda t: t[0]); pc = resl[0][1]
P = edges(pc)
for c, p in resl[:10]:
    print(f"cost {c:.2f}  skyline {np.median(np.abs(K.sky_err(p))):.1f} px  edges {np.median(edge_px(p, P)):.1f} px median, {edge_px(p, P).mean():.1f} mean   --cam " + ",".join("%.2f" % v for v in p[:6]) + (",%.4f,%.4f" % (p[6], p[7]) if CROP else ""))
p = resl[0][1]; e = K.sky_err(p); d = edge_px(p, P)
json.dump(dict(p=[float(v) for v in p], top=[[float(v) for v in t[1]] for t in resl[:6]], skyline_px=float(np.median(np.abs(e))), edges_px=float(np.median(d))), open(out + ".json", "w"))
cols = np.linspace(0, W - 1, K.NCOL)[K.SKYOK]; bad = [(int(c), int(-v)) for c, v in zip(cols, e) if abs(v) > 8]
print(f"skyline: {len(e)} columns, median {np.median(np.abs(e)):.1f} px, 80% within {np.percentile(np.abs(e), 80):.0f} px; more than 8 px off (photo x: px): {bad}")
print(f"edges: {len(d)} points, median {np.median(d):.1f} px from a photo edge, {100 * (d < 4).mean():.0f}% within 4 px (a camera 1 degree off scores about {np.median(edge_px(np.r_[p[:2], p[2] + 1, p[3:]], P)):.1f})")
C, f, rt, up, fl = K.basis(p); h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, W, H); t = np.where(np.isfinite(h[..., 3]), h[..., 3], 9e4); ed = np.zeros((H, W), bool)
ed[:, 1:] |= np.abs(np.diff(t, axis=1)) > np.maximum(15, 0.03 * np.minimum(t[:, 1:], t[:, :-1])); ed[1:, :] |= np.abs(np.diff(t, axis=0)) > np.maximum(15, 0.03 * np.minimum(t[1:, :], t[:-1, :]))
sk = t > 8e4; skl = ndimage.binary_dilation(sk, iterations=2) & ~sk; im = np.asarray(IM).copy(); im[ndimage.binary_dilation(ed & ~ndimage.binary_dilation(sk, iterations=3))] = (0, 255, 255); im[skl] = (255, 0, 255)
Image.fromarray(im).save(out + "-proof.jpg", quality=88); print("wrote", out + ".json", out + "-proof.jpg")
