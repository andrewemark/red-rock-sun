"""Register a photo of a wall to the lidar by its skyline, so a pixel on the photo becomes a point on the rock.
Run from the repo root:
  python tools/route_match/register.py solve <photo> <out.json> <x> <y> <search_m> <look_x> <look_y> <look_z> [vfov_min=35 vfov_max=90] [control]
      control (optional): known points seen on the photo, "px,py,x,y,z;px,py,x,y,z" (photo pixels, UTM, elevation); a skyline alone can fit a wrong camera.
      camera somewhere within search_m of (x, y) (UTM 11N), standing on the ground, looking roughly at (look_x, look_y, look_z).
      Fits position, direction, roll and field of view so the lidar's skyline matches the photo's (rock against blue sky).
  python tools/route_match/register.py check <photo> <cam.json> <out.jpg> [aerial]   photo | lidar render (draped with data/naip/<aerial>.jpg if named; also saves <out>_hit.npy) from the solved camera, skylines drawn
  python tools/route_match/register.py line <photo> <cam.json> <out.json>      the red route line on the photo -> points on the rock
The photo stays where it is (data/photos/, not in git); only the camera and derived points are written."""
import sys, json, numpy as np
sys.path.insert(0, "pipeline"); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import build_walls as B
from numba import njit, prange
from scipy import ndimage, optimize
from PIL import Image, ImageDraw
z = B.z; X0, Y0 = B.lx0, B.ly0; NC = 160                                  # columns the skyline is compared on
EYE = 1.6

def ground(x, y): return z[int(Y0 - y), int(x - X0)]
def basis(p):
    """p = x, y, yaw (deg from north, clockwise), pitch (deg up), roll (deg), vertical fov (deg)."""
    x, y, yaw, pit, roll, fov = p; a, e, r = np.radians([yaw, pit, roll])
    f = np.array([np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), np.sin(e)]); rt = np.array([np.cos(a), -np.sin(a), 0.0]); up = np.cross(rt, f)
    rt, up = rt * np.cos(r) + up * np.sin(r), up * np.cos(r) - rt * np.sin(r)
    return np.array([x, y, ground(x, y) + EYE]), f, rt, up

@njit
def hits(z, x0, y0, C, d, tmax):
    t = 2.0; tp = t
    while t < tmax:
        x = C[0] + d[0] * t; y = C[1] + d[1] * t; cc = int(x - x0); rr = int(y0 - y)
        if rr < 1 or cc < 1 or rr >= z.shape[0] - 1 or cc >= z.shape[1] - 1: return -1.0
        if z[rr, cc] >= C[2] + d[2] * t:
            lo = tp; hi = t
            for _ in range(6):
                m = 0.5 * (lo + hi)
                if z[int(y0 - (C[1] + d[1] * m)), int(C[0] + d[0] * m - x0)] >= C[2] + d[2] * m: hi = m
                else: lo = m
            return hi
        tp = t; t += 1.0 if t < 400 else 3.0
    return -1.0

@njit(parallel=True)
def sky_rows(z, x0, y0, C, f, rt, up, fl, asp, nc):
    """For each of nc columns: the image row (0 top .. 1 bottom) where sky ends, by bisection; -1 = no sky, 2 = all sky."""
    out = np.zeros(nc)
    for i in prange(nc):
        u = ((i + 0.5) / nc - 0.5) * asp
        def_top = f * fl + rt * u + up * 0.5; def_top = def_top / np.sqrt((def_top ** 2).sum())
        if hits(z, x0, y0, C, def_top, 2500.0) > 0: out[i] = -1.0; continue
        bot = f * fl + rt * u - up * 0.5; bot = bot / np.sqrt((bot ** 2).sum())
        if hits(z, x0, y0, C, bot, 2500.0) < 0: out[i] = 2.0; continue
        lo = 0.0; hi = 1.0
        for _ in range(9):
            m = 0.5 * (lo + hi); d = f * fl + rt * u + up * (0.5 - m); d = d / np.sqrt((d ** 2).sum())
            if hits(z, x0, y0, C, d, 2500.0) > 0: hi = m
            else: lo = m
        out[i] = hi
    return out

@njit(parallel=True)
def render(z, x0, y0, C, f, rt, up, fl, W, H):
    hit = np.full((H, W, 3), np.nan)
    for j in prange(H):
        for i in range(W):
            d = f * fl + rt * ((i + 0.5) / H - 0.5 * W / H) + up * (0.5 - (j + 0.5) / H); d = d / np.sqrt((d ** 2).sum())
            t = hits(z, x0, y0, C, d, 4000.0)
            if t > 0: hit[j, i, 0] = C[0] + d[0] * t; hit[j, i, 1] = C[1] + d[1] * t; hit[j, i, 2] = t
    return hit

