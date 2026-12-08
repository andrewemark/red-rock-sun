"""Scratch mock: Ginger Buttress from the front, sun/shade painted on, rough route lines. Run from repo root with .venv python.
usage: mock.py <out_prefix> cx cy cam_elev tx ty tz vfov W H"""
import os, sys, json, numpy as np, pandas as pd, pvlib
sys.path.insert(0, "pipeline"); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import build_walls as B
from numba import njit, prange
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont
OUT = args[0]; cx, cy, cz, tx, ty, tz, fov = map(float, args[1:8]); Wpx, Hpx = int(args[8]), int(args[9])
z = B.z; x0, y0 = B.lx0, B.ly0
C = np.array([cx, cy, cz]); T = np.array([tx, ty, tz])
f = T - C; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); up = np.cross(r, f)
fl = (Hpx / 2) / np.tan(np.radians(fov / 2))

@njit(parallel=True)
def render(z, x0, y0, C, f, r, up, fl, Wpx, Hpx):
    hit = np.full((Hpx, Wpx, 3), np.nan)
    for j in prange(Hpx):
        for i in range(Wpx):
            d = f * fl + r * (i + 0.5 - Wpx / 2) - up * (j + 0.5 - Hpx / 2); d /= np.sqrt((d ** 2).sum())
            t = 3.0; tp = t
            while t < 5000:
                x = C[0] + d[0] * t; y = C[1] + d[1] * t; zz = C[2] + d[2] * t
                cc = int(x - x0); rr = int(y0 - y)
                if rr < 1 or cc < 1 or rr >= z.shape[0] - 1 or cc >= z.shape[1] - 1: break
                if z[rr, cc] >= zz:
                    lo = tp; hi = t
                    for _ in range(8):
                        m = 0.5 * (lo + hi)
                        if z[int(y0 - (C[1] + d[1] * m)), int(C[0] + d[0] * m - x0)] >= C[2] + d[2] * m: hi = m
                        else: lo = m
                    hit[j, i, 0] = C[0] + d[0] * hi; hit[j, i, 1] = C[1] + d[1] * hi; hit[j, i, 2] = hi
                    break
                tp = t; t += 0.5 if t < 1200 else 2.0
    return hit

@njit(parallel=True)
def shadow(px, py, pz, s, loc, lx0, ly0, lxmin, lxmax, lymin, lymax, far, fx0, fy0, fres, dist, curv):
    out = np.zeros(px.shape[0], np.uint8); hl = np.sqrt(s[0] ** 2 + s[1] ** 2); sa = s[0] / hl; ca = s[1] / hl; tan = s[2] / hl
    for p in prange(px.shape[0]):
        for k in range(dist.shape[0]):
            d = dist[k]; x = px[p] + sa * d; y = py[p] + ca * d
            if lxmin < x < lxmax and lymin < y < lymax: zz = B.bilin(loc, lx0, ly0, 1.0, x, y)
            else: zz = B.bilin(far, fx0, fy0, fres, x, y)
            if zz - curv[k] > pz[p] + d * tan: out[p] = 1; break
    return out

hit = render(z, x0, y0, C, f, r, up, fl, Wpx, Hpx)
ok = np.isfinite(hit[..., 0]); X = hit[..., 0][ok]; Y = hit[..., 1][ok]
rr = (y0 - Y).astype(int); cc = (X - x0).astype(int); N = B.nrm[rr, cc]; Z = z[rr, cc]
nhz = N[:, :2] / np.maximum(1e-6, np.linalg.norm(N[:, :2], axis=1, keepdims=True))
PX = X + nhz[:, 0] * 1.2; PY = Y + nhz[:, 1] * 1.2; PZ = Z + 0.6
# aerial luminance
bb = json.load(open("data/naip/juniper_2024.json"))["bbox"]; A = np.asarray(Image.open("data/naip/juniper_2024.jpg").convert("L")).astype(np.float32) / 255
ah, aw = A.shape; ax = np.clip(((X - bb[0]) / (bb[2] - bb[0]) * aw).astype(int), 0, aw - 1); ay = np.clip(((bb[3] - Y) / (bb[3] - bb[1]) * ah).astype(int), 0, ah - 1)
inb = (X > bb[0]) & (X < bb[2]) & (Y > bb[1]) & (Y < bb[3]); nav = np.where(inb, A[ay, ax], 0.5)
tocam = C[None, :] - np.stack([X, Y, Z], 1); tocam /= np.linalg.norm(tocam, axis=1, keepdims=True)
form = 0.55 + 0.45 * np.clip((N * tocam).sum(1), 0, 1)                      # steep rock facing the camera is brighter, gullies darker
Lf = np.array([-0.35, 0.25, 0.9]); Lf /= np.linalg.norm(Lf); form *= 0.8 + 0.2 * np.clip(N @ Lf, 0, 1)
lum = (0.30 + 0.85 * nav ** 0.9) * form
steep = B.slope[rr, cc] > 45
# faces ("slices"): the rock the numbers are computed on; the rest of the view is context. Settings from the Juniper trial.
FACES = [("East face", (120, 220, 235), {"lat": 36.110821, "lon": -115.487699, "radius": 70, "depth": 130, "height": 260, "aspect_tol": 45}),
         ("North-east face", (235, 130, 220), {"lat": 36.111474, "lon": -115.48802, "radius": 55, "depth": 150, "height": 280, "aspect_tol": 45})]
