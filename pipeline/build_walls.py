"""Build viewer data for every wall in walls.json.

Per wall:
  1. Select wall cells: steep, facing the dominant aspect near the anchor, within a height band, connected.
  2. Lay them out in face coordinates (u = metres along the wall, viewer's left->right; v = elevation).
  3. Horizon (skyline) per cell in 180 directions (2 deg): ray-march through the 1 m lidar DEM nearby and the
     30 m-resampled 1/3" DEM out to ~21 km, with earth curvature + refraction (k = 0.13). Numba, parallel.
  4. Year maps: share of the wall in direct sun, 365 days x 144 ten-minute slots, for three steepness settings.
     Sky-view factor per point (for each steepness) and monthly Linke turbidity, for the browser's clear-sky
     irradiance on the rock (W/m2): direct + diffuse sky + light reflected off terrain.
  5. Plan view: 4 m DEM, 1.6 km box, plus the horizon beyond it seen from the anchor.
Writes web/walls/<id>.json, web/walls/<id>.plan.json and web/walls/index.json.

Usage: python pipeline/build_walls.py [wall_id ...]     (run from the repo root)
"""
import json, sys, time, base64, gzip, os, numpy as np, pandas as pd, pvlib, rasterio
from scipy import ndimage
from pyproj import Transformer
from numba import njit, prange

CFG = json.load(open("pipeline/walls.json"))
REG, DEF = CFG["region"], CFG["defaults"]
OUT = "web/walls"; os.makedirs(OUT, exist_ok=True)
NAZ = 180                                                   # 2-degree azimuth steps
DIST = np.unique(np.concatenate([np.arange(1.5, 60, 1.0), np.geomspace(60, 21000, 260)]))
CURV = DIST ** 2 / (2 * 6371000) * (1 - 0.13)
TO_UTM = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True)
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()

@njit(inline="always")
def bilin(g, x0, y0, res, x, y):
    c = (x - x0) / res - 0.5; r = (y0 - y) / res - 0.5
    nr, nc = g.shape
    if r < 0: r = 0.0
    if c < 0: c = 0.0
    if r > nr - 1.001: r = nr - 1.001
    if c > nc - 1.001: c = nc - 1.001
    i = int(r); j = int(c); fr = r - i; fc = c - j
    return (g[i, j] * (1 - fr) * (1 - fc) + g[i, j + 1] * (1 - fr) * fc +
            g[i + 1, j] * fr * (1 - fc) + g[i + 1, j + 1] * fr * fc)

@njit(parallel=True, cache=True)
def horizons(px, py, pz, loc, lx0, ly0, lres, lxmin, lxmax, lymin, lymax, far, fx0, fy0, fres, dist, curv, naz, dmin):
    out = np.zeros((px.shape[0], naz), np.float32)
    for p in prange(px.shape[0]):
        for a in range(naz):
            th = 2 * np.pi * a / naz; sa = np.sin(th); ca = np.cos(th); best = -90.0
            for k in range(dist.shape[0]):
                d = dist[k]
                if d < dmin: continue
                x = px[p] + sa * d; y = py[p] + ca * d
                if lxmin < x < lxmax and lymin < y < lymax: z = bilin(loc, lx0, ly0, lres, x, y)
                else: z = bilin(far, fx0, fy0, fres, x, y)
                ang = np.degrees(np.arctan2(z - curv[k] - pz[p], d))
                if ang > best: best = ang
            out[p, a] = best
    return out

# ---------- load terrain once
t0 = time.time()
L = rasterio.open(REG["local_dem"]); z = L.read(1).astype(np.float64); T = L.transform; n = z.shape[0]
F = rasterio.open(REG["far_dem"]); zf = F.read(1).astype(np.float64); TF = F.transform
zf = np.where(np.isfinite(zf), zf, np.nanmean(zf)); z = np.where(np.isfinite(z), z, np.nanmean(z))
lx0, ly0 = T.c, T.f; fx0, fy0 = TF.c, TF.f
m = 5
lb = (lx0 + m, lx0 + n - m, ly0 - n + m, ly0 - m)
zs = ndimage.gaussian_filter(z, 1.0)
gy, gx = np.gradient(zs); dzde, dzdn = gx, -gy
slope = np.degrees(np.arctan(np.hypot(dzde, dzdn)))
aspect = (np.degrees(np.arctan2(-dzde, -dzdn)) + 360) % 360
nrm = np.stack([-dzde, -dzdn, np.ones_like(z)], -1); nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
print(f"terrain loaded {time.time() - t0:.1f}s")