def photo_sky(path):
    im = Image.open(path).convert("RGB"); A = np.asarray(im).astype(np.float32); r, g, b = A[..., 0], A[..., 1], A[..., 2]
    sky = (b > r * 1.15) & (b > g * 1.02) & (b > 90)                     # blue sky; text drawn on the sky is bridged below
    H, W = sky.shape; rock = ndimage.binary_opening(~sky, iterations=max(2, H // 250))  # drop letters and thin overlay marks
    rock = ndimage.binary_closing(rock, iterations=2)
    cols = np.linspace(0, W - 1, NC).astype(int); rows = np.full(NC, np.nan)
    for k, c in enumerate(cols):
        col = rock[:, c]; run = 0
        for j in range(H):                                               # first rock run longer than 6 % of the height: the wall, not a label
            run = run + 1 if col[j] else 0
            if run > 0.06 * H: rows[k] = (j - run + 1) / H; break
        if not sky[: int(H * 0.02) + 1, c].any() and np.isfinite(rows[k]) and rows[k] < 0.02: rows[k] = -1.0   # rock to the top edge: no sky here
    return im, rows, W / H

FMIN, FMAX = 15.0, 110.0; CTRL = np.zeros((0, 5)); PH = 1.0
def reproj(p, asp):
    C, f, rt, up = basis(p); fl = 0.5 / np.tan(np.radians(p[5] / 2)); v = CTRL[:, 2:5] - C; zc = v @ f
    u = fl * (v @ rt) / zc + 0.5 * asp; w = 0.5 - fl * (v @ up) / zc
    return np.where(zc > 0, np.hypot(u - CTRL[:, 0] / PH, w - CTRL[:, 1] / PH), 1.0)
def cost(p, rows, asp, x0y0, rad):
    if np.hypot(p[0] - x0y0[0], p[1] - x0y0[1]) > rad or not (FMIN <= p[5] <= FMAX) or abs(p[4]) > 8: return 2.0
    C, f, rt, up = basis(p); fl = 0.5 / np.tan(np.radians(p[5] / 2)); s = sky_rows(z, X0, Y0, C, f, rt, up, fl, asp, NC)
    ok = np.isfinite(rows); a = np.where(rows < 0, -0.05, rows); b = np.where(s < 0, -0.05, np.where(s > 1, 1.05, s))
    return float(np.mean(np.minimum(np.abs(a - b)[ok], 0.25))) + (2.0 * float(np.mean(np.minimum(reproj(p, asp), 0.5))) if len(CTRL) else 0.0)

mode = args[0]
if mode == "solve":
    photo, out = args[1], args[2]; x, y, rad, lx, ly, lz = map(float, args[3:9]); FMIN, FMAX = (float(args[9]), float(args[10])) if len(args) > 10 else (35.0, 90.0); fov0 = (FMIN + FMAX) / 2
    im, rows, asp = photo_sky(photo); PH = im.size[1]
    if len(args) > 11: CTRL = np.array([list(map(float, c.split(','))) for c in args[11].split(';')])
    print("skyline found on", int(np.isfinite(rows).sum()), "of", NC, "columns;", int((rows < 0).sum()), "with rock to the top edge")
    best = None; rng = np.random.default_rng(1)
    def guess(px, py):
        v = np.array([lx - px, ly - py, lz - ground(px, py) - EYE]); return [px, py, np.degrees(np.arctan2(v[0], v[1])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1]))), 0.0, fov0]
    cands = []
    for _ in range(8000):                                                # coarse: random positions and small changes of aim, cheap cost
        a = rng.uniform(0, 2 * np.pi); rr = rad * np.sqrt(rng.uniform()); p = guess(x + rr * np.sin(a), y + rr * np.cos(a))
        p[2] += rng.normal(0, 6); p[3] += rng.normal(0, 6); p[5] = rng.uniform(FMIN, FMAX); cands.append((cost(p, rows, asp, (x, y), rad), p))
    cands.sort(key=lambda t: t[0])
    for c0, p0 in cands[:16]:                                            # refine the best few
        r = optimize.minimize(cost, p0, args=(rows, asp, (x, y), rad), method="Nelder-Mead", options=dict(xatol=0.05, fatol=1e-5, maxiter=1500, initial_simplex=np.array([p0] + [np.array(p0) + np.eye(6)[i] * [8, 8, 3, 3, 2, 5][i] for i in range(6)])))
        if best is None or r.fun < best.fun: best = r
        print(f"  start {c0:.4f} -> {r.fun:.4f}  at {np.round(r.x, 1)}")
    p = best.x; C, *_ = basis(p)
    if len(CTRL): print('control points off by (px):', np.round(reproj(p, asp) * PH, 0))
    json.dump(dict(photo=photo, control=CTRL.tolist(), p=list(map(float, p)), camera=list(map(float, C)), skyline_error=best.fun, fields="x, y, yaw, pitch, roll, vfov"), open(out, "w"), indent=1)
    print("camera", np.round(C, 1), "yaw", round(p[2], 1), "pitch", round(p[3], 1), "roll", round(p[4], 1), "vfov", round(p[5], 1), "mean skyline error", f"{best.fun * 100:.2f} % of image height")
