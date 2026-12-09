"""A closer photo taken from the same standpoint as a registered one (a telephoto of part of the wall): find it inside the
registered photo and derive its camera. Run from the repo root:
  python tools/route_match/photo2photo.py <registered photo> <its id> <closer photo> <out.json> [scale lo,hi]
The closer photo is shrunk by each scale in turn and looked for in the registered photo; then patches of it are matched
one by one and its aim, tilt, roll and zoom are solved from them with the position held at the registered camera's.
Writes the camera `p` and how well the patches agree (pixels of the registered photo). Put `p` in pipeline/photos/<id>.json
of the closer photo with its traces, then cast.py as usual. Its error is the registered photo's plus the patch error."""
import sys, io, json, numpy as np
A_, pid, B_, out = sys.argv[1:5]; lo, hi = [float(t) for t in sys.argv[5].split(",")] if len(sys.argv) > 5 else (0.25, 0.6)
sys.argv = ["pick.py", A_, pid, "8099", "--no-skyline"]; sys.path.insert(0, "tools/route_match")
import pick as K
from scipy import ndimage, signal, optimize
from PIL import Image
d = json.load(open(K.OUT)); p3 = np.array(d["p"], float); IA = K.IM; IB = Image.open(B_).convert("RGB"); WA, HA = IA.size; WB, HB = IB.size
ga = ndimage.gaussian_filter(np.asarray(IA.convert("L"), float), 1.0)
def ncc(win, t):
    t0 = t - t.mean(); n = t.size; one = np.ones_like(t); num = signal.correlate(win, t0, mode="valid", method="fft")
    ws = signal.correlate(win, one, mode="valid", method="fft"); ws2 = signal.correlate(win ** 2, one, mode="valid", method="fft")
    return num / (np.sqrt(np.maximum(ws2 - ws ** 2 / n, 1e-6)) * np.sqrt((t0 ** 2).sum()) + 1e-9)
best = (-1,)
for s in np.arange(lo, hi + 1e-9, 0.01):
    t = ndimage.gaussian_filter(np.asarray(IB.convert("L").resize((int(WB * s), int(HB * s)), Image.LANCZOS), float), 1.0)
    if t.shape[0] >= HA or t.shape[1] >= WA: continue
    c = ncc(ga, t); j, i = np.unravel_index(c.argmax(), c.shape)
    if c[j, i] > best[0]: best = (c[j, i], s, i, j)
sc, s, i0, j0 = best; print("coarse: closer photo is %.2f x smaller, its corner at (%d, %d) in the registered photo, ncc %.3f" % (s, i0, j0, sc), flush=True)
def basis(p): C, f, rt, up, fl = K.basis(p); return f, rt, up, fl
def dirs(p, px, py, W, H):
    f, rt, up, fl = basis(p); dd = f[None] * fl + rt[None] * ((px + .5) / H - .5 * W / H - p[6])[:, None] + up[None] * (.5 + p[7] - (py + .5) / H)[:, None]; return dd / np.linalg.norm(dd, axis=1)[:, None]
def proj(p, dd, W, H):
    f, rt, up, fl = basis(p); z = dd @ f; return (fl * (dd @ rt) / z + p[6] + .5 * W / H) * H - .5, (.5 + p[7] - fl * (dd @ up) / z) * H - .5
cx, cy = i0 + s * WB / 2, j0 + s * HB / 2; dc = dirs(p3, np.array([cx]), np.array([cy]), WA, HA)[0]
yaw = np.degrees(np.arctan2(dc[0], dc[1])) % 360; pit = np.degrees(np.arcsin(dc[2])); f3 = HA / (2 * np.tan(np.radians(p3[5] / 2))); th = np.arccos(dc @ basis(p3)[0])
fov = 2 * np.degrees(np.arctan(s * HB / 2 * np.cos(th) ** 2 / f3)); p4 = p3.copy(); p4[2], p4[3], p4[5] = yaw, pit, fov; p4[6] = p4[7] = 0
print("first camera: yaw %.2f pitch %.2f roll %.2f fov %.2f" % (p4[2], p4[3], p4[4], p4[5]), flush=True)
gb = np.asarray(IB.convert("L"), float); T = 110; M = []
for it in range(3):
    M = []; sl = None
    for v in range(T + 10, HB - T - 10, 150):
        for u in range(T + 10, WB - T - 10, 150):
            x, y = proj(p3, dirs(p4, np.array([u - T, u + T, u]), np.array([v, v, v]), WB, HB), WA, HA); sl = (x[1] - x[0]) / (2 * T); x, y = x[2], y[2]
            t = np.asarray(Image.fromarray(gb[v - T:v + T, u - T:u + T].astype(np.uint8)).resize((int(2 * T * sl),) * 2, Image.LANCZOS), float); h = t.shape[0] // 2; R = 14 if it else 30
            x0, y0 = int(round(x)) - h - R, int(round(y)) - h - R
            if x0 < 0 or y0 < 0 or x0 + 2 * (h + R) >= WA or y0 + 2 * (h + R) >= HA or t.std() < 6: continue
            c = ncc(ga[y0:y0 + t.shape[0] + 2 * R, x0:x0 + t.shape[1] + 2 * R], ndimage.gaussian_filter(t, 0.8)); j, i = np.unravel_index(c.argmax(), c.shape)
            if c[j, i] > 0.6 and 0 < i < 2 * R and 0 < j < 2 * R: M.append((u, v, x0 + i + t.shape[1] / 2 - .5, y0 + j + t.shape[0] / 2 - .5, c[j, i]))
    M = np.array(M)
    def res(q): p = p4.copy(); p[2:6] = q; x, y = proj(p3, dirs(p, M[:, 0], M[:, 1], WB, HB), WA, HA); return np.r_[x - M[:, 2], y - M[:, 3]]
    r = optimize.least_squares(res, p4[2:6], loss="soft_l1", f_scale=2.0); p4[2:6] = r.x; e = np.hypot(*res(r.x).reshape(2, -1))
    print("round %d: %d patches matched, median %.1f px, 90%% within %.1f px (in the registered photo's pixels); yaw %.3f pitch %.3f roll %.2f fov %.3f" % (it, len(M), np.median(e), np.percentile(e, 90), *p4[2:6]), flush=True)
json.dump(dict(p=[float(x) for x in p4], matches=len(M), median_px=float(np.median(e)), p90_px=float(np.percentile(e, 90)), registered=pid), open(out, "w"))