fid = np.zeros(z.shape, np.uint8)
for k, (nm, colr, cfg) in enumerate(FACES):
    sl = B.select({**B.DEF, "id": "x", "name": nm, **cfg}); m = np.zeros(z.shape, bool); m[sl["rr"][sl["mask"]], sl["cc"][sl["mask"]]] = True
    m = ndimage.binary_closing(m, iterations=3); fid[m & (fid == 0)] = k + 1
pf = np.zeros((Hpx, Wpx), np.uint8); pf[ok] = fid[rr, cc]; inface = fid[rr, cc] > 0
SUN = np.array([255, 190, 112]) / 255; SHADE = np.array([78, 92, 140]) / 255; SKY = np.array([22, 17, 15]) / 255

def proj(P):
    v = np.asarray(P) - C; zc = v @ f
    return np.stack([Wpx / 2 + fl * (v @ r) / zc, Hpx / 2 - fl * (v @ up) / zc], -1)

def zat(x, y): return z[int(y0 - y), int(x - x0)]
# --- rough route lines (not traced): prow follower and fall-line follower, cut at rope length from Red Rock Beta's pitch lengths
bund = json.load(open("data/rrb/bundle.json")); climbs = {c["name"]: c for c in bund["climbs"] if c.get("placeId") == "01a078e2-48c0-70bb-aec2-b34b09eb77f3"}
def start(name):
    c = climbs[name]["coordinates"]; return B.TO_UTM.transform(c["lng"], c["lat"])
def pitches(name):
    L = climbs[name].get("length") or {}
    ps = L.get("pitches") if isinstance(L, dict) else None
    if not ps: ps = next((v for v in climbs[name].values() if isinstance(v, list) and v and isinstance(v[0], dict) and "num" in v[0]), [])
    return [p.get("lengthM") or 30 for p in ps]
zs4 = ndimage.gaussian_filter(z, 4.0); zs3 = ndimage.gaussian_filter(z, 2.5)
def follow(x, y, total, mode, bearing=58.0):
    pts = [(x, y, zat(x, y))]; L = 0.0; b = np.radians(bearing); out = np.array([np.sin(b), np.cos(b)])
    for _ in range(600):
        x, y, e = pts[-1]
        if mode == "fall":
            i, j = int(y0 - y), int(x - x0); gx = (zs4[i, j + 1] - zs4[i, j - 1]) / 2; gy = (zs4[i - 1, j] - zs4[i + 1, j]) / 2; g = np.hypot(gx, gy)
            nx, ny = x + 2 * gx / g, y + 2 * gy / g
        else:                                                            # prow: among cells ~4 m higher within 10 m, the one sticking furthest out
            best = None
            for dy in range(-9, 10):
                for dx in range(-9, 10):
                    if dx * dx + dy * dy > 81: continue
                    xx, yy = x + dx, y + dy; ze = zat(xx, yy)
                    if abs(ze - (e + 3)) < 1.0:
                        i, j = int(y0 - yy), int(xx - x0); a = np.degrees(np.arctan2(-(zs3[i, j + 1] - zs3[i, j - 1]), (zs3[i + 1, j] - zs3[i - 1, j]))) % 360
                        sc = -abs(((a - bearing + 180) % 360) - 180) - 0.4 * np.hypot(dx, dy)
                        if best is None or sc > best[0]: best = (sc, xx, yy)
            if best is None: break
            nx, ny = best[1], best[2]
        p = (nx, ny, zat(nx, ny)); L += np.linalg.norm(np.subtract(p, pts[-1])); pts.append(p)
        if L >= total or zat(nx, ny) < e - 0.5: break
    return np.array(pts)