else:
    photo, cam, out = args[1], json.load(open(args[2])), args[3]; p = cam["p"]; im, rows, asp = photo_sky(photo); W, H = im.size
    C, f, rt, up = basis(p); fl = 0.5 / np.tan(np.radians(p[5] / 2))
    if mode == "check":
        h = 900; w = int(h * asp); hit = render(z, X0, Y0, C, f, rt, up, fl, w, h); ok = np.isfinite(hit[..., 0])
        rr = (Y0 - hit[..., 1][ok]).astype(int); cc = (hit[..., 0][ok] - X0).astype(int); L = np.array([0.5, 0.2, 0.8]); L /= np.linalg.norm(L)
        img = np.zeros((h, w, 3)); img[..., :] = (0.35, 0.5, 0.85); sh = (np.clip(B.nrm[rr, cc] @ L, 0, 1) * 0.8 + 0.2)[:, None]; img[ok] = sh * np.array([1, 0.92, 0.8])
        if len(args) > 4:                                               # drape an aerial flight: data/naip/<name>.jpg + .json (bbox)
            bb = json.load(open(f"data/naip/{args[4]}.json"))["bbox"]; A = np.asarray(Image.open(f"data/naip/{args[4]}.jpg").convert("RGB")).astype(np.float32) / 255; ah, aw = A.shape[:2]
            xs, ys = hit[..., 0][ok], hit[..., 1][ok]; ax_ = np.clip(((xs - bb[0]) / (bb[2] - bb[0]) * aw).astype(int), 0, aw - 1); ay_ = np.clip(((bb[3] - ys) / (bb[3] - bb[1]) * ah).astype(int), 0, ah - 1)
            img[ok] = np.clip(A[ay_, ax_] * 1.25 * (0.55 + 0.6 * sh), 0, 1)
        np.save(out + "_hit.npy", hit.astype(np.float32))
        R = Image.fromarray((img * 255).astype(np.uint8)); P = im.resize((w, h)); s = sky_rows(z, X0, Y0, C, f, rt, up, fl, asp, NC)
        for I, colr, other in [(P, (0, 255, 255), s), (R, (255, 0, 255), rows)]:
            d = ImageDraw.Draw(I); pts = [((k + 0.5) / NC * w, v * h) for k, v in enumerate(other) if np.isfinite(v) and 0 <= v <= 1]
            for q in pts: d.ellipse([q[0] - 2, q[1] - 2, q[0] + 2, q[1] + 2], fill=colr)
        S = Image.new("RGB", (2 * w + 10, h)); S.paste(P, (0, 0)); S.paste(R, (w + 10, 0)); S.save(out, quality=88); print("wrote", out, "(cyan on the photo: lidar skyline; magenta on the render: photo skyline)")
    elif mode == "line":
        A = np.asarray(im).astype(np.float32); r, g, b = A[..., 0], A[..., 1], A[..., 2]; red = (r > 140) & (r > 1.9 * g) & (r > 1.9 * b)
        lab, n = ndimage.label(ndimage.binary_dilation(red, iterations=4)); sz = ndimage.sum(red, lab, range(1, n + 1)); red &= np.isin(lab, 1 + np.nonzero(sz > 0.15 * sz.max())[0]); print('red pixels', int(red.sum()), 'in', int((sz > 0.15 * sz.max()).sum()), 'pieces'); ys = np.nonzero(red.any(1))[0]; pts = []
        for j in range(ys.max(), ys.min(), -max(1, H // 200)):           # bottom to top, centre of the red run on each row
            xs = np.nonzero(red[j])[0]
            if len(xs): pts.append((float(xs.mean()), float(j)))
        world = []
        for (px, py) in pts:
            d = f * fl + rt * ((px + 0.5) / H - 0.5 * asp) + up * (0.5 - (py + 0.5) / H); d /= np.linalg.norm(d); t = hits(z, X0, Y0, C, d, 4000.0)
            if t > 0: xw, yw = C[0] + d[0] * t, C[1] + d[1] * t; world.append([float(xw), float(yw), float(ground(xw, yw)), px, py])
        json.dump(dict(photo=photo, fields="x, y, elevation, photo px, photo py (bottom of the line first)", points=world), open(out, "w"))
        W_ = np.array(world); print(len(world), "points; start", W_[0, :3].round(0), "top", W_[-1, :3].round(0))