# ---------- sun positions for a typical year (shared by all walls)
times = pd.date_range("2027-01-01", "2028-01-01", freq="10min", tz="America/Los_Angeles", inclusive="left")
sp = pvlib.solarposition.get_solarposition(times, REG["lat"], REG["lon"], altitude=1400)
alt_all, az_all = sp["apparent_elevation"].values, sp["azimuth"].values
up = np.nonzero(alt_all > 0)[0]
S_alt, S_az = alt_all[up], az_all[up]
S_day = (times.day_of_year.values - 1)[up] % 365; S_slot = (times.hour * 6 + times.minute // 10).values[up]
S_vec = np.stack([np.sin(np.radians(S_az)) * np.cos(np.radians(S_alt)), np.cos(np.radians(S_az)) * np.cos(np.radians(S_alt)), np.sin(np.radians(S_alt))], 1)
S_azi = np.round(S_az / 2).astype(int) % NAZ

def steepen(N, th):
    if not th: return N
    h = N[:, :2]; hl = np.maximum(np.linalg.norm(h, axis=1, keepdims=True), 1e-6)
    t = np.radians(np.maximum(np.degrees(np.arccos(np.clip(N[:, 2], -1, 1))), th))[:, None]
    return np.concatenate([h / hl * np.sin(t), np.cos(t)], 1)

def year_map(hz, N):
    frac = np.zeros((365, 144), np.float32)
    for k in range(0, len(up), 2000):
        sl = slice(k, k + 2000)
        lit = (S_alt[sl][None, :] > hz[:, S_azi[sl]]) & ((N @ S_vec[sl].T) > 0)
        frac[S_day[sl], S_slot[sl]] = lit.mean(0)
    return np.round(frac * 250).astype(np.uint8)

ALBEDO = 0.25                                                # sandstone and desert ground; written to each wall JSON as `albedo`
EL = np.radians(np.arange(0.5, 90, 1.0))                    # 1-degree elevation bands for the sky-view integral

def sky_view(hz, N):
    """Tilted sky-view factor per point: (1/pi) * integral over the sky above the skyline of max(0, n.d) dOmega.
    1 for flat open ground, 0.5 for a vertical wall with a flat horizon. Diffuse sky light on the rock is
    DHI * svf (isotropic sky); the rest of the rock's view, 1 - svf, is terrain that reflects ALBEDO * GHI."""
    az = np.radians(np.arange(NAZ) * 360 / NAZ)
    D = np.stack([np.sin(az)[:, None] * np.cos(EL), np.cos(az)[:, None] * np.cos(EL), np.broadcast_to(np.sin(EL), (NAZ, len(EL)))], -1)
    dO = np.cos(EL) * np.radians(1.0) * np.radians(360 / NAZ)
    out = np.zeros(len(N))
    for i in range(0, len(N), 400):
        c = np.einsum("pk,aek->pae", N[i:i + 400], D).clip(0)
        vis = np.degrees(EL)[None, None, :] > hz[i:i + 400, :, None]
        out[i:i + 400] = (c * vis * dO).sum((1, 2)) / np.pi
    return np.clip(out, 0, 1)

def day_energy(hz, N, svf, base, lat, lon, day):
    """Wall-average clear-sky energy on the rock (kWh/m2) for one day of the typical year, as the browser computes it."""
    t = pd.date_range(pd.Timestamp("2027-01-01") + pd.Timedelta(days=day), periods=144, freq="10min", tz="America/Los_Angeles")
    loc = pvlib.location.Location(lat, lon, "America/Los_Angeles", altitude=base)
    sp = loc.get_solarposition(t); cs = loc.get_clearsky(t, solar_position=sp)
    m = sp.apparent_elevation.values > 0; alt = sp.apparent_elevation.values[m]; az = sp.azimuth.values[m]
    s = np.stack([np.sin(np.radians(az)) * np.cos(np.radians(alt)), np.cos(np.radians(az)) * np.cos(np.radians(alt)), np.sin(np.radians(alt))])
    k = az / (360 / NAZ); k0 = np.floor(k).astype(int) % NAZ; f = k - np.floor(k)
    h = hz[:, k0] * (1 - f) + hz[:, (k0 + 1) % NAZ] * f
    cosi = N @ s; lit = (alt[None] > h) & (cosi > 0)
    E = cs.dni.values[m] * cosi * lit + cs.dhi.values[m] * svf[:, None] + ALBEDO * cs.ghi.values[m] * (1 - svf[:, None])
    return E.mean(0).sum() / 6 / 1000

def select(w):
    """Wall cells for one wall config (defaults already merged). Returns the full-resolution mask and context."""
    ax, ay = TO_UTM.transform(w["lon"], w["lat"])
    col0, row0 = (int(v) for v in ~T * (ax, ay))
    hw = int(max(w["radius"], w["depth"])) + 20                               # work window around the anchor
    r0, r1, c0, c1 = row0 - hw, row0 + hw, col0 - hw, col0 + hw
    rr, cc = np.mgrid[r0:r1, c0:c1]
    S, A, Z = slope[r0:r1, c0:c1], aspect[r0:r1, c0:c1], z[r0:r1, c0:c1]
    dist = np.hypot(rr - row0, cc - col0)
    sn = (dist < 40) & (S > w["min_slope"])
    a, wt = np.radians(A[sn]), S[sn]
    asp0 = (np.degrees(np.arctan2((np.sin(a) * wt).sum(), (np.cos(a) * wt).sum())) + 360) % 360
    base = np.nanpercentile(Z[dist < 60], 2)
    dang = np.abs((A - asp0 + 180) % 360 - 180)
    # search area: a circle of `radius` in front of the anchor, extended `depth` m back into the wall as a strip
    # 2*radius wide, so tall faces whose tops sit far behind the base are not cut off and the wall does not widen
    de, dn = cc - col0, row0 - rr                                            # metres east, north of the anchor
    back = -(de * np.sin(np.radians(asp0)) + dn * np.cos(np.radians(asp0)))  # metres behind the anchor
    side = de * np.cos(np.radians(asp0)) - dn * np.sin(np.radians(asp0))
    inside = np.where(back > 0, (np.abs(side) < w["radius"]) & (back < w["depth"]), dist < w["radius"])
    mask = inside & (S > w["min_slope"]) & (dang < w["aspect_tol"]) & (Z > base - w["below"]) & (Z < base + w["height"])
    mask = ndimage.binary_closing(mask, iterations=2) & (S > 35)
    lab, _ = ndimage.label(mask)
    ids, cnt = np.unique(lab[(dist < 30) & (lab > 0)], return_counts=True)
    if len(ids) == 0: raise RuntimeError("no steep face within 30 m of the anchor: fix lat/lon or parameters")
    mask = lab == ids[np.argmax(cnt)]
    return dict(mask=mask, rr=rr, cc=cc, dist=dist, Z=Z, ax=ax, ay=ay, row0=row0, col0=col0, asp0=asp0, base=base)

def build(w):
    w = {**DEF, **w}; t1 = time.time()
    sel = select(w)
    mask, rr, cc = sel["mask"], sel["rr"], sel["cc"]
    ax, ay, row0, col0, asp0, base = (sel[k] for k in ("ax", "ay", "row0", "col0", "asp0", "base"))
    cs = w["cell"]; mask = mask & ((rr % cs) == 0) & ((cc % cs) == 0)      # thin to one cell per cs x cs metres
    R, C = rr[mask], cc[mask]
    X = lx0 + C + 0.5; Y = ly0 - R - 0.5; Zc = z[R, C]; N = nrm[R, C]; dd = np.hypot(R - row0, C - col0)
    # face layout
    nh = np.array([np.sin(np.radians(asp0)), np.cos(np.radians(asp0))]); right = np.array([-nh[1], nh[0]])
    U = (X - ax) * right[0] + (Y - ay) * right[1]
    umin, vmin = np.floor(U.min()), np.floor(Zc.min())
    W_, H_ = int(np.ceil(U.max()) - umin) + 1, int(np.ceil(Zc.max()) - vmin) + 1
    face = np.full((H_, W_), -1, np.int32)
    seg = np.minimum(np.tan(np.radians(slope[R, C])) * cs, 12 * cs) / 2 + 0.6
    for i in np.argsort(-dd):
        u = int(round(U[i] - umin)); v0 = int(np.floor(Zc[i] - seg[i] - vmin)); v1 = int(np.ceil(Zc[i] + seg[i] - vmin))
        for uu in range(u - cs // 2 - 1, u + cs // 2 + 2):
            if 0 <= uu < W_:
                s_ = face[max(v0, 0):min(v1, H_), uu]; s_[s_ < 0] = i
    filled = ndimage.binary_closing(face >= 0, iterations=2)
    _, idx = ndimage.distance_transform_edt(face < 0, return_indices=True)
    face = np.where(filled, face[idx[0], idx[1]], -1)[::-1]
    t2 = time.time()
    hz = horizons(X + nh[0] * 1.2 + N[:, 0] * 0.3, Y + nh[1] * 1.2 + N[:, 1] * 0.3, Zc + 0.6,
                  z, lx0, ly0, 1.0, *lb, zf, fx0, fy0, TF.a, DIST, CURV, NAZ, 0.0)
    t3 = time.time()
    hzq = np.clip(np.round(hz * 2.5), 0, 255).astype(np.uint8)
    years = {k: year_map(hzq / 2.5, steepen(N, th)) for k, th in (("year", 0), ("year80", 80), ("year90", 90))}
    svfs = {k: sky_view(hzq / 2.5, steepen(N, th)) for k, th in (("svf", 0), ("svf80", 80), ("svf90", 90))}
    tl = pvlib.clearsky.lookup_linke_turbidity(pd.date_range("2027-01-01", periods=12, freq="MS"), w["lat"], w["lon"],
                                               interp_turbidity=False).round(3).tolist()
    t4 = time.time()
    q = lambda v: (v * 127).round().astype(np.int8)
    out = dict(id=w["id"], name=w["name"], lat=w["lat"], lon=w["lon"], src=w.get("src", ""), routes=w.get("routes", []), unplaced=w.get("unplaced", ""),
               aspect=round(float(asp0), 1), base=round(float(base), 1), cell=cs, n=len(R), faceW=W_, faceH=H_,
               umin=float(umin), vmin=float(vmin), hzStep=2,
               nx=b64(q(N[:, 0])), ny=b64(q(N[:, 1])), nz=b64(q(N[:, 2])),
               px=b64((X - ax).astype(np.float32)), py=b64((Y - ay).astype(np.float32)), pz=b64(Zc.astype(np.float32)),
               hz=b64(hzq), face=b64(face.astype(np.int16)), **{k: b64(v) for k, v in years.items()},
               **{k: b64(np.round(v * 250).astype(np.uint8)) for k, v in svfs.items()}, tl=tl, albedo=ALBEDO)
    json.dump(out, open(f"{OUT}/{w['id']}.json", "w"))
    # plan view
    P, half = 4, 800
    zp = ndimage.uniform_filter(z, P)[row0 - half:row0 + half:P, col0 - half:col0 + half:P]
    zmin = float(np.floor(zp.min()))
    hzc = horizons(np.array([ax]), np.array([ay]), np.array([float(z[row0, col0]) + 2]), z, lx0, ly0, 1.0, *lb,
                   zf, fx0, fy0, TF.a, DIST, CURV, 360, half * 1.1)[0]
    json.dump(dict(res=P, size=zp.shape[0], zmin=zmin, z=b64(np.round((zp - zmin) * 10).astype(np.uint16)),
                   hzc=b64(np.clip(np.round(hzc * 2.5), 0, 255).astype(np.uint8))), open(f"{OUT}/{w['id']}.plan.json", "w"))
    size = os.path.getsize(f"{OUT}/{w['id']}.json"); gz = len(gzip.compress(open(f"{OUT}/{w['id']}.json", "rb").read()))
    yr = np.frombuffer(base64.b64decode(out["year"]), np.uint8).reshape(365, 144) / 250
    stats = dict(id=w["id"], name=w["name"], cells=len(R), face_m=f"{W_}x{H_}", aspect=round(float(asp0)),
                 t_select=round(t2 - t1, 1), t_horizon=round(t3 - t2, 1), t_year=round(t4 - t3, 1),
                 mb=round(size / 1e6, 2), mb_gz=round(gz / 1e6, 2),
                 sun_h_jun21=round(yr[171].sum() / 6, 1), sun_h_dec21=round(yr[354].sum() / 6, 1), svf=round(float(svfs["svf"].mean()), 2),
                 kwh_jun21=round(day_energy(hzq / 2.5, N, np.round(svfs["svf"] * 250) / 250, base, w["lat"], w["lon"], 171), 2),
                 kwh_dec21=round(day_energy(hzq / 2.5, N, np.round(svfs["svf"] * 250) / 250, base, w["lat"], w["lon"], 354), 2))
    print(stats, flush=True)
    return stats, dict(id=w["id"], name=w["name"], aspect=round(float(asp0)), n=len(R))

if __name__ == "__main__":
    only = set(sys.argv[1:])
    horizons(np.zeros(1), np.zeros(1), np.zeros(1), z, lx0, ly0, 1.0, *lb, zf, fx0, fy0, TF.a, DIST, CURV, 4, 0.0)  # JIT warm-up
    res = [build(w) for w in CFG["walls"] if not only or w["id"] in only]
    idx_path = f"{OUT}/index.json"
    prev = {e["id"]: e for e in json.load(open(idx_path))} if os.path.exists(idx_path) else {}
    prev.update({e["id"]: e for _, e in res})
    json.dump([prev[w["id"]] for w in CFG["walls"] if w["id"] in prev], open(idx_path, "w"))
    st_path = "data/build_stats.json"
    prev_st = {e["id"]: e for e in json.load(open(st_path))} if os.path.exists(st_path) else {}
    prev_st.update({s["id"]: s for s, _ in res})
    json.dump([prev_st[w["id"]] for w in CFG["walls"] if w["id"] in prev_st], open(st_path, "w"), indent=1)
