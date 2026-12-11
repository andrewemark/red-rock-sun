"""Picking page: match features between a photo of a wall and the lidar, then solve the photo's camera.
Run from the repo root:
  python tools/route_match/pick.py <photo> <id> [port=8011] [--cam x,y,yaw,pitch,roll,vfov[,cx,cy[,height]]]
                                   [--terrain pine-creek] [--aerial <name in data/naip>] [--no-skyline] [--colour]
Open http://localhost:<port>. Left: the photo. Right: the lidar seen from the current camera guess. Click a feature on
one side, then the same feature on the other; six or more pairs, spread over the frame and in depth, then Solve.
Mode "draw a face outline": click round a face on the photo, name it, Close outline. The lidar cells seen inside it are
tinted in the lidar views and saved to pipeline/photos/<id>-faces.json for the wall build.
The "Lidar camera" buttons turn, tilt, zoom and move the lidar view by hand when the first guess is far off.
To judge a solve: "Photo shows" blends the lidar over the photo or alternates squares of the two; "lidar edges" draws the lidar's rock edges on it.
When the photo has blue sky behind the rock, the skyline is fitted together with the pairs (--no-skyline turns that off).
The camera and the pairs are saved to pipeline/photos/<id>.json (no photo data; the photo stays in data/photos/).
A first guess is needed: --cam (UTM 11N position, yaw degrees clockwise from north, pitch up, roll, vertical field of
view; cx, cy = image-centre shift as a share of image height, for cropped photos), or an existing <id>.json.
Check points: tick "hold out" beside a pair and it is left out of the solve; its error is then a measured one.
Mode "trace a route line": click along a route's line on the photo from the bottom up, name it, Save line. The clicks are
kept in <id>.json (`traces`); tools/route_match/cast.py puts them on the rock. A second line named "<route> belays" holds one
click per belay (drawn as yellow rings): cast.py turns them into pitch lengths. autotrace.py proposes both from a topo's colours.
Other tools use this file's functions with `import pick` after setting sys.argv to [prog, photo, id, ...]."""
import sys, os, io, json, threading, numpy as np
sys.path.insert(0, "pipeline"); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import build_walls as B
from numba import njit, prange
from scipy import optimize, ndimage
from PIL import Image, ImageDraw
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PHOTO, PID = args[0], args[1]
PORT = int(args[2]) if len(args) > 2 and not args[2].startswith("--") else 8011
opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
B.use_terrain(opt("--terrain", "pine-creek"))                             # the terrain square (pipeline/region.json) the wall lies in
OUT = f"pipeline/photos/{PID}.json"; os.makedirs("pipeline/photos", exist_ok=True)
z = B.z; X0, Y0 = B.lx0, B.ly0
ZF = B.zf; FX0, FY0, FRES = B.fx0, B.fy0, float(B.TF.a); FAR_MAX = 30000.0      # the far grid, for what lies beyond the square
_gy, _gx = np.gradient(ZF, FRES); FNRM = np.dstack([-_gx, _gy, np.ones_like(ZF)]); FNRM /= np.linalg.norm(FNRM, axis=2, keepdims=True)   # row 0 is north
IM = Image.open(PHOTO).convert("RGB"); PW, PH = IM.size; ASP = PW / PH
RH = 1100; RW = int(RH * ASP)                                             # size of the lidar picture and the edge overlay
NEAR = 25.0                                                               # metres in front of the camera that rays ignore
EDGE_MIN = 150.0                                                          # no edges drawn for terrain nearer than this (m)
MARGIN = 1.25                                                             # the lidar picture shows this much more than the photo's frame

def ground(x, y):
    """Ground height at x, y: the 1 m square, or the far grid for a camera that stands outside it (a photo of a big wall
    from kilometres away, Mt. Wilson 2026-12-10)."""
    r = int(Y0 - y); c = int(x - X0)
    if 1 <= r < z.shape[0] - 1 and 1 <= c < z.shape[1] - 1: return z[r, c]
    fr = min(max(int((FY0 - y) / FRES), 0), ZF.shape[0] - 1); fc = min(max(int((x - FX0) / FRES), 0), ZF.shape[1] - 1); return ZF[fr, fc]

def basis(p):
    """p = x, y, yaw, pitch, roll, vfov, cx, cy, height above ground. Returns camera position, forward, right, up, focal length (image heights)."""
    x, y, yaw, pit, roll, fov = p[:6]; a, e, r = np.radians([yaw, pit, roll])
    f = np.array([np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), np.sin(e)]); rt = np.array([np.cos(a), -np.sin(a), 0.0]); up = np.cross(rt, f)
    rt, up = rt * np.cos(r) + up * np.sin(r), up * np.cos(r) - rt * np.sin(r)
    return np.array([x, y, ground(x, y) + p[8]]), f, rt, up, 0.5 / np.tan(np.radians(fov / 2))

def project(p, P):
    """World points (n, 3) -> photo pixels (n, 2) and distance along the view."""
    C, f, rt, up, fl = basis(p); v = np.asarray(P, float) - C; zc = v @ f; zs = np.where(zc > 1, zc, 1.0)
    return np.stack([(fl * (v @ rt) / zs + p[6] + 0.5 * ASP) * PH, (0.5 + p[7] - fl * (v @ up) / zs) * PH], -1), zc

@njit
def far_hit(C, d, t):
    """Beyond the detailed square: the ray goes on over the coarse far grid (ZF, 30 m), so distant ridges are drawn and can
    be clicked. A point on it is good to about half a far cell, which at several kilometres is a few photo pixels."""
    while t < FAR_MAX:
        fc = (C[0] + d[0] * t - FX0) / FRES - 0.5; fr = (FY0 - (C[1] + d[1] * t)) / FRES - 0.5; c0 = int(fc); r0 = int(fr)
        if r0 < 0 or c0 < 0 or r0 >= ZF.shape[0] - 1 or c0 >= ZF.shape[1] - 1: return -1.0
        a = fc - c0; b = fr - r0
        h = (ZF[r0, c0] * (1 - a) + ZF[r0, c0 + 1] * a) * (1 - b) + (ZF[r0 + 1, c0] * (1 - a) + ZF[r0 + 1, c0 + 1] * a) * b
        if h - t * t / 1.46e7 >= C[2] + d[2] * t: return t              # earth's curve and refraction, as in the horizon code
        t += 10.0
    return -1.0

@njit
def enters(z, x0, y0, C, d, t):
    """Distance along the ray, beyond t, at which it comes into the 1 m square (2 cells inside its edge); -1 if it never does."""
    lo = t; hi = 1e12
    for k in range(2):
        a = x0 + 2.0 if k == 0 else y0 - z.shape[0] + 2.0; b = x0 + z.shape[1] - 2.0 if k == 0 else y0 - 2.0
        if abs(d[k]) < 1e-12:
            if C[k] < a or C[k] > b: return -1.0
        else:
            t1 = (a - C[k]) / d[k]; t2 = (b - C[k]) / d[k]; lo = max(lo, min(t1, t2)); hi = min(hi, max(t1, t2))
    return lo + 0.5 if hi > lo + 1.0 and lo > t else -1.0

