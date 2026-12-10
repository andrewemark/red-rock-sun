"""gully.py <photo> <id> cam out.npz check.jpg : the two gullies beside the buttress as 3D lines (lidar, from this camera) and as dark valleys in the photo"""
import sys, numpy as np
a = sys.argv[1:]; cam = [float(v) for v in a[2].split(",")]
sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image, ImageDraw
from scipy import ndimage
p = cam + [0, 0, 1.6]; C, f, rt, up, fl = K.basis(p); W, H = K.PW, K.PH
h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, 0.0, 0.0, K.ASP, W, H); t = h[..., 3].astype(float); ok = np.isfinite(t)
fill = np.where(ok, t, np.nanmedian(t[ok])); res = ndimage.gaussian_filter(np.where(ok, fill - ndimage.uniform_filter1d(fill, 81, axis=1), 0), 2)
gray = ndimage.gaussian_filter(np.asarray(K.IM).astype(float).mean(2), (6, 2.5))
# seeds: (name, y0, y1, x at y0, x at y1) read off the overlay; the lidar line is the depth maximum within 22 px of the seed line
seeds = [("left chimney", 250, 760, 290, 288), ("right corner", 260, 910, 650, 780)]
out = {}; im = K.IM.copy(); dr = ImageDraw.Draw(im)
for name, y0, y1, xa, xb in seeds:
    L3 = []; PH = []
    for y in range(y0, y1, 8):
        xs = xa + (xb - xa) * (y - y0) / (y1 - y0); lo, hi = int(xs - 22), int(xs + 23)
        r = res[y, lo:hi]; k = int(r.argmax())
        if r[k] < 1.0 or not ok[y, lo + k]: continue
        xl = lo + k; g = gray[y, xl - 18:xl + 19]; xp = xl - 18 + int(g.argmin())
        contrast = g.mean() - g.min()
        L3.append(h[y, xl, :3]); PH.append((xp, y, contrast)); dr.point((xl, y), fill=(40, 120, 255)); dr.ellipse([xl - 2, y - 2, xl + 2, y + 2], outline=(40, 120, 255)); dr.ellipse([xp - 2, y - 2, xp + 2, y + 2], outline=(255, 255, 0))
    L3 = np.array(L3); PH = np.array(PH); d = PH[:, 0] - K.project(p, L3)[0][:, 0]
    print(f"{name}: {len(L3)} rows; photo valley minus lidar gully: median {np.median(d):+.1f} px, quartiles {np.percentile(d, 25):+.1f} {np.percentile(d, 75):+.1f}; by thirds {[round(float(np.median(q)), 1) for q in np.array_split(d, 3)]}; dist {np.median(np.linalg.norm(L3 - C, axis=1)):.0f} m")
    out[name + " 3d"] = L3; out[name + " px"] = PH
np.savez(a[3], **out); im.crop((150, 150, 800, 1100)).resize((1300, 1900)).save(a[4], quality=90)
