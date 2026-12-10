"""proof.py <photo> <id> <out.jpg> : photo | photo with the lidar's skyline, wall foot and gully bottoms from the saved camera | the lidar from that camera"""
import sys, io, json, numpy as np
a = sys.argv[1:]; sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image, ImageDraw
from scipy import ndimage
p = json.load(open(K.OUT))["p"]; C, f, rt, up, fl = K.basis(p); W, H = K.PW, K.PH
h = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl, p[6], p[7], K.ASP, W, H); t = h[..., 3].astype(float); ok = np.isfinite(t)
fill = np.where(ok, t, 6000.0); im = np.asarray(K.IM).copy()
sky = ok & ~np.roll(ok, 1, axis=0); sky[0] = False; sky |= ok & (~np.roll(ok, 1, axis=1) | ~np.roll(ok, -1, axis=1))          # lidar's edge against the sky
inner = np.where(ok, fill, np.nanmedian(fill[ok])); res = ndimage.gaussian_filter(np.where(ok, inner - ndimage.uniform_filter1d(inner, 81, axis=1), 0), 2)
gul = (res == ndimage.maximum_filter1d(res, 25, axis=1)) & (res > 1.5) & ok & (t > 150)
im[ndimage.binary_dilation(gul, iterations=1)] = (60, 140, 255); im[ndimage.binary_dilation(sky, iterations=2)] = (0, 255, 255)
rr = np.clip((K.Y0 - np.where(ok, h[..., 1], K.Y0 - 5)).astype(int), 0, K.z.shape[0] - 1); cc = np.clip((np.where(ok, h[..., 0], K.X0 + 5) - K.X0).astype(int), 0, K.z.shape[1] - 1)
L = rt * -0.55 + up * 0.45 - f * 0.7; L /= np.linalg.norm(L); sh = 0.25 + 0.75 * np.clip(K.B.nrm[rr, cc] @ L, 0, 1); lid = np.zeros((H, W, 3), np.uint8); lid[...] = (70, 100, 170); lid[ok] = (sh[ok] * 255)[:, None] * np.array([1.0, 0.95, 0.86])
T = json.load(open(K.OUT))["traces"]; o = Image.fromarray(np.concatenate([np.asarray(K.IM), im, lid], 1)); d = ImageDraw.Draw(o)
d.line([(x + 2 * W, y) for x, y in T["Birdland"]], fill=(230, 40, 40), width=4)
for x, y in T["Birdland belays"]: d.ellipse([x + 2 * W - 6, y - 6, x + 2 * W + 6, y + 6], outline=(255, 255, 0), width=3)
o.crop((0, 60, 3 * W, 1160)).save(a[2], quality=90)
