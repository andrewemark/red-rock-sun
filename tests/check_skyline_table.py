"""The skyline read from a place's table (pick.Horizon, used by the fit tools since 2026-12-11) against the skyline from
cast rays (pick.sky_rows), for random cameras on every terrain square, some standing outside the square.
Run from the repo root: python tests/check_skyline_table.py   (needs the terrain in data/ and one photo; skips without)
Passes if, per square, the two agree on which columns have a skyline in at least 97 % of columns, and where both have one
the difference is under 3 px at the median and under 12 px for 95 % of columns (the old search's own step is 2.5 px on a
2560 px photo; a thin tower between two table directions accounts for the rest). Columns where a cast ray meets rock
within 30 m of the camera are left out and counted: a camera standing against a cliff sees it differently by the two
methods (a 1 m cell of a cliff is 2 m of height), and neither is right there."""
import sys, os, json, glob, subprocess
if len(sys.argv) == 1:
    photo = next((p for p in (json.load(open(f)).get("photo") for f in sorted(glob.glob("pipeline/photos/*.json")) if "lines" not in f and "trip" not in f) if p and os.path.exists(p)), None)
    if not photo: sys.exit("skipped: no photo in data/photos/")
    bad = [t for t in json.load(open("pipeline/region.json"))["terrain"] if subprocess.call([sys.executable, __file__, photo, t])]
    sys.exit(f"FAILED on {bad}" if bad else print("skyline table: all squares pass"))
import numpy as np
photo, terrain = sys.argv[1], sys.argv[2]; sys.argv = ["pick", photo, "x", "--terrain", terrain]; sys.path.insert(0, "tools/route_match"); import pick as K
def rays(C, f, rt, up, fl):
    """pick.sky_rows with rays that go on to the far side of the square (its own stop 4 km out, and call that sky)."""
    def g(u, v):
        d = f * fl + rt * u + up * v; d = d / np.linalg.norm(d); t = K.hits(K.z, K.X0, K.Y0, C + d * K.NEAR, d, 9000.0); near[0] |= 0 < t < 5; return t > 0
    out = np.zeros(K.NCOL)
    for i in range(K.NCOL):
        u = (i / (K.NCOL - 1)) * K.ASP - 0.5 * K.ASP
        if g(u, 0.5): out[i] = -0.05; continue
        if not g(u, -0.5): out[i] = 1.05; continue
        lo, hi = 0.0, 1.0
        for _ in range(12):
            m = 0.5 * (lo + hi); lo, hi = (lo, m) if g(u, 0.5 - m) else (m, hi)
        out[i] = np.nan if near[0] else hi; near[0] = False
    return out
near = [False]; rng = np.random.default_rng(1); h, w = K.z.shape; cx, cy = K.X0 + w / 2, K.Y0 - h / 2; same = []; diff = []; n = 0; cut = 0
while n < 40:
    x, y = cx + rng.uniform(-1, 1) * (w / 2 + 700), cy + rng.uniform(-1, 1) * (h / 2 + 700)
    p = np.array([x, y, np.degrees(np.arctan2(cx - x, cy - y)) + rng.uniform(-40, 40), rng.uniform(0, 40), rng.uniform(-3, 3), rng.uniform(12, 60), 0, 0, 1.6]); C, f, rt, up, fl = K.basis(p)
    a = rays(C, f, rt, up, fl)
    if not ((a > 0) & (a < 1)).sum() >= 20: continue                      # a view with hardly any skyline says nothing
    b = K.Horizon(p).rows(p, f, rt, up, fl); n += 1
    if b is None: same.append(np.zeros(K.NCOL, bool)); continue
    ok = np.isfinite(a); cut += (~ok).sum(); ia = (a > 0) & (a < 1); ib = (b > 0) & (b < 1); same.append((ia == ib)[ok]); diff.append(np.abs(a - b)[ia & ib & ok] * K.PH)
same = np.concatenate(same); diff = np.concatenate(diff); ok = same.mean() >= 0.97 and np.median(diff) < 3 and np.percentile(diff, 95) < 12
print(f"{terrain}: {n} cameras, photo {K.PH} px high; same columns have a skyline {100 * same.mean():.1f} %; difference median {np.median(diff):.1f} px, 95 % within {np.percentile(diff, 95):.1f}, worst {diff.max():.0f}; {cut} columns left out (rock within 30 m)  {'ok' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
