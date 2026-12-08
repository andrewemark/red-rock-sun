"""Front elevation of the terrain around a wall, as a viewer facing the wall would see it (orthographic).
Columns = u (metres along the wall, + to the viewer's right), rows = elevation. Shaded by the rock normal.
Marks: selected wall cells (tint), extra lat/lon points (vertical lines), u grid every 25 m.
usage: python tools/route_match/facade.py <wall_id> <out.png> [label:lat:lon ...]   (run from the repo root)"""
import sys, numpy as np
sys.path.insert(0, "pipeline"); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import build_walls as B
from PIL import Image, ImageDraw
wid, out, marks = args[0], args[1], args[2:]
w = {**B.DEF, **next(x for x in B.CFG["walls"] if x["id"] == wid)}
s = B.select(w)
asp = np.radians(s["asp0"]); nh = np.array([np.sin(asp), np.cos(asp)]); right = np.array([-nh[1], nh[0]])
ax, ay, base = s["ax"], s["ay"], s["base"]
U = np.arange(-320, 321, 1.0); T = np.arange(-150, 450, 1.0)        # t = metres behind the anchor line
V = np.arange(base - 40, base + 380, 1.0)
X = ax + U[:, None] * right[0] - T[None, :] * nh[0]; Y = ay + U[:, None] * right[1] - T[None, :] * nh[1]
col = (X - B.lx0); row = (B.ly0 - Y)
r0 = np.clip(row.astype(int), 0, B.z.shape[0] - 2); c0 = np.clip(col.astype(int), 0, B.z.shape[1] - 2)
Z = B.z[r0, c0]                                                     # nearest-cell profile per column
M = np.maximum.accumulate(Z, axis=1)                                # running max from the front
img = np.zeros((len(V), len(U), 3))
L3 = np.array([0.6 * nh[0] - 0.4 * right[0], 0.6 * nh[1] - 0.4 * right[1], 0.7]); L3 /= np.linalg.norm(L3)  # light from the viewer's upper left
sel = np.zeros(B.z.shape, bool); sel[s["rr"][s["mask"]], s["cc"][s["mask"]]] = True
for i in range(len(U)):
    k = np.searchsorted(M[i], V)                                    # first depth where terrain reaches height v
    ok = k < len(T)
    kk = np.minimum(k, len(T) - 1)
    rr, cc = r0[i, kk], c0[i, kk]
    nrm = B.nrm[rr, cc]
    sh = np.clip(nrm @ L3, 0, 1) * 0.8 + 0.2
    g = np.stack([sh * 0.93, sh * 0.80, sh * 0.68], 1)
    tint = sel[rr, cc]
    g[tint] = g[tint] * np.array([0.7, 0.85, 1.25]); g = np.clip(g, 0, 1)
    g[~ok] = [0.55, 0.7, 0.9]
    img[::-1][:, i] = g
im = Image.fromarray((img * 255).astype(np.uint8)).resize((len(U) * 2, len(V) * 2), Image.NEAREST)
d = ImageDraw.Draw(im)
for u in range(-300, 301, 25):
    x = (u - U[0]) * 2; d.line([(x, im.height - 30), (x, im.height)], fill=(0, 0, 0), width=1)
    if u % 50 == 0: d.text((x + 2, im.height - 28), f"{u:+d}", fill=(0, 0, 0))
for v in range(int(np.ceil(V[0] / 50) * 50), int(V[-1]), 50):
    y = (V[-1] - v) * 2; d.text((2, y), f"{v} m", fill=(0, 0, 0)); d.line([(0, y), (12, y)], fill=(0, 0, 0))
cols = [(255, 0, 0), (0, 160, 0), (200, 0, 200), (0, 0, 0)]
for j, m in enumerate(marks):
    lab, la, lo = m.split(":"); mx, my = B.TO_UTM.transform(float(lo), float(la))
    u = (mx - ax) * right[0] + (my - ay) * right[1]; t = -((mx - ax) * nh[0] + (my - ay) * nh[1])
    x = (u - U[0]) * 2; d.line([(x, 0), (x, im.height - 30)], fill=cols[j % 4], width=2)
    d.text((x + 4, 4 + 14 * j), f"{lab} u={u:+.0f} t={t:+.0f}", fill=cols[j % 4])
    print(lab, f"u={u:+.1f} m  t={t:+.1f} m behind anchor  z={B.z[int(B.ly0 - my), int(mx - B.lx0)]:.0f}")
im.save(out); print("aspect", round(s["asp0"]), "base", round(base), "saved", out)