@njit
def hits(z, x0, y0, C, d, tmax):
    t = 2.0; tp = t
    while t < tmax:
        x = C[0] + d[0] * t; y = C[1] + d[1] * t; cc = int(x - x0); rr = int(y0 - y)
        if rr < 1 or cc < 1 or rr >= z.shape[0] - 1 or cc >= z.shape[1] - 1:
            te = enters(z, x0, y0, C, d, t)                              # a camera outside the square: does the ray come into it further on?
            if te < 0: return far_hit(C, d, t)
            tf = far_hit(C, d, t)                                        # over the far grid until then
            if 0 < tf < te: return tf
            t = te; tp = t; tmax = te + tmax; continue
        if z[rr, cc] >= C[2] + d[2] * t:
            lo = tp; hi = t
            for _ in range(7):
                m = 0.5 * (lo + hi)
                if z[int(y0 - (C[1] + d[1] * m)), int(C[0] + d[0] * m - x0)] >= C[2] + d[2] * m: hi = m
                else: lo = m
            return hi
        tp = t; t += 0.7 if t < 700 else 2.5
    return -1.0

@njit(parallel=True)
def render(z, x0, y0, C, f, rt, up, fl, cx, cy, asp, W, H):
    hit = np.full((H, W, 4), np.nan)                                       # x, y, elevation of the point hit, distance
    for j in prange(H):
        for i in range(W):
            d = f * fl + rt * ((i + 0.5) / H - 0.5 * asp - cx) + up * (0.5 + cy - (j + 0.5) / H); d = d / np.sqrt((d ** 2).sum())
            t = hits(z, x0, y0, C + d * NEAR, d, 5000.0)                 # skip the ground at the photographer's feet
            if t > 0:
                t += NEAR
            if t > 0: hit[j, i, 0] = C[0] + d[0] * t; hit[j, i, 1] = C[1] + d[1] * t; hit[j, i, 2] = C[2] + d[2] * t; hit[j, i, 3] = t
    return hit

NCOL = 72                                                                 # columns the skyline is compared on
SKYW = 0.5                                                                # weight of one skyline column against one clicked pair

def sky_mask():
    """The photo's sky: brighter in blue than in red, smooth, and joined to the top edge. Labels, arrows and legend boxes
    drawn on the sky are holes in it and are filled. (Colour alone fails: hazy shaded cliffs are as blue as a pale sky.)"""
    A = np.asarray(IM).astype(np.float32); r, g, b = A[..., 0], A[..., 1], A[..., 2]; k = max(1.0, PH / 900)
    rough = ndimage.gaussian_gradient_magnitude(A.mean(-1), k) * k
    sky = (b > r * 1.1) & (b > 100) & (b > g * 0.85) & (rough < 5.0)
    sky = ndimage.binary_opening(sky, iterations=int(2 * k)); sky = ndimage.binary_erosion(ndimage.binary_dilation(sky, iterations=int(3 * k)), iterations=int(3 * k), border_value=1)
    pad = np.pad(sky, ((1, 0), (1, 1)), constant_values=True); lab, _ = ndimage.label(pad); pad = ndimage.binary_fill_holes(lab == lab[0, 0])
    return pad[1:, 1:-1]