def ticks(line, plens):
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]; out = []
    for c in np.cumsum(plens)[:-1]:
        if c < seg[-1]: out.append(line[np.searchsorted(seg, c)])
    return out
def smooth(ln): return np.vstack([ln[:1], ndimage.uniform_filter1d(ln, 9, axis=0, mode="nearest")[1:-1], ln[-1:]])
def cut(ln, total):
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ln, axis=0), axis=1))]; return ln[: max(2, np.searchsorted(seg, total) + 1)]
routes = []
for name, mode in [("Ginger Cracks", "prow"), ("Unimpeachable Groping", "fall"), ("Power Failure", "fall"), ("The Life Aquatic", "fall")]:
    pl = pitches(name); sx, sy = start(name)
    if mode == "prow":
        # Blade Runner starts where Ginger Cracks' pitch 5 ends (Red Rock Beta's text), so the line goes through that hand-set point
        bx, by = start("Blade Runner (aka The Ginger Arête)"); ln = follow(sx, sy, 1e9, "prow")
        k = int(np.argmin(np.hypot(ln[:, 0] - bx, ln[:, 1] - by))); print("  prow line passes", round(float(np.hypot(ln[k, 0] - bx, ln[k, 1] - by)), 1), "m from Blade Runner's start, at", round(ln[k, 2]))
        ln = np.vstack([ln[:k], [[bx, by, zat(bx, by)]], follow(bx, by, 1e9, "fall")[1:]])
    else: ln = follow(sx, sy, 1e9, mode)
    if mode == 'prow' and os.environ.get('GCLINE'): ln = np.array(json.load(open(os.environ['GCLINE'])))
    tr = json.loads(os.environ.get('TRACED', '{}'))                      # route name -> json file of x, y, elevation points cast from a registered photo
    if name in tr: ln = np.array(json.load(open(tr[name])))
    ln = cut(smooth(ln), sum(pl)); routes.append((name, ln, ticks(ln, pl), climbs[name]["grade"].get("yds"), len(pl)))
    print(name, "start", round(sx), round(sy), "pitches", pl, "elev", round(ln[0, 2]), "to", round(ln[-1, 2]), "top at", ln[-1, :2].round(0))
