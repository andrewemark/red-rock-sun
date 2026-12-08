"""Perspective render of the lidar terrain from a camera in front of a wall, to compare with photos.
Run from the repo root:
  python tools/route_match/persp.py <wall_id> <out.png> <dist_m> <cam_h_above_ground> <look_up_m> <vfov_deg> [u_offset_m] [tick_step_m]
The camera stands dist_m out from the anchor along the wall's facing direction (plus u_offset_m along the wall),
cam_h_above_ground above the ground there, looking at the wall base + look_up_m. Wall cells are tinted blue;
yellow ticks mark u (metres along the wall, + to the right as you face it) every 25 m. Also writes <out>_hit.npy."""
import sys, numpy as np
sys.path.insert(0, "pipeline"); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import build_walls as B
from numba import njit, prange
from PIL import Image, ImageDraw, ImageFont
FNT = ImageFont.load_default(size=18)
wid, out = args[0], args[1]; D, CH, LU, FOV = map(float, args[2:6]); UO = float(args[6]) if len(args) > 6 else 0.0
w = {**B.DEF, **next(x for x in B.CFG["walls"] if x["id"] == wid)}
s = B.select(w); asp = np.radians(s["asp0"]); nh = np.array([np.sin(asp), np.cos(asp)]); right = np.array([-nh[1], nh[0]])
ax, ay, base = s["ax"], s["ay"], s["base"]
tx, ty = ax + right[0] * UO, ay + right[1] * UO
C = np.array([tx + nh[0] * D, ty + nh[1] * D, 0.0]); C[2] = B.z[int(B.ly0 - C[1]), int(C[0] - B.lx0)] + CH
T = np.array([tx, ty, base + LU]); f = T - C; f /= np.linalg.norm(f)
r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); up = np.cross(r, f)
Wpx, Hpx = 640, 960; fl = (Hpx / 2) / np.tan(np.radians(FOV / 2))
sel = np.zeros(B.z.shape, np.uint8); sel[s["rr"][s["mask"]], s["cc"][s["mask"]]] = 1

@njit(parallel=True)
def render(z, nrm, sel, x0, y0, C, f, r, up, fl, Wpx, Hpx, L):
    img = np.zeros((Hpx, Wpx, 3)); hit = np.full((Hpx, Wpx, 2), -1.0)
    for j in prange(Hpx):
        for i in range(Wpx):
            d = f * fl + r * (i - Wpx / 2) - up * (j - Hpx / 2); d /= np.sqrt((d ** 2).sum())
            t = 5.0; done = False
            while t < 3000 and not done:
                x = C[0] + d[0] * t; y = C[1] + d[1] * t; zz = C[2] + d[2] * t
                cc = int(x - x0); rr = int(y0 - y)
                if rr < 1 or cc < 1 or rr >= z.shape[0] - 1 or cc >= z.shape[1] - 1: break
                if z[rr, cc] >= zz:
                    n = nrm[rr, cc]; sh = max(0.0, n[0] * L[0] + n[1] * L[1] + n[2] * L[2]) * 0.8 + 0.2
                    fog = min(1.0, t / 2500.0)
                    if sel[rr, cc]: c0, c1, c2 = 0.62 * sh, 0.70 * sh, 0.95 * sh
                    else: c0, c1, c2 = 0.93 * sh, 0.78 * sh, 0.64 * sh
                    img[j, i, 0] = c0 * (1 - fog) + 0.75 * fog; img[j, i, 1] = c1 * (1 - fog) + 0.8 * fog; img[j, i, 2] = c2 * (1 - fog) + 0.9 * fog
                    hit[j, i, 0] = x; hit[j, i, 1] = y; done = True
                t += 0.5 if t < 600 else 2.0
            if not done: img[j, i, 0] = 0.35; img[j, i, 1] = 0.55; img[j, i, 2] = 0.9
    return img, hit

L = np.array([0.6 * nh[0] - 0.4 * right[0], 0.6 * nh[1] - 0.4 * right[1], 0.7]); L /= np.linalg.norm(L)
img, hit = render(B.z, B.nrm, sel, B.lx0, B.ly0, C, f, r, up, fl, Wpx, Hpx, L)
im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
# u ticks: project points along the wall base line (u, at anchor depth, elevation from DEM)
def proj(P):
    v = P - C; zc = v @ f
    return (Wpx / 2 + fl * (v @ r) / zc, Hpx / 2 - fl * (v @ up) / zc)
for u in range(-200, 201, 25 if len(args) < 8 else int(args[7])):
    X = ax + right[0] * u; Y = ay + right[1] * u; Z = B.z[int(B.ly0 - Y), int(X - B.lx0)]
    px, py = proj(np.array([X, Y, Z]))
    d.line([(px, py), (px, py + 14)], fill=(255, 255, 0), width=3); d.text((px - 14, py + 16), f"{u:+d}", fill=(255, 255, 0), font=FNT, stroke_width=2, stroke_fill=(0, 0, 0))
im.save(out); np.save(out.replace(".png", "_hit.npy"), hit.astype(np.float32))
print("camera", C.round(1), "aspect", round(s["asp0"]), "saved", out)