def photo_sky(ncol=NCOL):
    """Row (0 top .. 1 bottom) where the sky ends in each of ncol columns; nan = nothing to compare in that column (no sky
    at its top, or the sky ends on a white legend box)."""
    sky = sky_mask(); cols = np.linspace(0, PW - 1, ncol).astype(int); rows = np.full(ncol, np.nan)
    if sky.mean() < 0.02: return rows
    A = np.asarray(IM).astype(np.float32); paper = A.min(-1) > 215; d = max(4, PH // 30)   # a white legend box is not a skyline
    for k, c in enumerate(cols):
        if not sky[: max(3, PH // 100), c].any(): continue
        ns = np.nonzero(~sky[:, c])[0]
        if len(ns) and ns[0] > 0.03 * PH and paper[ns[0] + 2:ns[0] + 2 + d, max(c - 3, 0):c + 4].mean() < 0.3: rows[k] = ns[0] / PH   # at the very top: a box, or rock that runs out of the frame
    return rows

def exif_fov():
    """Vertical field of view of the uncropped frame from the photo's own lens data (35 mm-equivalent focal length), or None.
    A cropped photo shows less, so this is an upper limit."""
    try:
        f35 = Image.open(PHOTO).getexif().get_ifd(0x8769).get(0xA405)
        return float(np.degrees(2 * np.arctan((12.0 if PW >= PH else 18.0) / float(f35)))) if f35 else None
    except Exception: return None

@njit(parallel=True)
def sky_rows(z, x0, y0, C, f, rt, up, fl, cx, cy, asp, nc):
    out = np.zeros(nc)
    for i in prange(nc):
        u = (i / (nc - 1)) * asp - 0.5 * asp - cx
        d = f * fl + rt * u + up * (0.5 + cy); d = d / np.sqrt((d ** 2).sum())
        if hits(z, x0, y0, C + d * NEAR, d, 4000.0) > 0: out[i] = -0.05; continue
        d = f * fl + rt * u + up * (-0.5 + cy); d = d / np.sqrt((d ** 2).sum())
        if hits(z, x0, y0, C + d * NEAR, d, 4000.0) < 0: out[i] = 1.05; continue
        lo = 0.0; hi = 1.0
        for _ in range(10):
            m = 0.5 * (lo + hi); d = f * fl + rt * u + up * (0.5 - m + cy); d = d / np.sqrt((d ** 2).sum())
            if hits(z, x0, y0, C + d * NEAR, d, 4000.0) > 0: hi = m
            else: lo = m
        out[i] = hi
    return out

# The skyline from one place, read once. What a camera can see from a place does not depend on where it points or how far
# it zooms, so a tool that tries many cameras at one ground position (standpoint.py, farfit.py, gullyfit.py, linefit.py) need
# not cast rays for each: one march outward per compass direction gives the skyline's height in that direction, and each
# trial camera only looks it up. ROUTE_MATCH_SLOW=1 in the environment casts rays every time, as before 2026-12-11.
SLOW = bool(os.environ.get("ROUTE_MATCH_SLOW"))

@njit
def march(z, x0, y0, C, sx, sy, s0, tlo, thi, tanel, row):
    """One march outward from C in the map direction sx, sy, from s0 metres out: returns the tangent of the skyline's
    height there (it stops once that passes thi) and fills row[r] with the distance to the rock seen at height tanel[r]
    (on a surface with one height per map point the distance only grows as a ray tilts up, so one march fills a whole
    vertical slice of the view). Over the 1 m square where the line crosses it and the far grid before and after, as hits()."""
    ne = len(row); r = 0; top = tlo - 1e-9; lo = s0; hi = 1e12
    for k in range(2):                                                     # where the line is inside the square (2 cells in from its edge)
        d = sx if k == 0 else sy; a = x0 + 2.0 if k == 0 else y0 - z.shape[0] + 2.0; b = x0 + z.shape[1] - 2.0 if k == 0 else y0 - 2.0
        if abs(d) < 1e-12:
            if C[k] < a or C[k] > b: hi = -1.0
        else:
            t1 = (a - C[k]) / d; t2 = (b - C[k]) / d; lo = max(lo, min(t1, t2)); hi = min(hi, max(t1, t2))
    if hi <= lo: lo = 1e12; hi = 1e12
    s = s0
    for ph in range(3):
        if ph == 1:
            s = max(s, lo)
            while top < thi and s < hi:
                tn = (z[int(y0 - (C[1] + sy * s)), int(C[0] + sx * s - x0)] - C[2]) / s
                if tn > top:
                    top = tn
                    while r < ne and tanel[r] <= tn: row[r] = s * np.sqrt(1 + tanel[r] ** 2); r += 1
                s += 0.5
        else:
            lim = min(lo, FAR_MAX) if ph == 0 else FAR_MAX
            while top < thi and s < lim:
                fc = (C[0] + sx * s - FX0) / FRES - 0.5; fr = (FY0 - (C[1] + sy * s)) / FRES - 0.5; c0 = int(fc); r0 = int(fr)
                if r0 < 0 or c0 < 0 or r0 >= ZF.shape[0] - 1 or c0 >= ZF.shape[1] - 1: break
                p = fc - c0; q = fr - r0
                h = (ZF[r0, c0] * (1 - p) + ZF[r0, c0 + 1] * p) * (1 - q) + (ZF[r0 + 1, c0] * (1 - p) + ZF[r0 + 1, c0 + 1] * p) * q
                tn = (h - s * s / 1.46e7 - C[2]) / s                       # earth's curve and refraction, as far_hit
                if tn > top:
                    top = tn
                    while r < ne and tanel[r] <= tn: row[r] = s * np.sqrt(1 + tanel[r] ** 2); r += 1
                s += 10.0
    return top

SKIP = NEAR + 2.0                                                         # a cast ray first meets the ground this far along it (hits() starts 2 m on)
NN = int(SKIP / 0.25) + 1

@njit(parallel=True)
def horizon(z, x0, y0, C, az0, daz, tlo, thi, HZ, NR):
    """HZ[i]: tangent of the skyline's height in the compass direction az0 + i * daz (radians), seen from C, over the
    ground further than SKIP metres out on the map. NR[i, j]: the same over the ground from 0.25 * j metres out to SKIP:
    a cast ray ignores what lies within SKIP metres along it, which on the map is less far the steeper it points."""
    none = np.zeros(0); nor = np.zeros(0, np.float32)
    for i in prange(len(HZ)):
        az = az0 + i * daz; sx = np.sin(az); sy = np.cos(az); HZ[i] = march(z, x0, y0, C, sx, sy, SKIP, tlo, thi, none, nor); top = -1e9
        for j in range(NN - 1, 0, -1):
            NR[i, j] = top; s = 0.25 * j - 0.125; cc = int(C[0] + sx * s - x0); rr = int(y0 - (C[1] + sy * s))
            if rr >= 1 and cc >= 1 and rr < z.shape[0] - 1 and cc < z.shape[1] - 1: top = max(top, (z[rr, cc] - C[2]) / s)
        NR[i, 0] = top

@njit
def sees_ground(HZ, NR, az0, daz, thi, d):
    """Does the ray d meet the ground? 1 yes, 0 no (sky), -1 the table does not reach there."""
    g = np.sqrt(d[0] ** 2 + d[1] ** 2)
    if d[2] > 5.6 * g: return 0                                            # within 10 degrees of straight up
    tn = d[2] / g; x = ((np.arctan2(d[0], d[1]) - az0) % (2 * np.pi)) / daz; n = len(HZ)
    if x > n - 1: return -1
    i = min(int(x), n - 2); w = x - i; j = min(int(np.ceil(SKIP * g / np.sqrt(g * g + d[2] * d[2]) / 0.25)), NN - 1)
    hz = max(HZ[i], NR[i, j]) * (1 - w) + max(HZ[i + 1], NR[i + 1, j]) * w
    if tn > thi: return 0 if hz < thi else -1                              # above the table: sky if the skyline is inside it
    return 1 if tn <= hz else 0

@njit
def sky_rows_table(HZ, NR, az0, daz, thi, f, rt, up, fl, cx, cy, asp, out):
    """sky_rows, asking the table instead of casting rays. False if a ray left the table."""
    nc = len(out)
    for i in range(nc):
        u = (i / (nc - 1)) * asp - 0.5 * asp - cx
        k = sees_ground(HZ, NR, az0, daz, thi, f * fl + rt * u + up * (0.5 + cy))
        if k < 0: return False
        if k == 1: out[i] = -0.05; continue
        k = sees_ground(HZ, NR, az0, daz, thi, f * fl + rt * u + up * (-0.5 + cy))
        if k < 0: return False
        if k == 0: out[i] = 1.05; continue
        lo = 0.0; hi = 1.0
        for _ in range(14):
            m = 0.5 * (lo + hi)
            if sees_ground(HZ, NR, az0, daz, thi, f * fl + rt * u + up * (0.5 - m + cy)) == 1: hi = m
            else: lo = m
        out[i] = hi
    return True

def frame_span(p):
    """The compass directions (from, to; radians, to > from) and the heights (lowest, highest; radians) inside camera p's frame."""
    C, f, rt, up, fl = basis(p); t = np.linspace(-0.5, 0.5, 41); uu = np.r_[t * ASP, t * ASP, np.full(41, -0.5 * ASP), np.full(41, 0.5 * ASP)] - p[6]; vv = np.r_[np.full(41, 0.5), np.full(41, -0.5), t, t] + p[7]
    d = f * fl + rt * uu[:, None] + up * vv[:, None]; c = np.radians(p[2]); az = (np.arctan2(d[:, 0], d[:, 1]) - c + np.pi) % (2 * np.pi) - np.pi; el = np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1]))
    return c + az.min(), c + az.max(), el.min(), el.max()

class Horizon:
    """The skyline from where camera p stands, over p's frame and a margin; given `old` (the same place), over both."""
    def __init__(s, p, old=None):
        a0, a1, _, top = frame_span(p); m = np.radians(max(4.0, 0.25 * p[5])); a0 -= m; a1 += m; top += m; fov = p[5]
        if old is not None:
            lo = (a0 - old.a0 + np.pi) % (2 * np.pi) - np.pi; hi = lo + (a1 - a0); a0 = old.a0 + min(0.0, lo); a1 = old.a0 + max(old.a1 - old.a0, hi); top = max(top, old.top); fov = min(fov, old.fov)
        s.a0, s.a1, s.top, s.fov = a0, min(a1, a0 + 2 * np.pi - 1e-6), min(top, 1.4), fov; s.C = basis(p)[0]
        s.daz = np.radians(fov) / PH; s.thi = np.tan(s.top); s.HZ = np.zeros(int((s.a1 - s.a0) / s.daz) + 2); s.NR = np.zeros((len(s.HZ), NN)); s.buf = np.zeros(NCOL)
        horizon(z, X0, Y0, s.C, s.a0, s.daz, np.tan(-1.4), s.thi, s.HZ, s.NR)
    def rows(s, p, f, rt, up, fl):
        """sky_rows for camera p (standing at this place), or None if p looks out of the table or zooms far past its detail."""
        return s.buf if p[5] > 0.6 * s.fov and sky_rows_table(s.HZ, s.NR, s.a0, s.daz, s.thi, f, rt, up, fl, p[6], p[7], ASP, s.buf) else None

