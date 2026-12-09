"""A first camera guess for a photo with sky in it, to start the picking page from. Run from the repo root:
  python tools/route_match/guess.py <photo> <id> <x,y of the wall (UTM 11N)> [--bearings 270,90] [--dist 100,900] [--terrain pine-creek]
How: the photo's skyline (pick.py's sky_mask: towers, notches and ridges against the sky) is compared with the lidar's
skyline as seen from each of a few hundred ground positions in front of the wall (bearing = direction from the wall to
the camera). For each position the lidar skyline is computed once as an angle above the horizon for every 0.1 degree of
compass direction; aim, tilt, roll (within 12 degrees of level) and zoom are then fitted so the photo's skyline lies on it,
which costs almost nothing per try, so every position gets many starts. If the photo carries its lens data (EXIF 35 mm
focal length) the zoom is held between 0.6 and 1 times the lens's field of view (a crop shows less), which removes most
wrong answers. (A GPS tag would be better still, but check it on a map first: photo 003's was 9 km off.) The best few are refined, printed as --cam strings and drawn to
data/photos/scratch/<id>-guess-N.jpg (photo with the lidar's skyline in yellow and the photo's in magenta, beside the
lidar seen from that camera) to choose from by eye.
A skyline can fit a wrong camera, most easily when it is one smooth ridge: this is the starting view for picking pairs,
never the registration. Without sky in the photo there is nothing to fit: set --cam by hand."""
import sys, os, io, numpy as np
a = sys.argv[1:]; wall = [float(v) for v in a[2].split(",")]; rest = a[3:]
g = lambda k, d: [float(v) for v in rest[rest.index(k) + 1].split(",")] if k in rest else d
BR, DS = g("--bearings", [270, 90]), g("--dist", [100, 900])
sys.argv = ["pick", a[0], a[1]] + (["--terrain", rest[rest.index("--terrain") + 1]] if "--terrain" in rest else [])
sys.path.insert(0, "tools/route_match"); import pick as K
from scipy import optimize
from PIL import Image, ImageDraw
B = K.B; NC = 160; SKY = K.photo_sky(NC); ok = np.isfinite(SKY)
if ok.sum() < 20: sys.exit(f"only {int(ok.sum())} columns of this photo have a skyline: nothing to fit, set --cam by hand")
U = (np.linspace(0, K.PW - 1, NC)[ok] + 0.5) / K.PH - 0.5 * K.ASP; V = 0.5 - SKY[ok]         # photo skyline, image heights from the centre
span = (BR[1] - BR[0]) % 360 or 360; pos = []
for b in BR[0] + np.arange(0, span + 0.1, 5):
    for d in np.geomspace(DS[0], DS[1], 12):
        x, y = wall[0] + np.sin(np.radians(b)) * d, wall[1] + np.cos(np.radians(b)) * d
        if K.X0 + 30 < x < K.X0 + K.z.shape[1] - 30 and K.Y0 - K.z.shape[0] + 30 < y < K.Y0 - 30: pos.append((x, y, b % 360, d))
pos = np.array(pos); NAZ = 3600; gz = np.array([K.ground(x, y) + 1.6 for x, y in pos[:, :2]])
dist = np.unique(np.concatenate([np.arange(25, 1500, 2.0), np.geomspace(1500, 21000, 120)])); curv = dist ** 2 / (2 * 6371000) * (1 - 0.13)
HZ = B.horizons(pos[:, 0].copy(), pos[:, 1].copy(), gz, B.z, B.lx0, B.ly0, 1.0, *B.lb, B.zf, B.fx0, B.fy0, B.TF.a, dist, curv, NAZ, 0.0)   # degrees up, per 0.1 degree of azimuth
print(f"{len(pos)} positions, {int(ok.sum())} skyline columns", flush=True)
def resid(q, hz):
    yaw, pit, roll, fov = q; a_, e, r = np.radians([yaw, pit, roll]); fl = 0.5 / np.tan(np.radians(fov / 2))
    f = np.array([np.sin(a_) * np.cos(e), np.cos(a_) * np.cos(e), np.sin(e)]); rt = np.array([np.cos(a_), -np.sin(a_), 0.0]); up = np.cross(rt, f)
    rt, up = rt * np.cos(r) + up * np.sin(r), up * np.cos(r) - rt * np.sin(r)
    D = f[None] * fl + rt[None] * U[:, None] + up[None] * V[:, None]; az = np.degrees(np.arctan2(D[:, 0], D[:, 1])) % 360; el = np.degrees(np.arctan2(D[:, 2], np.hypot(D[:, 0], D[:, 1])))
    k = az * (NAZ / 360); k0 = np.floor(k).astype(int) % NAZ; w = k - np.floor(k); h = hz[k0] * (1 - w) + hz[(k0 + 1) % NAZ] * w
    return (el - h) * np.radians(1) * fl * K.PH                             # about pixels
