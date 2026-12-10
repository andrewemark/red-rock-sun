"""relief.py <photo> <id> <out.jpg> cam [crop] : gully bottoms (blue: rock further than its surroundings along the row) and rib crests
(yellow: nearer) of the lidar seen from the camera, over the photo; and the depth relief beside it."""
import sys, numpy as np
a = sys.argv[1:]; out = a[2]; cam = [float(v) for v in a[3].split(",")]; crop = [int(v) for v in a[4].split(",")] if len(a) > 4 else None
sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image
from scipy import ndimage
p = cam + [0, 0, 1.6][len(cam) - 6:] if len(cam) < 9 else cam
C, f, rt, up, fl = K.basis(p); W, H = K.PW, K.PH
h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, W, H); t = h[..., 3].astype(float); ok = np.isfinite(t)
tf = np.where(ok, t, np.nan); fill = np.where(ok, t, np.nanmedian(tf)); sm = ndimage.uniform_filter1d(fill, 81, axis=1); res = np.where(ok, fill - sm, 0); res = ndimage.gaussian_filter(res, 2)
mx = (res == ndimage.maximum_filter1d(res, 25, axis=1)) & (res > 1.5) & ok; mn = (res == ndimage.minimum_filter1d(res, 25, axis=1)) & (res < -1.5) & ok
im = np.asarray(K.IM).copy(); im[ndimage.binary_dilation(mx)] = (40, 120, 255); im[ndimage.binary_dilation(mn)] = (255, 240, 0)
rel = np.clip(128 - res * 12, 0, 255).astype(np.uint8); rel = np.stack([rel] * 3, -1); rel[~ok] = (70, 100, 170)
o = np.concatenate([np.asarray(K.IM), im, rel], 1); o = Image.fromarray(o)
if crop: w = W; o2 = Image.new("RGB", ((crop[2] - crop[0]) * 3, crop[3] - crop[1])); [o2.paste(o.crop((k * w + crop[0], crop[1], k * w + crop[2], crop[3])), (k * (crop[2] - crop[0]), 0)) for k in range(3)]; o = o2
o.save(out, quality=90)