json.dump({n: l.tolist() for n, l, *_ in routes}, open(OUT + "_lines.json", "w"))
if os.environ.get("HULL"):
    # faces made from their routes, no drawing: steep rock facing the same way inside the outline of the routes' lines (in plan), padded
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw as _ID
    PAD = float(os.environ.get("PAD", 12)); groups = json.loads(os.environ["HULL"]); extra = json.loads(os.environ.get("EXTRA", "{}")); lines_by = {n: l for n, l, *_ in routes}
    for n_, f_ in extra.items(): lines_by[n_] = np.array(json.load(open(f_)))
    fid[:] = 0; FACES = []; fmasks = []
    for k, (fname, names) in enumerate(groups.items()):
        pts = np.vstack([lines_by[n_][:, :2] for n_ in names]); cols = pts[:, 0] - x0; rows = y0 - pts[:, 1]
        hull = pts[ConvexHull(pts).vertices] if len(pts) > 3 else pts; im_ = Image.new("L", (z.shape[1], z.shape[0]), 0)
        _ID.Draw(im_).polygon([(float(a - x0), float(y0 - b)) for a, b in hull], fill=1); _ID.Draw(im_).line([(float(c), float(r_)) for c, r_ in zip(cols, rows)], fill=1, width=3)
        m = ndimage.binary_dilation(np.asarray(im_).astype(bool), iterations=int(PAD))
        ln_ = Image.new("L", (z.shape[1], z.shape[0]), 0); _ID.Draw(ln_).line([(float(c), float(r_)) for c, r_ in zip(cols, rows)], fill=1, width=1)
        for n_ in names:                                               # each route's own line, not one line through all their points
            q_ = lines_by[n_]; _ID.Draw(ln_).line([(float(a - x0), float(y0 - b)) for a, b in q_[:, :2]], fill=2, width=1)
        near_ = ndimage.binary_dilation(np.asarray(ln_) == 2, iterations=int(os.environ.get("NEARPAD", 9))) & (B.slope > 35)   # rock right beside a route always counts, whichever way it faces (an arete has two sides)
        asp = np.radians(B.aspect[rows.astype(int), cols.astype(int)]); a0 = np.degrees(np.arctan2(np.sin(asp).mean(), np.cos(asp).mean())) % 360
        dang = np.abs((B.aspect - a0 + 180) % 360 - 180); m &= (B.slope > 50) & (dang < 60); m |= near_; m = ndimage.binary_closing(m, iterations=2)
        # one solid piece: only rock joined to the routes' lines, holes filled
        lab_, _n = ndimage.label(m); seed = np.zeros_like(m); seed[rows.astype(int), cols.astype(int)] = True; keep_ = np.unique(lab_[ndimage.binary_dilation(seed, iterations=4) & m]); m = ndimage.binary_fill_holes(np.isin(lab_, keep_[keep_ > 0]))
        ac_ = np.radians(B.aspect[near_ & (B.slope > 50)]); print(f"  rock beside the routes of {fname} faces {np.degrees(np.arctan2(np.sin(ac_).mean(), np.cos(ac_).mean())) % 360:.0f} deg; centre {np.argwhere(m).mean(0).round(0)} rows,cols")
        zz = z[m]; aa = np.radians(B.aspect[m]); print(f"face from routes: {fname}: {int(m.sum())} m2 in plan, {zz.min():.0f}-{zz.max():.0f} m, faces {np.degrees(np.arctan2(np.sin(aa).mean(), np.cos(aa).mean())) % 360:.0f} deg, routes {names}")
        fmasks.append(m); fid[m & (fid == 0)] = k + 1; FACES.append((fname, [(120, 220, 235), (235, 130, 220)][k % 2], {}))
        np.save(OUT + f"_face{k}.npy", np.argwhere(m))
    pf = np.zeros((Hpx, Wpx), np.uint8); pf[ok] = fid[rr, cc]; inface = fid[rr, cc] > 0
    ONLY = os.environ.get("ONLY")                                         # one face's own view: only it is highlighted and only its routes are drawn
    if ONLY:
        ko = list(groups).index(ONLY) + 1; fid[:] = 0; fid[fmasks[ko - 1]] = ko   # faces may overlap: in its own view a face shows all of its rock, also what a neighbour shares
        pf = np.zeros((Hpx, Wpx), np.uint8); pf[ok] = fid[rr, cc]; inface = fid[rr, cc] == ko
        routes = [r_ for r_ in routes if r_[0] in groups[ONLY]] + [(n_, lines_by[n_], [], "", 0) for n_ in groups[ONLY] if n_ in extra]
    for k_ in range(1, len(FACES) + 1):                                   # in the picture too: no islands (rock cut off by a rib in front), no pinholes
        mk = ndimage.binary_closing(pf == k_, iterations=5); lab_, n_ = ndimage.label(mk)
        if n_ > 1:                                                          # keep the pieces a route runs through; drop the rest
            sd = np.zeros((Hpx, Wpx), bool)
            for n2 in list(groups.values())[k_ - 1]:
                q_ = proj(lines_by[n2]); qi = np.round(q_).astype(int); g_ = (qi[:, 0] >= 0) & (qi[:, 0] < Wpx) & (qi[:, 1] >= 0) & (qi[:, 1] < Hpx); sd[qi[g_, 1], qi[g_, 0]] = True
            kp = np.unique(lab_[ndimage.binary_dilation(sd, iterations=5) & mk]); mk = np.isin(lab_, kp[kp > 0])
        mk = ndimage.binary_fill_holes(mk) & ok; pf[(pf == k_) & ~mk] = 0; pf[mk & (pf == 0)] = k_
    inface = pf[ok] > 0

