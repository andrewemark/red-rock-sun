"""Fit a photo's camera without hand-picked pairs, for a photo taken from rock (a route, a summit) across a valley.
Run from the repo root:
  python tools/route_match/edgefit.py <photo> <id> <out prefix> <x,y,yaw,pitch,roll,fov,height: a rough camera> <x0,y0,x1,y1: ground
         to search> <step m> <x0,y0,x1,y1: ground where bushes are compared> <weight of the bushes, 0 to leave them out> [x0,y0,x1,y1 ...]
The trailing boxes are parts of the photo (pixels) to ignore: titles, captions, labels. Route lines and lettering in
saturated colours are masked by colour. At each ground position in the search box the camera stands 1.6 m above the lidar
(so cliffs count as places to stand) and its aim, tilt, roll and zoom are fitted to three things at once:
- the lidar's occluding edges (slot rims, the wall's top and sides against what is behind) lying on edges in the photo;
- the far skyline, drawn through the coarse far terrain, lying on the photo's boundary between sky and land;
- bushes: ground that is green in the aerial photo landing on green in the photo, with bare ground round it.
Prints the best positions and writes <out>.json (the best camera `p`, and `top`: the best six, for
tools/route_match/spread.py to turn into an error bar) and <out>-L/-R/-B.jpg (lidar edges in cyan, the photo's sky boundary
in magenta, over the photo: look at them). The rough camera comes from posgrid.py --cliffs after two or three sure pairs.
A wall's foot, a low-angle top and anything seen edge-on stay the least certain: see docs/adding-an-area.md."""
import sys, io, json, numpy as np
photo, pid, out = sys.argv[1:4]; v = [float(t) for t in sys.argv[4].split(",")]; box = [float(t) for t in sys.argv[5].split(",")]; step = float(sys.argv[6]); VEG = sys.argv[7]; WV = float(sys.argv[8]); rects = [[int(t) for t in r.split(",")] for r in sys.argv[9:]]
sys.argv = ["pick.py", photo, pid, "8099"]; sys.path.insert(0, "tools/route_match")
import pick as K
from scipy import ndimage, optimize
from PIL import Image, ImageDraw
pg = np.array(v[:6] + [0.0, 0.0, v[6]])                       # the camera the edge points are taken from
rgb = np.asarray(K.IM, float); gray = rgb.mean(2); r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
mask = ((r_ > 190) & (g_ < 80) & (b_ < 80)) | ((r_ > 215) & (g_ > 200) & (b_ < 110)) | ((r_ < 110) & (g_ > 150) & (b_ > 200)) | ((r_ > 235) & (g_ > 235) & (b_ > 235)) | ((r_ > 220) & (g_ > 130) & (g_ < 190) & (b_ < 60))
mask = ndimage.binary_dilation(mask, iterations=14)
for x0, y0, x1, y1 in rects: mask[y0:y1, x0:x1] = True
sig = 8; G = ndimage.gaussian_gradient_magnitude(gray, sig); G[ndimage.binary_dilation(mask, iterations=2 * sig)] = 0; G = ndimage.gaussian_filter(np.minimum(G / np.percentile(G, 99), 1.0), sig * 0.7)
C, f, rt, up, fl = K.basis(pg); h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, 0.0, 0.0, K.ASP, K.RW, K.RH); t = np.where(np.isfinite(h[..., 3]), h[..., 3], 9e4); pts = []
for ax in (0, 1):
    a = t if ax == 0 else t.T; hh = h if ax == 0 else h.transpose(1, 0, 2); near = np.minimum(a[:-1], a[1:]); e = (np.abs(a[:-1] - a[1:]) > np.maximum(20, 0.06 * near)) & (near > 200) & (near < 2500)
    pts.append(np.where((a[:-1] < a[1:])[..., None], hh[:-1, :, :3], hh[1:, :, :3])[e])