EF = None if "--no-exif" in rest else K.exif_fov()                                                         # the lens's own field of view pins the zoom: a crop can only show less
FLO, FHI, FOVS = (0.6 * EF, 1.03 * EF, (0.95 * EF,)) if EF else (8, 75, (18, 28, 42, 60))
print("zoom from the photo's lens data: at most %.1f degrees high" % EF if EF else "no lens data in the photo: zoom fitted freely", flush=True)
out = []
for i, (x, y, b, d) in enumerate(pos):
    yaw0 = (b + 180) % 360; best = None
    for fov in FOVS:
        for dy in (-25, 0, 25):
            for pit in (8, 22, 38):
                r = optimize.least_squares(resid, [yaw0 + dy, pit, 0, fov], args=(HZ[i],), bounds=([yaw0 - 90, -10, -12, FLO], [yaw0 + 90, 75, 12, FHI]), loss="soft_l1", f_scale=12.0, x_scale=[2, 2, 1, 3], max_nfev=60)
                if best is None or r.cost < best[0]: best = (r.cost, r.x)
    out.append((best[0], i, best[1]))
out.sort(key=lambda t: t[0]); os.makedirs("data/photos/scratch", exist_ok=True); seeds = []
for c, i, q in out:                                                         # the best few that are not neighbours of one another
    if all(np.hypot(pos[i, 0] - pos[j, 0], pos[i, 1] - pos[j, 1]) > 80 for _, j, _ in seeds): seeds.append((c, i, q))
    if len(seeds) == 5: break
# second pass: a 12 m grid, 60 m each way, round each of them, starting from its fit
fine = np.array([(pos[i, 0] + dx, pos[i, 1] + dy, n) for n, (_, i, _) in enumerate(seeds) for dx in np.arange(-60, 61, 12.0) for dy in np.arange(-60, 61, 12.0)])
fz = np.array([K.ground(x, y) + 1.6 for x, y in fine[:, :2]])
HF = B.horizons(fine[:, 0].copy(), fine[:, 1].copy(), fz, B.z, B.lx0, B.ly0, 1.0, *B.lb, B.zf, B.fx0, B.fy0, B.TF.a, dist, curv, NAZ, 0.0); res = []
for k, (x, y, n) in enumerate(fine):
    q0 = seeds[int(n)][2]; r = optimize.least_squares(resid, q0, args=(HF[k],), bounds=([q0[0] - 90, -10, -12, FLO], [q0[0] + 90, 75, 12, FHI]), loss="soft_l1", f_scale=12.0, x_scale=[2, 2, 1, 3], max_nfev=80); res.append((r.cost, k, r.x))
res.sort(key=lambda t: t[0]); picked = []; pos = np.column_stack([fine[:, :2], np.degrees(np.arctan2(fine[:, 0] - wall[0], fine[:, 1] - wall[1])) % 360, np.hypot(fine[:, 0] - wall[0], fine[:, 1] - wall[1])]); HZ = HF
for c, i, q in res:
    if all(np.hypot(pos[i, 0] - pos[j, 0], pos[i, 1] - pos[j, 1]) > 80 for _, j, _ in picked): picked.append((c, i, q))
    if len(picked) == 4: break
cols = np.linspace(0, K.PW - 1, NC)
for n, (c, i, q) in enumerate(picked):
    p = [pos[i, 0], pos[i, 1], q[0] % 360, q[1], q[2], q[3], 0.0, 0.0, 1.6]; e = np.abs(resid(q, HZ[i])); K.S["cam"] = p; K.redraw()
    L = Image.open(io.BytesIO(K.S["match"])); ph = K.IM.resize(L.size); dr = ImageDraw.Draw(ph); s = L.height / K.PH; C, f, rt, up, fl = K.basis(p)
    lid = K.sky_rows(K.z, K.X0, K.Y0, C, f, rt, up, fl, 0.0, 0.0, K.ASP, NC) * K.PH
    dr.line([(cols[k] * s, lid[k] * s) for k in range(NC)], fill=(255, 255, 0), width=3)
    for k in np.nonzero(ok)[0]: dr.ellipse([cols[k] * s - 3, SKY[k] * K.PH * s - 3, cols[k] * s + 3, SKY[k] * K.PH * s + 3], fill=(255, 0, 255))
    both = Image.new("RGB", (L.width * 2, L.height)); both.paste(ph, (0, 0)); both.paste(L, (L.width, 0)); both.resize((both.width * 2 // 3, both.height * 2 // 3)).save(f"data/photos/scratch/{a[1]}-guess-{n}.jpg", quality=85)
    print("guess %d: skyline median %.0f px, 80%% within %.0f px; camera %.0f m from the wall on bearing %.0f   --cam %s" % (n, np.median(e), np.percentile(e, 80), pos[i, 3], pos[i, 2], ",".join("%.1f" % v for v in p[:6])))