_HZ = dict(key=None, n=0, h=None)                                         # the place asked about last, how often in a row, its table
def sky_err(p):
    """Photo skyline minus lidar skyline, pixels, for the columns that have sky. From the fourth camera in a row at one
    place it is read from that place's table; a search that moves the camera each time (the picking page's) casts rays."""
    C, f, rt, up, fl = basis(p)
    if not SLOW:
        key = (float(p[0]), float(p[1]), float(p[8]))
        if key != _HZ["key"]: _HZ.update(key=key, n=1, h=None)
        else: _HZ["n"] += 1
        if _HZ["n"] > 3:
            r = _HZ["h"].rows(p, f, rt, up, fl) if _HZ["h"] is not None else None
            if r is None: _HZ["h"] = Horizon(p, _HZ["h"]); r = _HZ["h"].rows(p, f, rt, up, fl)
            if r is not None: return (r - SKY)[SKYOK] * PH
    return (sky_rows(z, X0, Y0, C, f, rt, up, fl, p[6], p[7], ASP, NCOL) - SKY)[SKYOK] * PH

_AER = {}
def aerial():
    """The aerial image draped on the lidar: --aerial <name>, else the smallest (then newest) one in data/naip/ that covers the rock 400 m in front of the camera."""
    import glob
    c = S["cam"]; a = np.radians(c[2]); tx, ty = c[0] + np.sin(a) * 400, c[1] + np.cos(a) * 400
    area = lambda n: (lambda bb: (bb[2] - bb[0]) * (bb[3] - bb[1]))(json.load(open(f"data/naip/{n}.json"))["bbox"])
    names = [opt("--aerial")] if opt("--aerial") else sorted((os.path.basename(g)[:-5] for g in glob.glob("data/naip/*.json")), key=lambda n: (area(n), -int(n[-4:]) if n[-4:].isdigit() else 0))   # the smallest image that covers it, newest first
    for name in names:
        if not os.path.exists(f"data/naip/{name}.jpg"): continue
        bb = json.load(open(f"data/naip/{name}.json"))["bbox"]
        if opt("--aerial") or (bb[0] < tx < bb[2] and bb[1] < ty < bb[3]):
            if name not in _AER: _AER.clear(); _AER[name] = np.asarray(Image.open(f"data/naip/{name}.jpg").convert("RGB")).astype(np.float32)
            return bb, _AER[name]
    return None, None

S = dict(cam=None, pairs=[], hit=None, rcam=None, ver=0, err=None, outlines={}, faces={}, traces={})
SKY = photo_sky(); SKYOK = np.isfinite(SKY); USE_SKY = bool(SKYOK.sum() >= 20 and "--no-skyline" not in args)
FCOL = [(90, 220, 240), (240, 120, 220), (250, 220, 90), (130, 240, 130)]   # one tint per face outline
LOCK = threading.Lock()

def jpg(a): b = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(b, "JPEG", quality=88); return b.getvalue()

def redraw():
    """Lidar picture from the current camera (a little wider than the photo), and the lidar's edges at the photo's own framing."""
    p = list(S["cam"]); rp = p[:]; rp[5] = np.degrees(2 * np.arctan(np.tan(np.radians(p[5] / 2)) * MARGIN)); rp[6] = p[6] / MARGIN; rp[7] = p[7] / MARGIN
    C, f, rt, up, fl = basis(rp); hit = render(z, X0, Y0, C, f, rt, up, fl, rp[6], rp[7], ASP, RW, RH); ok = np.isfinite(hit[..., 0])
    rr = np.clip((Y0 - np.where(ok, hit[..., 1], Y0 - 5)).astype(int), 0, z.shape[0] - 1); cc = np.clip((np.where(ok, hit[..., 0], X0 + 5) - X0).astype(int), 0, z.shape[1] - 1)
    n = B.nrm[rr, cc]
    far = ok & ((hit[..., 0] < X0 + 1) | (hit[..., 0] > X0 + z.shape[1] - 1) | (hit[..., 1] > Y0 - 1) | (hit[..., 1] < Y0 - z.shape[0] + 1))   # hit the far grid: shade it from that grid's own slopes
    if far.any():
        fr_ = np.clip(((FY0 - hit[..., 1][far]) / FRES).astype(int), 0, ZF.shape[0] - 1); fc_ = np.clip(((hit[..., 0][far] - FX0) / FRES).astype(int), 0, ZF.shape[1] - 1); n[far] = FNRM[fr_, fc_]
    L = rt * -0.55 + up * 0.45 - f * 0.7; L /= np.linalg.norm(L); sh = 0.25 + 0.75 * np.clip(n @ L, 0, 1)
    plain = np.zeros((RH, RW, 3), np.float32); plain[...] = (70, 100, 170); plain[ok] = (sh[ok] * 255)[:, None] * np.array([1.0, 0.95, 0.86])
    drape = plain.copy(); bb, A = aerial()
    if A is not None:
        ah, aw = A.shape[:2]; ax = np.clip((hit[..., 0][ok] - bb[0]) / (bb[2] - bb[0]) * aw, 0, aw - 1).astype(int); ay = np.clip((bb[3] - hit[..., 1][ok]) / (bb[3] - bb[1]) * ah, 0, ah - 1).astype(int)
        inb = (hit[..., 0][ok] > bb[0]) & (hit[..., 0][ok] < bb[2]) & (hit[..., 1][ok] > bb[1]) & (hit[..., 1][ok] < bb[3])   # outside the aerial image: keep the plain shading
        drape[ok] = np.where(inb[:, None], A[ay, ax] * 1.35 * (0.5 + 0.6 * sh[ok])[:, None], plain[ok])
    # edges at the photo's framing
    C, f, rt, up, fl = basis(p); h2 = render(z, X0, Y0, C, f, rt, up, fl, p[6], p[7], ASP, RW, RH); t = np.where(np.isfinite(h2[..., 3]), h2[..., 3], 6000.0); e = np.zeros((RH, RW), bool)
    e[:, 1:] |= np.abs(np.diff(t, axis=1)) > 0.03 * np.minimum(t[:, 1:], t[:, :-1]); e[1:, :] |= np.abs(np.diff(t, axis=0)) > 0.03 * np.minimum(t[1:, :], t[:-1, :])
    near = ndimage.minimum_filter(t, 3) < EDGE_MIN; e &= ~near                 # ground close to the camera is seen edge-on: its grid cells draw as stair-steps
    ok2 = np.isfinite(h2[..., 0]); r2 = np.clip((Y0 - np.where(ok2, h2[..., 1], Y0 - 5)).astype(int), 0, z.shape[0] - 1); c2 = np.clip((np.where(ok2, h2[..., 0], X0 + 5) - X0).astype(int), 0, z.shape[1] - 1)
    s2 = 0.25 + 0.75 * np.clip(B.nrm[r2, c2] @ L, 0, 1); match = np.zeros((RH, RW, 3), np.float32); match[...] = (70, 100, 170); match[ok2] = (s2[ok2] * 255)[:, None] * np.array([1.0, 0.95, 0.86])
    if A is not None:
        ax = np.clip((h2[..., 0][ok2] - bb[0]) / (bb[2] - bb[0]) * aw, 0, aw - 1).astype(int); ay = np.clip((bb[3] - h2[..., 1][ok2]) / (bb[3] - bb[1]) * ah, 0, ah - 1).astype(int)
        inb = (h2[..., 0][ok2] > bb[0]) & (h2[..., 0][ok2] < bb[2]) & (h2[..., 1][ok2] > bb[1]) & (h2[..., 1][ok2] < bb[3])
        match[ok2] = np.where(inb[:, None], A[ay, ax] * 1.35 * (0.5 + 0.6 * s2[ok2])[:, None], match[ok2])
    # face outlines drawn on the photo: the lidar cells seen inside each one, tinted in every lidar picture
    S["faces"] = {}
    for k, (name, o) in enumerate(S["outlines"].items()):
        m = Image.new("L", (RW, RH), 0); ImageDraw.Draw(m).polygon([(x * RH / PH, y * RH / PH) for x, y in o["px"]], fill=1); m = np.asarray(m).astype(bool) & ok2
        fm = np.zeros(z.shape, bool); fm[r2[m], c2[m]] = True; fm = ndimage.binary_closing(fm, iterations=2); cells = np.flatnonzero(fm); S["faces"][name] = cells
        if len(cells):
            rws, cls = np.divmod(cells, z.shape[1]); st = B.slope[rws, cls] > 50; a = np.radians(B.aspect[rws, cls][st])
            o.update(cells=int(len(cells)), zmin=float(z[rws, cls].min()), zmax=float(z[rws, cls].max()), steep=float(st.mean()),
                     aspect=(float(np.degrees(np.arctan2(np.sin(a).mean(), np.cos(a).mean())) % 360) if st.any() else None))
        col = np.array(FCOL[k % len(FCOL)], np.float32)
        for img, R_, C_, okm in ((drape, rr, cc, ok), (plain, rr, cc, ok), (match, r2, c2, ok2)):
            inm = np.isin(R_.astype(np.int64) * z.shape[1] + C_, cells) & okm; img[inm] = img[inm] * 0.5 + col * 0.5
    S["match"] = jpg(match)                                               # the lidar at the photo's own framing, for blending over it
    e = ndimage.binary_dilation(e); rgba = np.zeros((RH, RW, 4), np.uint8); rgba[e] = (0, 255, 255, 255); b = io.BytesIO(); Image.fromarray(rgba).save(b, "PNG")
    S.update(hit=hit, rcam=rp, plain=jpg(plain), drape=jpg(drape), edges=b.getvalue(), ver=S["ver"] + 1)

