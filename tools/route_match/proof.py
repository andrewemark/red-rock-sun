"""The proof pictures for the owner's check: a registered photo, the lidar laid over it, and the route lines as they were
cast, drawn back on both. Made for every wall done the detailed way, as part of staging the check (owner, 2026-12-10:
"i really need more proof with lidar/photo overlay or lines co drawn ... to feel confident"). Run from the repo root:
  python tools/route_match/proof.py <photo> <id> <out prefix> [--terrain pine-creek] [--lines <other id> ...] [--pad 120]
Reads the camera from pipeline/photos/<id>.json and the lines from pipeline/photos/<id>-lines.json. Writes
  <out>-whole.jpg  three panels of the whole frame, and
  <out>-route.jpg  the same three at the photo's own pixels, cut to the routes plus --pad pixels:
  1. the photo as it is (with its author's drawn lines);
  2. the photo with the lidar from the fitted camera on it: skyline magenta, occluding rock edges cyan, and each cast line
     drawn back from the world in yellow (orange where it was carried below what the photo shows, cast.py --foot-down);
  3. the lidar alone from that camera, shaded, with the same lines.
What to look for: in 2 the cyan and magenta sit on the photo's rims and skyline right beside the route, and the yellow
line lies on the author's line (it must: it is that line cast and drawn back; a gap means rays slipped). In 3 the line
runs up the same rock features as in 1.
--lines <other id>: also draw another registered photo's cast lines (green), to compare two photos of one route: where
the two differ on the same rock, the drawings differ, not the cameras. Not for the owner's proof: there, draw only the
lines that are on the page (a second line read as a second route, Mt. Wilson 2026-12-10); show a comparison separately.
The pictures show the photo, so they go to data/quick/ (not in git) and into the conversation, never under docs/."""
import sys, json, numpy as np
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
photo, pid, out = a[0], a[1], a[2]; PAD = int(opt("--pad", 120)); others = [a[i + 1] for i, t in enumerate(a) if t == "--lines"]
sys.argv = ["pick", photo, pid, "--no-skyline"] + (["--terrain", opt("--terrain")] if "--terrain" in a else []); sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image, ImageDraw
from scipy import ndimage
p = np.array(json.load(open(K.OUT))["p"], float); W, H = K.PW, K.PH
def lines_of(i):
    d = json.load(open(f"pipeline/photos/{i}-lines.json")); return {n: (np.array(L, float), d.get("hidden_foot_m", {}).get(n, 0.0)) for n, L in d["lines"].items()}