P = np.concatenate(pts); P = P[::max(1, len(P) // 4000)]
sky = (b_ > r_ + 25) & (b_ > 120); cols = np.linspace(0, K.PW - 1, K.NCOL).astype(int); SK = np.full(K.NCOL, np.nan)
for k, c in enumerate(cols):
    if mask[250:700, max(0, c - 3):c + 4].mean() > 0.25 and not (c < 1440): pass
    col = sky[:, max(0, c - 2):c + 3].mean(1) > 0.6
    for y in range(900, 12, -1):
        if col[y - 8:y].all(): SK[k] = y; break
for x0, x1 in [(1530, 1790)]: SK[(cols > x0) & (cols < x1)] = np.nan
K.S["cam"] = list(pg); bb, A = K.aerial(); ah, aw = A.shape[:2]; Af = A.astype(float); agreen = (Af[..., 1] > Af[..., 0] + 4) & (Af[..., 1] > Af[..., 2] + 4)
agreen = ndimage.binary_opening(agreen, iterations=1); ys, xs = np.nonzero(agreen); X = bb[0] + (xs + .5) / aw * (bb[2] - bb[0]); Y = bb[3] - (ys + .5) / ah * (bb[3] - bb[1])
VB = [float(t) for t in VEG.split(",")]; kk = (X > VB[0]) & (X < VB[2]) & (Y > VB[1]) & (Y < VB[3]); X, Y = X[kk], Y[kk]; Zv = np.array([K.ground(x, y) for x, y in zip(X, Y)])
rr = (K.Y0 - Y).astype(int); cc = (X - K.X0).astype(int); flat = K.B.slope[rr, cc] < 45; V = np.c_[X, Y, Zv + 1.0][flat]
Cg = K.basis(pg)[0]; vis = []
for q in V:
    dd = q - Cg; dist = np.linalg.norm(dd); dd = dd / dist; t = K.hits(K.z, K.X0, K.Y0, Cg + dd * K.NEAR, dd, 5000.0); vis.append(t < 0 or t + K.NEAR > dist - 6)
V = V[np.array(vis, bool)]; V = V[::max(1, len(V) // 5000)]
if len(V) < 50: WV = 0.0; print("too few bushes in the aerial photo to compare (%d): left out" % len(V))
pgreen = ((g_ > r_ + 2) & (g_ > b_ + 8) & (gray < 150)).astype(float); pgreen[mask] = 0; PGm = ndimage.gaussian_filter(pgreen, 6)
NG = np.concatenate([V + np.array([dx, dy, 0]) for dx, dy in [(9, 0), (-9, 0), (0, 9), (0, -9)]]) if len(V) else V       # ring round the bushes: should be bare
print(len(V), "vegetation points", flush=True)
okc = np.isfinite(SK); print(len(P), "edge points,", int(okc.sum()), "sky columns", flush=True)
def parts(p):
    uv, zc = K.project(p, P); x, y = uv[:, 0], uv[:, 1]; ok = (zc > 1) & (x > 2) & (y > 2) & (x < K.PW - 3) & (y < K.PH - 3)
    eg = (ndimage.map_coordinates(G, [np.where(ok, y, 0), np.where(ok, x, 0)], order=1) * ok).mean()
    C, f, rt, up, fl = K.basis(p); lid = K.sky_rows(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, K.NCOL) * K.PH
    def samp(Q):
        uv, zc = K.project(p, Q); x, y = uv[:, 0], uv[:, 1]; ok = (zc > 1) & (x > 2) & (y > 2) & (x < K.PW - 3) & (y < K.PH - 3)
        return (ndimage.map_coordinates(PGm, [np.where(ok, y, 0), np.where(ok, x, 0)], order=1) * ok).mean()
    return eg + (WV * (samp(V) - 0.25 * samp(NG)) if WV else 0.0), lid[okc] - SK[okc]
def cost(q, base):
    p = base.copy(); p[2:6] = q; eg, se = parts(p); return -eg + 0.4 * np.minimum(np.abs(se), 80).mean() / 80
res = []
for x in np.arange(box[0], box[2] + .1, step):
    for y in np.arange(box[1], box[3] + .1, step):
        b = pg.copy(); b[0], b[1], b[8] = x, y, 1.6; Cc = np.array([x, y, K.ground(x, y) + 1.6]); mid = P.mean(0) - Cc
        b[2] = np.degrees(np.arctan2(mid[0], mid[1])) % 360 + (pg[2] - 307.7) * 0 ; x0 = np.array([pg[2], pg[3], pg[4], pg[5]])
        sim = np.vstack([x0] + [x0 + np.array([.4, .4, .4, .5]) * np.eye(4)[i] for i in range(4)])
        r = optimize.minimize(cost, x0, args=(b,), method="Nelder-Mead", options=dict(initial_simplex=sim, xatol=5e-3, fatol=1e-6, maxiter=400))
        p = b.copy(); p[2:6] = r.x; eg, se = parts(p); res.append((r.fun, eg, float(np.median(np.abs(se))), p, Cc[2]))
res.sort(key=lambda t: t[0])
for c, eg, sk, p, zc in res[:8]: print(f"cost {c:.4f} edges {eg:.4f} sky median {sk:.0f} px  cam {p[0]:.0f},{p[1]:.0f} elev {zc:.0f}  yaw {p[2]:.2f} pitch {p[3]:.2f} roll {p[4]:.2f} fov {p[5]:.2f}")
p = res[0][3]; json.dump(dict(p=[float(x) for x in p], top=[[float(x) for x in r[3]] for r in res[:6]]), open(out + ".json", "w"))
K.S["cam"] = list(p); K.S["pairs"] = []; K.redraw(); e = Image.open(io.BytesIO(K.S["edges"])).convert("RGBA").resize(K.IM.size); im = K.IM.convert("RGBA"); im.alpha_composite(e); im = im.convert("RGB"); dr = ImageDraw.Draw(im)
for c, y in zip(cols[okc], SK[okc]): dr.ellipse([c - 5, y - 5, c + 5, y + 5], outline=(255, 0, 255), width=2)
uvv, zcv = K.project(p, V)
for (x, y) in uvv[::6]: dr.point((x, y), fill=(255, 255, 0))
W, H = im.size; im.crop((0, 230, W // 2, 1480)).save(out + "-L.jpg", quality=85); im.crop((W // 2, 230, W, 1480)).save(out + "-R.jpg", quality=85); im.crop((0, 1100, W, 1900)).resize((W * 5 // 8, 500)).save(out + "-B.jpg", quality=85)