def rproj(P):
    """World points -> pixels of the lidar picture."""
    rp = S["rcam"]; C, f, rt, up, fl = basis(rp); v = np.asarray(P, float).reshape(-1, 3) - C; zc = np.maximum(v @ f, 1.0)
    return np.stack([(fl * (v @ rt) / zc + rp[6] + 0.5 * ASP) * RH, (0.5 + rp[7] - fl * (v @ up) / zc) * RH], -1)

DSTEP = np.array([2e-6, 2e-7, 2e-3, 1e-2, 2e-2, 1e-2, 0.2, 0.2, 0.3])        # relative steps for the solver's derivatives: the skyline is read to about
                                                                          # 2 px, so with the default (tiny) step it never pulled on the fit at all
def solve():
    use = [q for q in S["pairs"] if not q.get("hold")]                    # pairs marked "hold out" are check points: not in the fit
    P = np.array([[q["X"], q["Y"], q["Z"]] for q in use]); px = np.array([[q["px"], q["py"]] for q in use]); n = len(P)
    # the fewer the pairs, the less is solved: 2 = aim and zoom, 3 = + roll, 4 = + position, 6 = + image centre, 8 = + eye height
    free = [2, 3, 5] + ([4] if n >= 3 else []) + ([0, 1] if n >= 4 else []) + ([6, 7] if n >= 6 else []) + ([8] if n >= 8 else []); free.sort()
    lo = np.array([-1e9, -1e9, -720, -30, -12, 4, -1.2, -1.2, 0.5]); hi = np.array([1e9, 1e9, 720, 89, 12, 110, 1.2, 1.2, 400])   # height: a photo taken from a route is far above the lidar's ground at its x, y
    def res(q, base):
        p = np.array(base, float); p[free] = q
        if not (X0 + 20 < p[0] < X0 + z.shape[1] - 20 and Y0 - z.shape[0] + 20 < p[1] < Y0 - 20): return np.full(2 * n + (int(SKYOK.sum()) if USE_SKY else 0), 1e3)
        uv, zc = project(p, P); r = np.where(zc[:, None] > 1, (uv - px), 2000.0).ravel()
        return np.concatenate([r, SKYW * np.clip(sky_err(p), -200, 200)]) if USE_SKY else r
    best = None; rng = np.random.default_rng(0); c0 = np.array(S["cam"], float)
    for k in range(14 if USE_SKY else 40):                                                    # several starts: the fit has more than one valley
        b = c0.copy()
        if k and 0 in free: b[0] += rng.normal(0, 120); b[1] += rng.normal(0, 120)
        if k: b[5] = float(np.clip(b[5] * np.exp(rng.normal(0, 0.3)), 6, 100))
        if k:                                                              # aim the start at the middle of the points
            v = P.mean(0) - np.array([b[0], b[1], ground(b[0], b[1]) + b[8]]); b[2] = np.degrees(np.arctan2(v[0], v[1])) % 360; b[3] = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
        try: r = optimize.least_squares(res, b[free], args=(b,), bounds=(lo[free], hi[free]), loss="soft_l1", f_scale=15.0, x_scale=np.array([20, 20, 2, 2, 1, 3, 0.03, 0.03, 2])[free], max_nfev=120 if USE_SKY else 400, diff_step=DSTEP[free] if USE_SKY else None)
        except Exception: continue
        if best is None or r.cost < best[0]: p = b.copy(); p[free] = r.x; best = (r.cost, p)
    for _ in range(2):                                                     # polish: first direction, zoom and image centre at the best position, then everything
        for fr in ([2, 3, 4, 5, 6, 7], free):
            fr = [i for i in fr if i in free]; free_, free[:] = free[:], fr; b = best[1].copy()
            r = optimize.least_squares(res, b[fr], args=(b,), bounds=(lo[fr], hi[fr]), loss="soft_l1", f_scale=15.0, x_scale=np.array([20, 20, 2, 2, 1, 3, 0.03, 0.03, 2])[fr], max_nfev=300, diff_step=DSTEP[fr] if USE_SKY else None)
            if r.cost < best[0]: b[fr] = r.x; best = (r.cost, b)
            free[:] = free_
    S["cam"] = [float(v) for v in best[1]]; S["err"] = errors(S["cam"], len(free)); redraw(); save()

def errors(p, nfree=None):
    """Error of every pair under camera p, in pixels and in metres on the rock; root mean square over the pairs used in the
    solve and, apart, over the held-out ones."""
    A = S["pairs"]; P = np.array([[q["X"], q["Y"], q["Z"]] for q in A]); px = np.array([[q["px"], q["py"]] for q in A])
    uv, zc = project(p, P); e = np.hypot(*(uv - px).T); m = e / PH / basis(p)[4] * zc; h = np.array([bool(q.get("hold")) for q in A]); rms = lambda v: float(np.sqrt((v ** 2).mean())) if len(v) else None
    return dict(px=[float(v) for v in e], m=[float(v) for v in m], rms_px=rms(e[~h]), rms_m=rms(m[~h]), held=int(h.sum()), held_px=rms(e[h]), held_m=rms(m[h]), free=nfree,
                sky_px=(float(np.abs(sky_err(p)).mean()) if USE_SKY else None), sky_cols=int(SKYOK.sum()))