mine = lines_of(pid); theirs = {o: lines_of(o) for o in others}
def panels(x0, y0, x1, y1, scale):
    """The three panels for the photo's box x0..x1, y0..y1, drawn at `scale` times the photo's pixels."""
    w, h = int((x1 - x0) * scale), int((y1 - y0) * scale); C, f, rt, up, fl = K.basis(p)
    k = (y1 - y0) / H; cx = (0.5 * K.ASP + p[6] - x0 / H) / k - 0.5 * w / h; cy = (0.5 + p[7] - y0 / H) / k - 0.5      # the box as its own frame: same rays as the photo's pixels
    hit = K.render(K.z, K.X0, K.Y0, C, f, rt, up, fl / k, cx, cy, w / h, w, h); ok = np.isfinite(hit[..., 0]); t = np.where(ok, hit[..., 3], 9e4)
    ed = np.zeros((h, w), bool); ed[:, 1:] |= np.abs(np.diff(t, axis=1)) > np.maximum(15, 0.03 * np.minimum(t[:, 1:], t[:, :-1])); ed[1:, :] |= np.abs(np.diff(t, axis=0)) > np.maximum(15, 0.03 * np.minimum(t[1:, :], t[:-1, :]))
    sky = ~ok; skl = ndimage.binary_dilation(sky, iterations=2) & ~sky; ed &= ~ndimage.binary_dilation(sky, iterations=3)
    rr = np.clip((K.Y0 - np.where(ok, hit[..., 1], K.Y0 - 5)).astype(int), 0, K.z.shape[0] - 1); cc = np.clip((np.where(ok, hit[..., 0], K.X0 + 5) - K.X0).astype(int), 0, K.z.shape[1] - 1); n = K.B.nrm[rr, cc]
    far = ok & ((hit[..., 0] < K.X0 + 1) | (hit[..., 0] > K.X0 + K.z.shape[1] - 1) | (hit[..., 1] > K.Y0 - 1) | (hit[..., 1] < K.Y0 - K.z.shape[0] + 1))
    if far.any(): n[far] = K.FNRM[np.clip(((K.FY0 - hit[..., 1][far]) / K.FRES).astype(int), 0, K.ZF.shape[0] - 1), np.clip(((hit[..., 0][far] - K.FX0) / K.FRES).astype(int), 0, K.ZF.shape[1] - 1)]
    L = rt * -0.55 + up * 0.45 - f * 0.7; L /= np.linalg.norm(L); sh = 0.25 + 0.75 * np.clip(n @ L, 0, 1)
    lid = np.zeros((h, w, 3), np.float32); lid[...] = (70, 100, 170); lid[ok] = (sh[ok] * 255)[:, None] * np.array([1.0, 0.95, 0.86])
    ph = K.IM.crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS); over = np.asarray(ph).copy(); over[ndimage.binary_dilation(ed)] = (0, 255, 255); over[skl] = (255, 0, 255)
    A, B_, C_ = ph.copy(), Image.fromarray(over), Image.fromarray(np.clip(lid, 0, 255).astype(np.uint8))
    def draw(im, Ls, col, lw):
        d = ImageDraw.Draw(im)
        for nm, (P3, hid) in Ls.items():
            uv, zc = K.project(p, P3); xy = [((u - x0) * scale, (v - y0) * scale) for u, v in uv]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P3, axis=0), axis=1))]; k = int(np.searchsorted(s, hid))
            if k > 0: d.line(xy[:k + 1], fill=(255, 140, 0), width=lw)
            d.line(xy[k:], fill=col, width=lw); r = lw + 2; d.ellipse([xy[-1][0] - r, xy[-1][1] - r, xy[-1][0] + r, xy[-1][1] + r], outline=col, width=2); d.ellipse([xy[0][0] - r, xy[0][1] - r, xy[0][0] + r, xy[0][1] + r], outline=col, width=2)
    lw = max(2, int(round(2 * scale * H / 1500)))
    for im in (B_, C_):
        for o, Ls in theirs.items(): draw(im, Ls, (60, 255, 60), lw)
        draw(im, mine, (255, 240, 0), lw)
    gap = 12; sheet = Image.new("RGB", (3 * w + 2 * gap, h + 46), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for i, (im, cap) in enumerate([(A, "1  the photo"), (B_, "2  lidar on the photo: skyline magenta, rock edges cyan, cast line yellow" + (", hidden foot orange" if any(v[1] for v in mine.values()) else "") + (", other photo's line green" if theirs else "")), (C_, "3  lidar alone from the fitted camera, same line")]):
        sheet.paste(im, (i * (w + gap), 46)); d.text((i * (w + gap) + 6, 14), cap[:int(w / 7.2)], fill=(235, 235, 235))
    return sheet
panels(0, 0, W, H, min(1.0, 1300 / H)).save(out + "-whole.jpg", quality=88)
uv = np.vstack([K.project(p, v[0])[0] for v in list(mine.values()) + [v for Ls in theirs.values() for v in Ls.values()]])
x0, y0 = np.maximum(uv.min(0) - PAD, 0).astype(int); x1, y1 = np.minimum(uv.max(0) + PAD, [W, H]).astype(int)
if x1 - x0 < (y1 - y0) * 0.45: m = int(((y1 - y0) * 0.45 - (x1 - x0)) / 2); x0, x1 = max(0, x0 - m), min(W, x1 + m)
panels(x0, y0, x1, y1, min(1.5, 1600 / (y1 - y0))).save(out + "-route.jpg", quality=90)
print("wrote", out + "-whole.jpg", out + "-route.jpg", "| route box", x0, y0, x1, y1)
