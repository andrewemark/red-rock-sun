"""Is a fitted camera right in one part of the frame? Slide the lidar's occluding edges over the photo's edges inside a
box and print the shift (photo pixels) that fits best, with its score beside the score of no shift. Run from the repo root:
  python tools/route_match/localshift.py <photo> <id> <x0,y0,x1,y1> [<x0,y0,x1,y1> ...] [--terrain pine-creek] [--jump 8] [--out picture.jpg]
A camera fitted to the skyline can be right at the top of a wall and off at its foot (Mt. Wilson, photo 015). A best shift
of a few pixels with a clearly lower score than its neighbours says the camera holds there; a best shift of tens of pixels,
or a flat score, says that part of the frame is not held and lines cast there should not be trusted.
--jump: metres of distance jump that count as an edge (also at least 1.5 % of the distance)."""
import sys, json, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid = a[0], a[1]; boxes = [[int(v) for v in t.split(",")] for t in a[2:] if t.count(",") == 3]; JUMP = float(opt("--jump", 8))
sys.argv = ["pick", photo, pid, "--no-skyline"] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image
from scipy import ndimage
p = np.array(json.load(open(K.OUT))["p"], float); W, H = K.PW, K.PH
A = np.asarray(Image.open(photo).convert("RGB")).astype(np.float32); g, b = A[..., 1], A[..., 2]; mx = A.max(2); mn = A.min(2)
drawn = ((mx - mn > 150) & ((g > 180) | (b > 170) | ((A[..., 0] > 2.2 * g) & (A[..., 0] > 2.2 * b) & (g < 60)))) | (mn > 235) | (mx < 25); drawn = ndimage.binary_dilation(ndimage.binary_opening(drawn, iterations=1), iterations=10)
G = ndimage.gaussian_gradient_magnitude(A.mean(2), 2.0); G[drawn] = 0; E = G > np.percentile(G[~drawn], 90)
D = np.minimum(ndimage.distance_transform_edt(~E), 25.0).astype(np.float32); D[drawn] = np.nan
C, f, rt, up, fl = K.basis(p); h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, W, H); t = np.where(np.isfinite(h[..., 3]), h[..., 3], 9e4)
ed = np.zeros((H, W), bool); thr = lambda n: np.maximum(JUMP, 0.015 * n)
ed[:, 1:] |= np.abs(np.diff(t, axis=1)) > thr(np.minimum(t[:, 1:], t[:, :-1])); ed[1:, :] |= np.abs(np.diff(t, axis=0)) > thr(np.minimum(t[1:, :], t[:-1, :])); ed &= ~ndimage.binary_dilation(t > 8e4, iterations=3)
for x0, y0, x1, y1 in boxes:
    ys, xs = np.nonzero(ed[y0:y1, x0:x1]); ys += y0; xs += x0; res = []
    if len(xs) < 100: print(f'box {x0},{y0},{x1},{y1}: only {len(xs)} edge pixels'); continue
    for dx in range(-100, 101, 4):
        for dy in range(-100, 101, 4):
            x, y = xs + dx, ys + dy; ok = (x > 0) & (y > 0) & (x < W) & (y < H); d = D[y[ok], x[ok]]; d = d[np.isfinite(d)]
            if len(d) > 0.5 * len(xs): res.append((float(d.mean()), dx, dy))
    res.sort(); z0 = ([r[0] for r in res if r[1] == 0 and r[2] == 0] + [float('nan')])[0]; allm = np.array([r[0] for r in res])
    print(f"box {x0},{y0},{x1},{y1}: {len(xs)} edge pixels; no shift {z0:.2f} px; best {res[0][0]:.2f} at dx {res[0][1]}, dy {res[0][2]}; next best five {[(round(r[0], 2), r[1], r[2]) for r in res[1:6]]}; median over all shifts {np.median(allm):.2f}")
if opt("--out"):                                                          # the photo with the lidar's edges (cyan) for looking
    im = np.asarray(Image.open(photo).convert("RGB")).copy(); im[ndimage.binary_dilation(ed)] = (0, 255, 255); Image.fromarray(im).save(opt("--out"), quality=90)