def save():
    C = basis(S["cam"])[0]
    json.dump(dict(photo=PHOTO, size=[PW, PH], fields="camera p = x, y, yaw, pitch, roll, vfov, cx, cy, height above ground (UTM 11N, degrees, cx/cy as a share of image height)",
                   p=S["cam"], camera_xyz=[float(v) for v in C], error=S["err"] if S["err"] is not None else S.get("note"), pairs=S["pairs"], outlines=S["outlines"], traces=S["traces"]), open(OUT, "w"), indent=1)
    if S["faces"]:                                                        # the cells of each face, as UTM cell centres, for the wall build
        nc = z.shape[1]; json.dump({n: dict(source=f"outline drawn on photo {PID}", fields="x, y of 1 m lidar cells (UTM 11N, cell centres)",
                                            cells=[[float(X0 + c % nc + 0.5), float(Y0 - c // nc - 0.5)] for c in cells.tolist()]) for n, cells in S["faces"].items()}, open(OUT.replace(".json", "-faces.json"), "w"))

def state():
    rp = rproj([[q["X"], q["Y"], q["Z"]] for q in S["pairs"]]).tolist() if S["pairs"] else []
    return dict(outlines=S["outlines"], traces=S["traces"], fcol=FCOL, pairs=S["pairs"], rpix=rp, cam=S["cam"], err=S["err"], ver=S["ver"], photo=[PW, PH], rsize=[RW, RH], id=PID)

PAGE = r"""<!doctype html><meta charset=utf-8><title>Pick control points</title>
<style>
html,body{margin:0;height:100%;background:#1a1412;color:#f1e6d6;font:14px/1.4 system-ui,sans-serif}
#top{display:flex;gap:14px;align-items:center;padding:8px 12px;border-bottom:1px solid #3a302a;flex-wrap:wrap}
#top b{font-size:15px}button{background:#e8a35c;border:0;border-radius:6px;padding:6px 12px;font:inherit;font-weight:600;cursor:pointer;color:#1a1412}
button.q{background:#3a302a;color:#f1e6d6}#nav button{padding:4px 8px;margin-left:3px;font-weight:400}button:disabled{opacity:.4;cursor:default}
#main{display:flex;height:calc(100% - 46px)}.pane{flex:1;position:relative;min-width:0;border-right:1px solid #3a302a}
.pane canvas{position:absolute;inset:0;width:100%;height:100%;cursor:crosshair}.tag{position:absolute;left:8px;top:6px;background:#000a;padding:2px 8px;border-radius:4px;pointer-events:none}
#side{width:250px;overflow:auto;padding:10px;font-size:13px}#side table{border-collapse:collapse;width:100%}#side td{padding:3px 4px;border-bottom:1px solid #3a302a}
#msg{color:#f6c882;min-height:1.4em}.bad{color:#ff8a70}label{cursor:pointer}
</style>
<div id=top><b id=ttl></b><span id=msg></span><span style="flex:1"></span>
<label>Mode <select id=mode><option value=pairs>pick pairs<option value=outline>draw a face outline<option value=trace>trace a route line</select></label>
<span id=otools style="display:none"><input id=fname placeholder="name" size=22> <button class=q id=closeo>Close outline</button></span>
<label>Photo shows <select id=cmp><option value=photo>photo only<option value=blend>photo + lidar blended<option value=check>checkerboard of the two<option value=lidar>lidar only</select></label>
<label><input type=checkbox id=edges> lidar edges on photo</label>
<label><input type=checkbox id=plain checked> plain lidar (no aerial colour)</label>
<span id=nav title="Move the lidar camera by hand">Lidar camera:
<button class=q data-n='{"yaw":-1}'>◀</button><button class=q data-n='{"yaw":1}'>▶</button><button class=q data-n='{"pitch":1}'>▲</button><button class=q data-n='{"pitch":-1}'>▼</button>
<button class=q data-n='{"zoom":0.85}'>zoom in</button><button class=q data-n='{"zoom":1.18}'>zoom out</button>
<button class=q data-n='{"step":100}'>closer</button><button class=q data-n='{"step":-100}'>farther</button><button class=q data-n='{"orbit":-8}' title="Swing the camera round the wall to the left (clockwise seen from above)">⟲ round left</button><button class=q data-n='{"orbit":8}' title="Swing the camera round the wall to the right">round right ⟳</button></span>
<button class=q id=undo>Undo last</button><button id=solve disabled>Solve camera</button></div>
<div id=main><div class=pane><canvas id=cp></canvas><div class=tag>Photo</div></div>
<div class=pane><canvas id=cr></canvas><div class=tag>Lidar, from the current camera</div></div>
<div id=side><p>Click a feature on one side, then the same feature on the other. Scroll to zoom, drag to move.
Start with two or three sure ones and <b>Solve camera</b>: the lidar view tightens onto the photo and the next
ones get easier. Aim for ten, spread across the frame and at different depths.</p><div id=res></div><table id=list></table></div></div>
<script>
const $=id=>document.getElementById(id);let st=null,pend={},cur=[],imgP=new Image(),imgR=new Image(),imgE=new Image(),imgM=new Image();
const V={p:{c:$('cp'),s:1,x:0,y:0,img:imgP},r:{c:$('cr'),s:1,x:0,y:0,img:imgR}};
function fit(v){const c=v.c,w=c.clientWidth,h=c.clientHeight;if(!v.img.naturalWidth)return;v.s=Math.min(w/v.img.naturalWidth,h/v.img.naturalHeight);v.x=(w-v.img.naturalWidth*v.s)/2;v.y=(h-v.img.naturalHeight*v.s)/2}
function draw(){for(const k of['p','r']){const v=V[k],c=v.c,d=devicePixelRatio||1;c.width=c.clientWidth*d;c.height=c.clientHeight*d;const g=c.getContext('2d');g.scale(d,d);g.imageSmoothingEnabled=v.s<2;
  if(v.img.naturalWidth){g.drawImage(v.img,v.x,v.y,v.img.naturalWidth*v.s,v.img.naturalHeight*v.s);
    if(k=='p'&&imgM.naturalWidth&&$('cmp').value!='photo'){const m=$('cmp').value,W=imgP.naturalWidth,Hh=imgP.naturalHeight;g.save();
      if(m=='blend')g.globalAlpha=.5;
      if(m=='check'){const q=Hh/9;g.beginPath();for(let a=0;a*q<W;a++)for(let b=0;b*q<Hh;b++)if((a+b)%2)g.rect(v.x+a*q*v.s,v.y+b*q*v.s,q*v.s,q*v.s);g.clip()}
      g.drawImage(imgM,v.x,v.y,W*v.s,Hh*v.s);g.restore()}
    if(k=='p'&&$('edges').checked&&imgE.naturalWidth){g.globalAlpha=.85;g.drawImage(imgE,v.x,v.y,imgP.naturalWidth*v.s,imgP.naturalHeight*v.s);g.globalAlpha=1}}
  if(st&&k=='p'){const P=q=>[v.x+q[0]*v.s,v.y+q[1]*v.s];Object.entries(st.outlines).forEach(([nm,o],i)=>{const c=st.fcol[i%st.fcol.length],col=`rgb(${c})`;g.beginPath();o.px.forEach((q,j)=>{const[X,Y]=P(q);j?g.lineTo(X,Y):g.moveTo(X,Y)});g.closePath();g.fillStyle=`rgba(${c},.18)`;g.fill();g.lineWidth=2.5;g.strokeStyle=col;g.stroke();
      const[X,Y]=P(o.px[0]);g.font='bold 13px system-ui';g.lineWidth=3;g.strokeStyle='#000';g.strokeText(nm,X+6,Y-6);g.fillStyle=col;g.fillText(nm,X+6,Y-6)});
    Object.entries(st.traces).forEach(([nm,t])=>{if(nm.endsWith(' belays')){for(const q of t){const[X,Y]=P(q);g.lineWidth=2;g.strokeStyle='#ff0';g.beginPath();g.arc(X,Y,6,0,7);g.stroke()}return}g.beginPath();t.forEach((q,j)=>{const[X,Y]=P(q);j?g.lineTo(X,Y):g.moveTo(X,Y)});g.lineWidth=2.5;g.strokeStyle='#0ff';g.stroke();for(const q of t){const[X,Y]=P(q);g.fillStyle='#0ff';g.fillRect(X-2,Y-2,4,4)}
      const[X,Y]=P(t[0]);g.font='bold 13px system-ui';g.lineWidth=3;g.strokeStyle='#000';g.strokeText(nm,X+6,Y+14);g.fillStyle='#0ff';g.fillText(nm,X+6,Y+14)});
    if(cur.length){g.beginPath();cur.forEach((q,j)=>{const[X,Y]=P(q);j?g.lineTo(X,Y):g.moveTo(X,Y)});g.lineWidth=2.5;g.strokeStyle='#ff0';g.stroke();for(const q of cur){const[X,Y]=P(q);g.fillStyle='#ff0';g.fillRect(X-3,Y-3,6,6)}}}
  if(!st)continue;const pts=st.pairs.map((q,i)=>k=='p'?[q.px,q.py,i+1]:[st.rpix[i][0],st.rpix[i][1],i+1]);if(pend[k])pts.push([pend[k].x,pend[k].y,'?']);
  for(const[x,y,n]of pts){const X=v.x+x*v.s,Y=v.y+y*v.s;g.lineWidth=3;g.strokeStyle='#000';g.beginPath();g.arc(X,Y,7,0,7);g.stroke();g.lineWidth=1.5;g.strokeStyle=n=='?'?'#ff0':'#6f6';g.beginPath();g.arc(X,Y,7,0,7);g.moveTo(X-11,Y);g.lineTo(X+11,Y);g.moveTo(X,Y-11);g.lineTo(X,Y+11);g.stroke();
    g.font='bold 13px system-ui';g.lineWidth=3;g.strokeStyle='#000';g.strokeText(n,X+10,Y-9);g.fillStyle=n=='?'?'#ff0':'#6f6';g.fillText(n,X+10,Y-9)}}
  list()}
function list(){if(!st)return;$('solve').disabled=st.pairs.filter(q=>!q.hold).length<2;const e=st.err;
  $('res').innerHTML=e&&e.px.length==st.pairs.length&&e.rms_px!=null?`<p>Fit: <b>${e.rms_px.toFixed(1)} px</b>, about <b>${e.rms_m.toFixed(1)} m</b> on the rock (root mean square over the pairs used).${e.held?` Held out (${e.held}): <b>${e.held_px.toFixed(1)} px</b>, <b>${e.held_m.toFixed(1)} m</b>.`:''}${e.sky_px!=null?` Skyline: <b>${e.sky_px.toFixed(0)} px</b> mean over ${e.sky_cols} columns.`:''}</p>`:(st.pairs.length<6?`<p>${st.pairs.length} pair(s). Solve works from two: aim and zoom first, the position from four, everything from eight.</p>`:'<p>Pairs changed: solve again.</p>');
  $('list').innerHTML=Object.entries(st.traces).map(([nm,t])=>`<tr><td colspan=3 style="color:#0ff"><b>${nm}</b>: line, ${t.length} clicks</td><td><button class=q onclick="delt('${nm.replace(/'/g,'')}')">×</button></td></tr>`).join('')+Object.entries(st.outlines).map(([nm,o],i)=>`<tr><td colspan=3 style="color:rgb(${st.fcol[i%st.fcol.length]})"><b>${nm}</b><br>${o.cells||0} m² in plan, ${Math.round(o.zmin||0)}–${Math.round(o.zmax||0)} m, faces ${o.aspect==null?'?':Math.round(o.aspect)+'°'}, ${Math.round((o.steep||0)*100)}% steeper than 50°</td><td><button class=q onclick="delo('${nm.replace(/'/g,'')}')">×</button></td></tr>`).join('')+st.pairs.map((q,i)=>`<tr><td>${i+1}</td><td>${Math.round(q.Z)} m<br><label title="Leave this pair out of the solve: a check point"><input type=checkbox ${q.hold?'checked':''} onchange="hold(${i},this.checked)"> hold out</label></td><td class="${e&&e.px[i]>25?'bad':''}">${e&&e.px.length==st.pairs.length?e.px[i].toFixed(0)+' px / '+e.m[i].toFixed(1)+' m':''}</td><td><button class=q onclick="del(${i})">×</button></td></tr>`).join('')}
async function api(path,body){const r=await fetch(path,{method:body?'POST':'GET',body:body?JSON.stringify(body):undefined});return r.json()}
async function load(first){st=await api('/state');$('ttl').textContent=st.id;imgR.src='/render.jpg?plain='+($('plain').checked?1:0)+'&v='+st.ver;imgE.src='/edges.png?v='+st.ver;imgM.src='/match.jpg?v='+st.ver;if(first)imgP.src='/photo';draw()}
imgP.onload=()=>{fit(V.p);draw()};imgR.onload=()=>{if(!V.r.done){fit(V.r);V.r.done=1}draw()};imgE.onload=draw;imgM.onload=draw;$('cmp').onchange=draw;
async function delo(nm){$('msg').textContent='Redrawing…';await api('/outline',{name:nm,del:true});$('msg').textContent='';await load()}
async function del(i){st=await api('/pairs',{del:i});draw()}
$('mode').onchange=()=>{const m=$('mode').value;$('otools').style.display=m=='pairs'?'none':'';$('closeo').textContent=m=='trace'?'Save line':'Close outline';$('fname').placeholder=m=='trace'?'route name':'face name, e.g. East face';cur=[];draw()};
async function delt(nm){st=await api('/trace',{name:nm,del:true});draw()}
async function hold(i,v){st=await api('/pairs',{hold:[i,v]});draw()}
$('closeo').onclick=async()=>{const nm=$('fname').value.trim();
  if($('mode').value=='trace'){if(cur.length<2||!nm){$('msg').textContent='Click along the line on the photo from the bottom up, and give the route\'s name.';return}st=await api('/trace',{name:nm,pts:cur});cur=[];$('msg').textContent='Line saved.';draw();return}
  if(cur.length<3||!nm){$('msg').textContent='Click three or more points round the face on the photo, and give it a name.';return}$('msg').textContent='Finding the rock inside…';await api('/outline',{name:nm,pts:cur});cur=[];$('msg').textContent='';await load()};
$('undo').onclick=async()=>{if($('mode').value!='pairs'){cur.pop();draw();return}if(pend.p||pend.r){pend={};draw();return}if(st.pairs.length){st=await api('/pairs',{del:st.pairs.length-1});draw()}};
$('solve').onclick=async()=>{$('msg').textContent='Solving…';$('solve').disabled=true;const r=await api('/solve',{});$('msg').textContent=r.error||'Solved. Judge it with "Photo shows" (blend or checkerboard) and the lidar edges.';await load()};
for(const b of document.querySelectorAll('#nav button'))b.onclick=async()=>{const n=JSON.parse(b.dataset.n);if(n.yaw)n.yaw*=st.cam[5]/8;if(n.pitch)n.pitch*=st.cam[5]/8;$('msg').textContent='Redrawing…';await api('/nudge',n);$('msg').textContent='';await load()};
$('edges').onchange=draw;$('plain').onchange=()=>load();
async function click(k,x,y){if($('mode').value!='pairs'){if(k=='p'){cur.push([x,y]);draw()}return}
  if(k=='p'){if(x<0||y<0||x>st.photo[0]||y>st.photo[1])return;pend.p={x,y}}else{const w=await api('/pick',{x,y});if(!w.X){$('msg').textContent='That is sky or outside the terrain.';return}pend.r={x,y,...w}}
  if(pend.p&&pend.r){st=await api('/pairs',{add:{px:pend.p.x,py:pend.p.y,X:pend.r.X,Y:pend.r.Y,Z:pend.r.Z}});pend={};$('msg').textContent=''}draw()}
for(const k of['p','r']){const v=V[k],c=v.c;let dn=null,mv=false;
  c.addEventListener('wheel',e=>{e.preventDefault();const r=c.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top,f=Math.exp(-e.deltaY*0.0015);v.x=mx-(mx-v.x)*f;v.y=my-(my-v.y)*f;v.s*=f;draw()},{passive:false});
  c.addEventListener('mousedown',e=>{dn=[e.clientX,e.clientY,v.x,v.y];mv=false});
  addEventListener('mousemove',e=>{if(!dn)return;const dx=e.clientX-dn[0],dy=e.clientY-dn[1];if(Math.hypot(dx,dy)>4)mv=true;if(mv){v.x=dn[2]+dx;v.y=dn[3]+dy;draw()}});
  addEventListener('mouseup',e=>{if(!dn)return;const was=dn;dn=null;if(mv)return;const r=c.getBoundingClientRect();click(k,(e.clientX-r.left-v.x)/v.s,(e.clientY-r.top-v.y)/v.s)})}
addEventListener('resize',()=>{fit(V.p);fit(V.r);draw()});load(true);
</script>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, body, ctype="application/json"):
        if not isinstance(body, bytes): body = json.dumps(body).encode()
        self.send_response(200); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(body))); self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        path = self.path.split("?")[0]
        with LOCK:
            if path == "/": self.send(PAGE.encode(), "text/html; charset=utf-8")
            elif path == "/photo": self.send(open(PHOTO, "rb").read(), "image/jpeg")
            elif path == "/render.jpg": self.send(S["plain"] if "plain=1" in self.path else S["drape"], "image/jpeg")
            elif path == "/match.jpg": self.send(S["match"], "image/jpeg")
            elif path == "/edges.png": self.send(S["edges"], "image/png")
            elif path == "/state": self.send(state())
            else: self.send_response(404); self.end_headers()
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        with LOCK:
            if self.path == "/pick":
                x, y = int(body["x"]), int(body["y"]); out = {}
                if 0 <= x < RW and 0 <= y < RH and np.isfinite(S["hit"][y, x, 0]):
                    X, Y = float(S["hit"][y, x, 0]), float(S["hit"][y, x, 1]); out = dict(X=X, Y=Y, Z=float(S["hit"][y, x, 2]))   # the point on the rock itself: on a steep face the grid cell's height is metres off
                self.send(out)
            elif self.path == "/pairs":
                if "add" in body: S["pairs"].append({k: float(body["add"][k]) for k in ("px", "py", "X", "Y", "Z")})
                if "del" in body and 0 <= body["del"] < len(S["pairs"]): S["pairs"].pop(body["del"])
                if "hold" in body and 0 <= body["hold"][0] < len(S["pairs"]): S["pairs"][body["hold"][0]]["hold"] = bool(body["hold"][1])
                S["err"] = None; save(); self.send(state())
            elif self.path == "/nudge":                                    # move the lidar camera by hand: a rough first guess is easier to fix by eye
                c = S["cam"]; a = np.radians(c[2]); step = float(body.get("step", 0)) ; side = float(body.get("side", 0))
                c[0] += np.sin(a) * step + np.cos(a) * side; c[1] += np.cos(a) * step - np.sin(a) * side
                c[2] = (c[2] + float(body.get("yaw", 0))) % 360; c[3] = float(np.clip(c[3] + float(body.get("pitch", 0)), -30, 89)); c[5] = float(np.clip(c[5] * float(body.get("zoom", 1)), 4, 110))
                if body.get("orbit"):                                      # swing the camera round the wall, keeping it in view
                    piv = np.mean([[q["X"], q["Y"]] for q in S["pairs"]], 0) if S["pairs"] else np.array([c[0] + np.sin(a) * 1000, c[1] + np.cos(a) * 1000])
                    o = np.radians(float(body["orbit"])); dx, dy = c[0] - piv[0], c[1] - piv[1]
                    nx, ny = piv[0] + dx * np.cos(o) + dy * np.sin(o), piv[1] - dx * np.sin(o) + dy * np.cos(o)
                    if X0 + 30 < nx < X0 + z.shape[1] - 30 and Y0 - z.shape[0] + 30 < ny < Y0 - 30: c[0], c[1] = float(nx), float(ny); c[2] = (c[2] + float(body["orbit"])) % 360
                S["err"] = None; redraw(); save(); self.send(dict(ok=True))
            elif self.path == "/outline":                                  # a face outline drawn on the photo (photo pixels), or its removal
                nm = str(body.get("name", "")).strip()
                if body.get("del"): S["outlines"].pop(nm, None)
                elif nm and len(body.get("pts", [])) >= 3: S["outlines"][nm] = dict(px=[[float(x), float(y)] for x, y in body["pts"]])
                redraw(); save(); self.send(state())
            elif self.path == "/trace":                                    # a route line clicked on the photo (photo pixels, bottom first), or its removal
                nm = str(body.get("name", "")).strip()
                if body.get("del"): S["traces"].pop(nm, None)
                elif nm and len(body.get("pts", [])) >= 2: S["traces"][nm] = [[round(float(x), 1), round(float(y), 1)] for x, y in body["pts"]]
                save(); self.send(state())
            elif self.path == "/solve":
                if sum(not q.get("hold") for q in S["pairs"]) < 2: self.send(dict(error="Two pairs at least."))
                else: solve(); self.send(dict(ok=True))
            else: self.send_response(404); self.end_headers()

if __name__ == "__main__":
    if "--colour" in args: PAGE = PAGE.replace("id=plain checked", "id=plain")      # start with the aerial colour on: easier on a wall seen from across a valley
    cam = None
    if "--cam" in args: v = [float(t) for t in args[args.index("--cam") + 1].split(",")]; cam = v[:6] + (v[6:8] if len(v) >= 8 else [0.0, 0.0]) + ([v[8]] if len(v) > 8 else [1.6])
    if os.path.exists(OUT):
        d = json.load(open(OUT)); S["outlines"] = d.get("outlines", {}); S["traces"] = d.get("traces", {}); S["pairs"] = d.get("pairs", []); S["err"] = d.get("error") if isinstance(d.get("error"), dict) else None; S["note"] = d.get("error") if isinstance(d.get("error"), str) else None; cam = d.get("p") or cam                                          # a saved solve wins over the first guess
    if cam is None: sys.exit("no camera guess: pass --cam x,y,yaw,pitch,roll,vfov[,cx,cy[,height]]")
    S["cam"] = cam; redraw(); save()
    print(f"picking page for {PID}: http://localhost:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