def frame(when, lines=True, label=True):
    t = pd.Timestamp(when, tz="America/Los_Angeles"); sp = pvlib.solarposition.get_solarposition(pd.DatetimeIndex([t]), 36.1110, -115.4878, altitude=1600)
    alt, az = np.radians(float(sp.apparent_elevation.iloc[0])), np.radians(float(sp.azimuth.iloc[0]))
    s = np.array([np.sin(az) * np.cos(alt), np.cos(az) * np.cos(alt), np.sin(alt)])
    cosi = N @ s; lit = np.zeros(len(X), bool)
    if alt > 0:
        sh = shadow(PX, PY, PZ, s, z, x0, y0, *B.lb, B.zf, B.fx0, B.fy0, B.TF.a, B.DIST, B.CURV); lit = (cosi > 0) & (sh == 0)
    col = np.where(lit[:, None], SUN[None] * (lum * (0.62 + 0.5 * np.clip(cosi, 0, 1)))[:, None], SHADE[None] * (lum * 0.78)[:, None])
    if os.environ.get("SLICE"):
        g = col.mean(1, keepdims=True); col = np.where(inface[:, None], col, (0.45 * col + 0.55 * g) * 0.5)
    img = np.tile(SKY, (Hpx, Wpx, 1)); img[ok] = col
    if os.environ.get("SLICE"):
        for k, (nm, colr, cfg) in enumerate(FACES):
            m = ndimage.binary_opening(ndimage.binary_closing(pf == k + 1, iterations=4), iterations=2); edge = ndimage.binary_dilation(m, iterations=2) & ~m
            img[edge] = np.array(colr) / 255
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA"); F1 = ImageFont.load_default(size=max(13, Wpx // 52)); F2 = ImageFont.load_default(size=max(18, Wpx // 30))
    stats = {}
    for i, (name, ln, tk, g, npi) in enumerate(routes):
        # share of the line in sun right now (cells along the line)
        li = []
        for (x, y, e) in ln:
            n = B.nrm[int(y0 - y), int(x - x0)]
            if alt > 0 and n @ s > 0:
                nh2 = n[:2] / max(1e-6, np.linalg.norm(n[:2]))
                li.append(shadow(np.array([x + nh2[0] * 1.2]), np.array([y + nh2[1] * 1.2]), np.array([e + 0.6]), s, z, x0, y0, *B.lb, B.zf, B.fx0, B.fy0, B.TF.a, B.DIST, B.CURV)[0] == 0)
            else: li.append(False)
        stats[name] = float(np.mean(li))
        if not lines: continue
        P = proj(ln + np.array([0, 0, 0.0])); pts = [tuple(p) for p in P]
        dist_ = np.linalg.norm(ln - C, axis=1); qi_ = np.round(P).astype(int); vis_ = np.ones(len(ln), bool)
        for j_, (u_, v_) in enumerate(qi_):
            if 0 <= u_ < Wpx and 0 <= v_ < Hpx and np.isfinite(hit[v_, u_, 2]): vis_[j_] = dist_[j_] <= hit[v_, u_, 2] + 8.0   # behind other rock from here?
        for j_ in range(len(pts) - 1):
            if vis_[j_] and vis_[j_ + 1]: d.line([pts[j_], pts[j_ + 1]], fill=(20, 14, 12, 200), width=max(5, Wpx // 150))
        for j_ in range(len(pts) - 1):
            if vis_[j_] and vis_[j_ + 1]: d.line([pts[j_], pts[j_ + 1]], fill=(255, 255, 255, 235), width=max(2, Wpx // 330))
            elif j_ % 3 == 0: d.line([pts[j_], pts[j_ + 1]], fill=(255, 255, 255, 120), width=max(1, Wpx // 450))            # out of sight: faint dashes
        rad = max(4, Wpx // 160)
        for q in proj(np.array(tk)) if len(tk) else []: d.ellipse([q[0] - rad, q[1] - rad, q[0] + rad, q[1] + rad], fill=(255, 255, 255, 255), outline=(20, 14, 12, 255), width=2)
        bx, by = pts[0]; R = rad * 2.2
        d.ellipse([bx - R, by - R, bx + R, by + R], fill=(246, 200, 130, 255), outline=(20, 14, 12, 255), width=2); d.text((bx, by), str(i + 1), fill=(20, 14, 12), font=F1, anchor="mm")
    if label and os.environ.get("SLICE"):
        for k, (nm, colr, cfg) in enumerate(FACES):
            ys, xs = np.nonzero(pf == k + 1)
            if len(xs): d.text((xs.mean(), ys.min() - Hpx * 0.02), nm, fill=colr, font=F1, anchor="mm", stroke_width=3, stroke_fill=(20, 14, 12))
    if label:
        d.text((Wpx * 0.03, Hpx * 0.025), t.strftime("%b %-d, %-I:%M %p"), fill=(246, 236, 220), font=F2)
    return im, stats, (np.degrees(alt), np.degrees(az))

TIMES = os.environ.get("TIMES", "2027-03-20 08:00,2027-03-20 09:30,2027-03-20 11:30,2027-03-20 13:30").split(",")
ims = []
for w in TIMES:
    im, st, sun = frame(w); ims.append(im); print(w, "sun alt/az", np.round(sun, 1), {k: round(v, 2) for k, v in st.items()})
ims[1].save(OUT + "_hero.png")
strip = Image.new("RGB", (Wpx * 4 + 30, Hpx), (22, 17, 15))
for i, im in enumerate(ims): strip.paste(im, (i * (Wpx + 10), 0))
strip.save(OUT + "_strip.png")
