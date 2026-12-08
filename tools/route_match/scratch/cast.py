import sys, json, io, numpy as np
src = open("tools/route_match/pick.py").read().split('\nif __name__ == "__main__":')[0]
sys.argv = ["x", "data/photos/trip-reports/pine-creek/red-rocks-2018/007_route-overlay-blade-runner.jpg", "ginger-buttress-007"]; exec(src)
d = json.load(open(OUT)); p = d["p"]; S["cam"] = p; redraw()
ed = np.asarray(Image.open(io.BytesIO(S["edges"])).resize((PW, PH))); A = np.asarray(IM).astype(np.float32); O = A.copy(); O[ed[..., 3] > 0] = (0, 255, 255)
uv, _ = project(p, [[q["X"], q["Y"], q["Z"]] for q in d["pairs"]])
from PIL import ImageDraw
I = Image.fromarray(O.astype(np.uint8)); dr = ImageDraw.Draw(I)
for q, (u, v) in zip(d["pairs"], uv): dr.ellipse([q["px"] - 9, q["py"] - 9, q["px"] + 9, q["py"] + 9], fill=(0, 255, 0)); dr.ellipse([u - 16, v - 16, u + 16, v + 16], outline=(255, 0, 255), width=5)
I.resize((PW * 2 // 3, PH * 2 // 3)).save("data/photos/scratch/user_overlay.jpg", quality=85)
r, g, b = A[..., 0], A[..., 1], A[..., 2]; red = (r > 120) & (r > 1.8 * g) & (r > 1.8 * b)
lab, n = ndimage.label(ndimage.binary_dilation(red, iterations=4)); sz = ndimage.sum(red, lab, range(1, n + 1)); red &= np.isin(lab, 1 + np.nonzero(sz > 0.1 * sz.max())[0])
C, f, rt, up, fl = basis(p)
def cast(px, py):
    dd = f * fl + rt * ((px + 0.5) / PH - 0.5 * ASP - p[6]) + up * (0.5 + p[7] - (py + 0.5) / PH); dd /= np.linalg.norm(dd); C2 = C + dd * 25.0; t = hits(z, X0, Y0, C2, dd, 5000.0); t = t + 25.0 if t > 0 else t
    return None if t < 0 else [float(C[0] + dd[0] * t), float(C[1] + dd[1] * t), float(C[2] + dd[2] * t), float(t)]
rows = {}
for j in range(PH - 1, 0, -6):
    xs = np.nonzero(red[j])[0]
    if not len(xs): continue
    groups = np.split(xs, np.nonzero(np.diff(xs) > 12)[0] + 1); rows[j] = [float(gp.mean()) for gp in groups]
out = []
for j, cs in rows.items():
    for c in cs:
        w = cast(c, j)
        if w: out.append([c, j] + w)
out = np.array(out); np.save("data/photos/scratch/cast_pts.npy", out)
print("red rows", len(rows), "points", len(out))
for row in out[:: max(1, len(out) // 40)]: print("px %4.0f %4.0f  ->  %.0f %.0f  elev %.0f  dist %.0f" % tuple(row))
for nme, (x, y) in {"GC hand-set": (636106, 3997364), "BR hand-set": (636074, 3997301)}.items():
    dd = np.hypot(out[:, 2] - x, out[:, 3] - y); k = dd.argmin(); print(nme, "nearest cast point %.1f m (elev %.0f, px %d,%d)" % (dd[k], out[k, 4], out[k, 0], out[k, 1]))
    u, _ = project(p, [[x, y, ground(x, y)]]); print("   projects to photo px", u.round(0))
