"""Build viewer data for the faces ("walls") in the configuration: pipeline/region.json and pipeline/canyons/*.json,
read through model.py (region -> canyon -> area -> face -> route).

Per face:
  1. Select wall cells: steep, facing the dominant aspect near the anchor, within a height band, connected.
  2. Lay them out in face coordinates (u = metres along the wall, viewer's left->right; v = elevation).
  3. Horizon (skyline) per cell in 180 directions (2 deg): ray-march through the 1 m lidar DEM nearby and the
     30 m-resampled 1/3" DEM out to ~21 km, with earth curvature + refraction (k = 0.13). Numba, parallel.
  4. Year maps: share of the wall in direct sun, 365 days x 144 ten-minute slots, for three steepness settings.
     Sky-view factor per point (for each steepness) and monthly Linke turbidity, for the browser's clear-sky
     irradiance on the rock (W/m2): direct + diffuse sky + light reflected off terrain.
  5. Plan view: 4 m DEM, 1.6 km box, plus the horizon beyond it seen from the anchor.
Writes web/walls/<canyon>/<id>.json, web/walls/<canyon>/<id>.plan.json, web/walls/<canyon>/<id>.3d.json and web/walls/index.json (the canyons in order and one
row per face). Run build_overview.py afterwards for the canyons' maps.

Usage: python pipeline/build_walls.py [<canyon> | <canyon>/<face id> | <face id> ...]     (run from the repo root)
Nothing named = everything. Only the terrain squares the named faces lie in are loaded, and other faces are left as built.
"""
import json, sys, time, base64, gzip, os, numpy as np, pandas as pd, pvlib, rasterio, model
from scipy import ndimage
from pyproj import Transformer
from numba import njit, prange

REGION, CANYONS = model.load(); DEF = REGION["defaults"]
OUT = "web/walls"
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

# ---------- one terrain square at a time: its two elevation grids, what is derived from them, and the year's sun positions
def use_terrain(name):
    """Load the terrain square `name` (region.json `terrain`). Everything below reads these globals, so every face of one
    square is built before the next square is loaded. The sun positions of the typical year are taken at the square's centre."""
    global REG, z, T, zf, TF, lx0, ly0, fx0, fy0, lb, slope, aspect, nrm, up, S_alt, S_az, S_day, S_slot, S_vec, S_azi, S_times, _zs4
    t0 = time.time(); REG = REGION["terrain"][name]; _zs4 = None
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
    times = pd.date_range("2027-01-01", "2028-01-01", freq="10min", tz="America/Los_Angeles", inclusive="left")
    sp = pvlib.solarposition.get_solarposition(times, REG["lat"], REG["lon"], altitude=1400)
    alt_all, az_all = sp["apparent_elevation"].values, sp["azimuth"].values
    up = np.nonzero(alt_all > 0)[0]
    S_alt, S_az = alt_all[up], az_all[up]
    S_times = times[up]
    S_day = (times.day_of_year.values - 1)[up] % 365; S_slot = (times.hour * 6 + times.minute // 10).values[up]
    S_vec = np.stack([np.sin(np.radians(S_az)) * np.cos(np.radians(S_alt)), np.cos(np.radians(S_az)) * np.cos(np.radians(S_alt)), np.sin(np.radians(S_alt))], 1)
    S_azi = np.round(S_az / 2).astype(int) % NAZ
    print(f"terrain {name} loaded {time.time() - t0:.1f}s")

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

def year_strength(hz, N, svf, base, lat, lon):
    """Wall-average clear-sky sun on the rock (W/m2) for every 10 minutes of the typical year: the formula of day_energy(),
    at the sun positions and with the lit test of year_map(). uint8, 5 W/m2 a step (255 = 1275 or more)."""
    cs = pvlib.location.Location(lat, lon, "America/Los_Angeles", altitude=base).get_clearsky(S_times)
    dni, dhi, ghi = cs.dni.values, cs.dhi.values, cs.ghi.values
    E = np.zeros((365, 144), np.float32); sky = svf.mean(); 
    for k in range(0, len(up), 2000):
        sl = slice(k, k + 2000)
        cosi = N @ S_vec[sl].T
        lit = (S_alt[sl][None, :] > hz[:, S_azi[sl]]) & (cosi > 0)
        E[S_day[sl], S_slot[sl]] = dni[sl] * (cosi * lit).mean(0) + dhi[sl] * sky + ALBEDO * ghi[sl] * (1 - sky)
    return np.clip(np.round(E / 5), 0, 255).astype(np.uint8)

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
    if w.get("outline"):                                                     # a set outline (closed list of [lat, lon]): only rock inside it counts
        from PIL import Image, ImageDraw
        im = Image.new("L", (2 * hw, 2 * hw), 0); pts = [~T * TO_UTM.transform(lo, la) for la, lo in w["outline"]]
        ImageDraw.Draw(im).polygon([(float(c - c0), float(r - r0)) for c, r in pts], fill=1); inside = inside & np.asarray(im).astype(bool)
    mask = inside & (S > w["min_slope"]) & (dang < w["aspect_tol"]) & (Z > base - w["below"]) & (Z < base + w["height"])
    mask = ndimage.binary_closing(mask, iterations=2) & (S > 35)
    lab, _ = ndimage.label(mask)
    ids, cnt = np.unique(lab[(dist < 30) & (lab > 0)], return_counts=True)
    if len(ids) == 0: raise RuntimeError("no steep face within 30 m of the anchor: fix lat/lon or parameters")
    mask = lab == ids[np.argmax(cnt)]
    return dict(mask=mask, rr=rr, cc=cc, dist=dist, Z=Z, ax=ax, ay=ay, row0=row0, col0=col0, asp0=asp0, base=base)

# ---------- faces made from their routes, and the view from in front (walls with "from_routes")
TO_LL = Transformer.from_crs("EPSG:26911", "EPSG:4326", always_xy=True)
VH = 600                                                    # height of the front view in pixels; its width follows the face's shape
_zs4 = None

def route_line(r):
    """A route's line on the rock as (n, 3) UTM x, y, elevation, bottom first. `line` = "file#name" of a line cast
    from a registered photo (pipeline/photos/*-lines.json); otherwise the fall line from `lat`/`lon` for the rope length."""
    global _zs4
    if "line" in r:
        f, _, key = r["line"].partition("#"); L = np.array(json.load(open(f))["lines"][key], float)
    else:
        if _zs4 is None: _zs4 = ndimage.gaussian_filter(z, 4.0)
        x, y = TO_UTM.transform(r["lon"], r["lat"]); pts = [(x, y, z[int(ly0 - y), int(x - lx0)])]; total = sum(r["pitches"]); done = 0.0
        while done < total and len(pts) < 2000:
            x, y, e = pts[-1]; i, j = int(ly0 - y), int(x - lx0)
            gx = (_zs4[i, j + 1] - _zs4[i, j - 1]) / 2; gy = (_zs4[i - 1, j] - _zs4[i + 1, j]) / 2; g = np.hypot(gx, gy)
            if g < 1e-6: break
            nx, ny = x + 2 * gx / g, y + 2 * gy / g; q = (nx, ny, z[int(ly0 - ny), int(nx - lx0)])
            if q[2] < e - 0.5: break
            done += float(np.linalg.norm(np.subtract(q, pts[-1]))); pts.append(q)
        L = np.array(pts)
    if len(L) > 9: L = np.vstack([L[:1], ndimage.uniform_filter1d(L, 9, axis=0, mode="nearest")[1:-1], L[-1:]])
    return L

def select_routes(w):
    """A face made from its routes: steep rock inside the outline of the routes' lines (in plan) plus a margin, facing the
    way the routes' rock faces; rock right beside a route always counts; one solid piece. Same result shape as select()."""
    from PIL import Image, ImageDraw
    fr = w["from_routes"]; pad, near, tol = int(fr.get("margin", 20)), int(fr.get("near", 9)), fr.get("aspect_tol", 60)
    lines = [route_line(r) for r in w["routes"]]; allp = np.vstack(lines)
    hw = pad + 40; c0, c1 = int(allp[:, 0].min() - lx0) - hw, int(allp[:, 0].max() - lx0) + hw; r0, r1 = int(ly0 - allp[:, 1].max()) - hw, int(ly0 - allp[:, 1].min()) + hw
    rr, cc = np.mgrid[r0:r1, c0:c1]; S, A, Z = slope[r0:r1, c0:c1], aspect[r0:r1, c0:c1], z[r0:r1, c0:c1]
    px = lambda L: [(float(x - lx0 - c0), float(ly0 - y - r0)) for x, y in L[:, :2]]
    from scipy.spatial import ConvexHull
    im = Image.new("L", (c1 - c0, r1 - r0), 0); d = ImageDraw.Draw(im); hull = allp[ConvexHull(allp[:, :2]).vertices]
    d.polygon(px(hull), fill=1); ln = Image.new("L", (c1 - c0, r1 - r0), 0); dl = ImageDraw.Draw(ln)
    for L in lines: dl.line(px(L), fill=1, width=1)
    lnm = np.asarray(ln).astype(bool); m = ndimage.binary_dilation(np.asarray(im).astype(bool) | lnm, iterations=pad)
    a = np.radians(aspect[(ly0 - allp[:, 1]).astype(int), (allp[:, 0] - lx0).astype(int)]); a0 = np.degrees(np.arctan2(np.sin(a).mean(), np.cos(a).mean())) % 360
    dang = np.abs((A - a0 + 180) % 360 - 180)
    m &= (S > w["min_slope"]) & (dang < tol); m |= ndimage.binary_dilation(lnm, iterations=near) & (S > 35); m = ndimage.binary_closing(m, iterations=2)
    lab, _ = ndimage.label(m); keep = np.unique(lab[ndimage.binary_dilation(lnm, iterations=4) & m]); m = ndimage.binary_fill_holes(np.isin(lab, keep[keep > 0]))
    if "above" in fr:                                           # a crag under a taller cliff: no rock higher than the top of the nearest route's line, plus this (Cactus Massacre)
        li = np.zeros(m.shape, np.int32)
        for i, L in enumerate(lines): li[np.clip((ly0 - L[:, 1]).astype(int) - r0, 0, m.shape[0] - 1), np.clip((L[:, 0] - lx0).astype(int) - c0, 0, m.shape[1] - 1)] = i + 1
        tops = np.array([L[:, 2].max() for L in lines]); ft = np.array([L[0, :2] for L in lines])   # a fall line that strays onto the cliff behind ends too high: each top is the median of its own and its two nearest neighbours'
        if len(lines) > 2: tops = np.array([np.median(tops[np.argsort(np.hypot(*(ft - f).T))[:3]]) for f in ft])
        _, ind = ndimage.distance_transform_edt(li == 0, return_indices=True); m &= Z < ndimage.gaussian_filter(tops[li[ind[0], ind[1]] - 1], 8.0) + fr["above"]   # smoothed over 8 m, so the top edge has no steps between routes
    if w.get("outline"):                                        # a set outline, as in select(): rock outside it is not this crag (Cactus Massacre: the towers beyond its end routes)
        im = Image.new("L", (c1 - c0, r1 - r0), 0); ImageDraw.Draw(im).polygon([(float(c - c0), float(r - r0)) for c, r in (~T * TO_UTM.transform(lo, la) for la, lo in w["outline"])], fill=1); m &= np.asarray(im).astype(bool)
    if "above" in fr or w.get("outline"):                       # what those cuts left hanging: keep only the pieces a route runs through
        m = ndimage.binary_opening(m, np.ones((3, 3), bool))    # and no teeth or necks narrower than 3 m along the cut edges
        lab, _ = ndimage.label(m); keep = np.unique(lab[ndimage.binary_dilation(lnm, iterations=4) & m]); m = np.isin(lab, keep[keep > 0])
    if "below" in fr: m &= Z > allp[:, 2].min() - fr["below"]   # a route that starts high on a vertical wall: 20 m in plan reaches 150 m down it (Epinephrine above the Black Tower)
    st = m & (S > w["min_slope"]); a = np.radians(A[st]); wt = S[st]; asp0 = (np.degrees(np.arctan2((np.sin(a) * wt).sum(), (np.cos(a) * wt).sum())) + 360) % 360
    k = int(np.argmin(allp[:, 2])); ax, ay = float(allp[k, 0]), float(allp[k, 1]); col0, row0 = int(ax - lx0), int(ly0 - ay)   # anchor: the lowest point of any route
    if "lat" not in w: w["lon"], w["lat"] = (round(float(v), 6) for v in TO_LL.transform(ax, ay))
    return dict(mask=m, rr=rr, cc=cc, dist=np.hypot(rr - row0, cc - col0), Z=Z, ax=ax, ay=ay, row0=row0, col0=col0, asp0=asp0, base=float(Z[m].min()), lines=lines)

@njit(parallel=True, cache=True)
def view_hits(z, x0, y0, C, f, rt, up, fl, asp, cx, cy, W, H, near):
    """Per pixel of a camera view: x, y and distance of the first terrain a ray meets (nan = sky)."""
    out = np.full((H, W, 3), np.nan)
    for j in prange(H):
        for i in range(W):
            d = f * fl + rt * ((i + 0.5) / H - 0.5 * asp - cx) + up * (0.5 + cy - (j + 0.5) / H); d = d / np.sqrt((d ** 2).sum())
            t = near; tp = t
            while t < 6000.0:
                x = C[0] + d[0] * t; y = C[1] + d[1] * t; cc = int(x - x0); rr = int(y0 - y)
                if rr < 1 or cc < 1 or rr >= z.shape[0] - 1 or cc >= z.shape[1] - 1: break
                if z[rr, cc] >= C[2] + d[2] * t:
                    lo = tp; hi = t
                    for _ in range(7):
                        m = 0.5 * (lo + hi)
                        if z[int(y0 - (C[1] + d[1] * m)), int(C[0] + d[0] * m - x0)] >= C[2] + d[2] * m: hi = m
                        else: lo = m
                    out[j, i, 0] = C[0] + d[0] * hi; out[j, i, 1] = C[1] + d[1] * hi; out[j, i, 2] = hi
                    break
                tp = t; t += 0.7 if t < 900 else 2.5
    return out

def start_only(w, r):
    """A rough draft's route (or any route of an area with `starts_only`: a sport crag out of draft, owner 2026-12-13) is published as its start alone (no line, no points of its own, so no numbers of its own),
    unless it was traced or its area has `show_lines` (owner, 2026-12-10). The face is still made from its whole line."""
    return bool(w.get("rough") or w.get("starts_only")) and not w.get("show_lines") and r.get("fit", "approx") != "traced"


def front_view(w, sel, R, C, X, Y, Zc):
    """The face seen from in front, wider than the face so the formation reads: per pixel the face point it shows (-1 =
    other rock, drawn dim), a grey tone for every pixel (0 = sky), and each route's line, pitch marks and points."""
    v = w.get("view", {}); m = sel["mask"]; rr, cc = sel["rr"], sel["cc"]; r0, c0 = rr[0, 0], cc[0, 0]
    mx, my, mz = lx0 + cc[m] + 0.5, ly0 - rr[m] - 0.5, sel["Z"][m]; cx, cy = mx.mean(), my.mean(); zlo, zhi = mz.min(), mz.max(); zmid = (zlo + zhi) / 2
    b = np.radians(v.get("bearing", sel["asp0"])); D = v.get("dist", 650.0)
    Cx, Cy = cx + np.sin(b) * D, cy + np.cos(b) * D; Cam = np.array([Cx, Cy, max(zmid - 40, z[int(ly0 - Cy), int(Cx - lx0)] + 2)])
    f = np.array([cx, cy, zmid + 15]) - Cam; f /= np.linalg.norm(f); rt = np.cross(f, [0, 0, 1.0]); rt /= np.linalg.norm(rt); up = np.cross(rt, f)
    # frame it like a photo topo: the face fills most of the picture, and the picture's shape follows the face
    q = np.stack([mx, my, mz], 1) - Cam; qz = q @ f; fu, fv = (q @ rt) / qz, (q @ up) / qz
    fl = 1.0 / ((fv.max() - fv.min()) * v.get("frame", 1.3)); asp = float(np.clip((fu.max() - fu.min()) * v.get("sides", 2.4) * fl, 0.62, 1.25))
    need = (fu.max() - fu.min()) * fl * 1.1                                         # a face too wide for that shape (a long crag): a wider picture,
    if need > asp: asp = float(min(need, 2.0)); fl *= min(1.0, asp / need)          # up to 2:1, then seen from further off, so no route is cut off
    pcx, pcy = -fl * (fu.max() + fu.min()) / 2, fl * (fv.max() + fv.min()) / 2      # image-centre shift that puts the face in the middle
    VW = int(round(VH * asp)); fov = 2 * np.arctan(0.5 / fl)
    hit = view_hits(z, lx0, ly0, Cam, f, rt, up, fl, asp, pcx, pcy, VW, VH, 25.0); ok = np.isfinite(hit[..., 0])
    hr = np.clip((ly0 - np.where(ok, hit[..., 1], ly0 - 5)).astype(int), 0, z.shape[0] - 1); hc = np.clip((np.where(ok, hit[..., 0], lx0 + 5) - lx0).astype(int), 0, z.shape[1] - 1)
    pm = np.full(m.shape, -1, np.int32); pm[R - r0, C - c0] = np.arange(len(R)); _, ind = ndimage.distance_transform_edt(pm < 0, return_indices=True); pm = pm[ind[0], ind[1]]
    wr, wc = hr - r0, hc - c0; inw = ok & (wr >= 0) & (wc >= 0) & (wr < m.shape[0]) & (wc < m.shape[1])
    idx = np.full((VH, VW), -1, np.int32); sel_ = np.zeros((VH, VW), bool); sel_[inw] = m[wr[inw], wc[inw]]; idx[sel_] = pm[wr[sel_], wc[sel_]]
    def proj(P):
        q = np.asarray(P, float) - Cam; zc = q @ f; return np.stack([(fl * (q @ rt) / zc + pcx + 0.5 * asp) * VH, (0.5 + pcy - fl * (q @ up) / zc) * VH], -1), np.linalg.norm(q, axis=1)
    # in the picture too: one solid piece. Keep the patches a route runs through, fill pinholes.
    mk = ndimage.binary_closing(idx >= 0, iterations=3); lab, n = ndimage.label(mk); seed = np.zeros((VH, VW), bool)
    for L in sel["lines"]:
        q, _ = proj(L); qi = np.round(q).astype(int); g = (qi[:, 0] >= 0) & (qi[:, 0] < VW) & (qi[:, 1] >= 0) & (qi[:, 1] < VH); seed[qi[g, 1], qi[g, 0]] = True
    kp = np.unique(lab[ndimage.binary_dilation(seed, iterations=4) & mk]); mk = ndimage.binary_fill_holes(np.isin(lab, kp[kp > 0])) & ok
    _, ind = ndimage.distance_transform_edt(idx < 0, return_indices=True); idx = np.where(mk, idx[ind[0], ind[1]], -1)
    # tone: an aerial image as grey where one is named and on disk, times a soft shading; plain shading otherwise
    nn = nrm[hr, hc]; toc = Cam[None, None, :] - np.stack([np.where(ok, hit[..., 0], 0), np.where(ok, hit[..., 1], 0), z[hr, hc]], -1); toc /= np.linalg.norm(toc, axis=-1, keepdims=True)
    Lf = rt * -0.5 + up * 0.5 - f * 0.7; Lf /= np.linalg.norm(Lf); tone = (0.5 + 0.5 * np.clip((nn * toc).sum(-1), 0, 1)) * (0.75 + 0.25 * np.clip(nn @ Lf, 0, 1))
    an = v.get("aerial")
    if an and os.path.exists(f"data/naip/{an}.jpg"):
        from PIL import Image
        bb = json.load(open(f"data/naip/{an}.json"))["bbox"]; A = np.asarray(Image.open(f"data/naip/{an}.jpg").convert("L")).astype(np.float32) / 255; ah, aw = A.shape
        ax_ = np.clip(((hit[..., 0] - bb[0]) / (bb[2] - bb[0]) * aw), 0, aw - 1); ay_ = np.clip(((bb[3] - hit[..., 1]) / (bb[3] - bb[1]) * ah), 0, ah - 1)
        inb = ok & (hit[..., 0] > bb[0]) & (hit[..., 0] < bb[2]) & (hit[..., 1] > bb[1]) & (hit[..., 1] < bb[3])
        av = A[np.where(inb, ay_, 0).astype(int), np.where(inb, ax_, 0).astype(int)]; tone = np.where(inb, (0.3 + 0.85 * av ** 0.9) * tone, tone * 0.8)
    elif an: print(f"  {w['id']}: aerial image data/naip/{an}.jpg not found, view drawn with plain shading")
    tone = np.where(ok, np.clip(np.round(tone * 200), 1, 255), 0).astype(np.uint8)
    # routes: line and pitch marks in view pixels (third number: 1 = in sight, 0 = behind other rock), and the face points along the line
    P3 = np.stack([X, Y, Zc], 1); routes = []; nh = np.array([np.sin(np.radians(sel["asp0"])), np.cos(np.radians(sel["asp0"]))]); right = np.array([-nh[1], nh[0]])
    for r, L in zip(w["routes"], sel["lines"]):
        q, dist = proj(L); qi = np.round(q).astype(int); vis = np.ones(len(L), bool)
        for j, (u_, v_) in enumerate(qi):
            if 0 <= u_ < VW and 0 <= v_ < VH and ok[v_, u_]: vis[j] = dist[j] <= hit[v_, u_, 2] + 8.0
        seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; tk = [q[np.searchsorted(seg, c)].round(1).tolist() for c in np.cumsum(r.get("pitches", []))[:-1] if c < seg[-1]]
        if r.get("top_belay") and r.get("pitches"): tk.append(q[-1].round(1).tolist())   # the line ends at the last belay the topo marks: mark it too
        wd = r.get("width", 6 if r.get("fit", "approx") == "traced" else 12)
        dmin = np.full(len(P3), 1e9)
        for a0 in range(0, len(L), 64): dmin = np.minimum(dmin, np.linalg.norm(P3[:, None, :] - L[None, a0:a0 + 64, :], axis=2).min(1))
        cells = np.nonzero(dmin <= wd)[0]
        if len(cells) == 0: cells = np.array([int(np.argmin(dmin))])
        u = round(float((L[0, 0] - sel["ax"]) * right[0] + (L[0, 1] - sel["ay"]) * right[1]), 1); vl = np.column_stack([q.round(1), vis.astype(int)]).ravel().tolist()
        if start_only(w, r): routes.append(dict(n=r["n"], g=r.get("g", ""), fit=r.get("fit", "approx"), line=False, u=u, vl=vl[:3], vt=[], cells=[])); continue
        routes.append(dict(n=r["n"], g=r.get("g", ""), fit=r.get("fit", "approx"), len=round(float(seg[-1])), u=u, vl=vl, vt=tk, cells=cells.tolist()))
    view = dict(w=VW, h=VH, idx=b64(idx.astype(np.int16)), tone=b64(tone), bearing=round(float(np.degrees(b)) % 360, 1), dist=D, fov=round(float(np.degrees(fov)), 1),
                cam=[round(float(c), 1) for c in Cam])
    return view, routes

def plan_grid(row0, col0, half, P):
    """Elevations for a face's plan view: 2 x half metres square round the anchor, one value per P metres, from the 1 m
    square. A face nearer than `half` to the square's edge gets the part beyond the edge from the far grid, so the anchor
    stays in the middle of the plan."""
    n = z.shape[0]; zu = ndimage.uniform_filter(z, P); r_ = np.arange(row0 - half, row0 + half, P); c_ = np.arange(col0 - half, col0 + half, P)
    if r_[0] >= 0 and c_[0] >= 0 and r_[-1] < n and c_[-1] < n: return zu[row0 - half:row0 + half:P, col0 - half:col0 + half:P]
    yy, xx = np.meshgrid(ly0 - r_ - 0.5, lx0 + c_ + 0.5, indexing="ij")
    zp = ndimage.map_coordinates(zf, [(fy0 - yy) / -TF.e - 0.5, (xx - fx0) / TF.a - 0.5], order=1, mode="nearest")
    ir = (r_ >= 0) & (r_ < n); ic = (c_ >= 0) & (c_ < n); zp[np.ix_(ir, ic)] = zu[np.ix_(r_[ir], c_[ic])]
    return zp

def build(w):
    w = {**DEF, **w}; t1 = time.time(); path = f"{OUT}/{w['canyon_id']}/{w['id']}"; os.makedirs(os.path.dirname(path), exist_ok=True)
    sel = select_routes(w) if w.get("from_routes") else select(w)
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
    years["yearE"] = year_strength(hzq / 2.5, N, np.round(svfs["svf"] * 250) / 250, base, w["lat"], w["lon"])
    tl = pvlib.clearsky.lookup_linke_turbidity(pd.date_range("2027-01-01", periods=12, freq="MS"), w["lat"], w["lon"],
                                               interp_turbidity=False).round(3).tolist()
    t4 = time.time()
    q = lambda v: (v * 127).round().astype(np.int8)
    extra = {}
    if w.get("from_routes"):
        view, vroutes = front_view(w, sel, R, C, X, Y, Zc); extra = dict(view=view, canyon=w["canyon"])
    pub = lambda r: {k: v for k, v in r.items() if k != "src"}                      # where a position comes from stays in the canyon file, never on the site
    out = dict(id=w["id"], name=w["name"], lat=w["lat"], lon=w["lon"], routes=(vroutes if extra else [pub(r) for r in w.get("routes", [])]), unplaced=w.get("unplaced", ""), **extra, **({"rough": True} if w.get("rough") else {}),
               aspect=round(float(asp0), 1), base=round(float(base), 1), cell=cs, n=len(R), faceW=W_, faceH=H_,
               umin=float(umin), vmin=float(vmin), hzStep=2,
               nx=b64(q(N[:, 0])), ny=b64(q(N[:, 1])), nz=b64(q(N[:, 2])),
               px=b64((X - ax).astype(np.float32)), py=b64((Y - ay).astype(np.float32)), pz=b64(Zc.astype(np.float32)),
               hz=b64(hzq), face=b64(face.astype(np.int16)), **{k: b64(v) for k, v in years.items()},
               **{k: b64(np.round(v * 250).astype(np.uint8)) for k, v in svfs.items()}, tl=tl, albedo=ALBEDO)
    json.dump(out, open(path + ".json", "w"))
    # plan view
    P, half = 4, 800
    zp = plan_grid(row0, col0, half, P)
    zmin = float(np.floor(zp.min()))
    hzc = horizons(np.array([ax]), np.array([ay]), np.array([float(z[row0, col0]) + 2]), z, lx0, ly0, 1.0, *lb,
                   zf, fx0, fy0, TF.a, DIST, CURV, 360, half * 1.1)[0]
    json.dump(dict(res=P, size=zp.shape[0], zmin=zmin, z=b64(np.round((zp - zmin) * 10).astype(np.uint16)),
                   hzc=b64(np.clip(np.round(hzc * 2.5), 0, 255).astype(np.uint8))), open(path + ".plan.json", "w"))
    # 3D view (the viewer fetches it only when its 3D switch is used): the 1 m elevations round the face, M3 metres past
    # its cells on every side, and each route's line on the ground where the face is made from its routes
    M3 = 120; ra, rb = max(0, int(R.min()) - M3), min(z.shape[0], int(R.max()) + M3 + 1); ca, cb = max(0, int(C.min()) - M3), min(z.shape[1], int(C.max()) + M3 + 1)
    z3 = z[ra:rb, ca:cb]; z3min = float(np.floor(z3.min())); rel = lambda L: np.column_stack([L[:, 0] - ax, L[:, 1] - ay, L[:, 2]]).round(1).ravel().tolist()
    r3 = []
    for r, L in zip(w.get("routes", []), sel.get("lines", [])):
        seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; tk = [L[np.searchsorted(seg, c)] for c in np.cumsum(r.get("pitches", []))[:-1] if c < seg[-1]]
        if r.get("top_belay") and r.get("pitches"): tk.append(L[-1])
        r3.append(dict(l=rel(L[:1]), t=[]) if start_only(w, r) else dict(l=rel(L), t=rel(np.array(tk)) if tk else []))
    json.dump(dict(x0=round(float(lx0 + ca + 0.5 - ax), 2), y0=round(float(ly0 - ra - 0.5 - ay), 2), w=int(cb - ca), h=int(rb - ra), zmin=z3min,
                   z=b64(np.round((z3 - z3min) * 10).astype(np.uint16)), routes=r3), open(path + ".3d.json", "w"))
    size = os.path.getsize(path + ".json"); gz = len(gzip.compress(open(path + ".json", "rb").read()))
    yr = np.frombuffer(base64.b64decode(out["year"]), np.uint8).reshape(365, 144) / 250
    stats = dict(canyon=w["canyon_id"], id=w["id"], name=w["name"], cells=len(R), face_m=f"{W_}x{H_}", aspect=round(float(asp0)),
                 t_select=round(t2 - t1, 1), t_horizon=round(t3 - t2, 1), t_year=round(t4 - t3, 1),
                 mb=round(size / 1e6, 2), mb_gz=round(gz / 1e6, 2),
                 sun_h_jun21=round(yr[171].sum() / 6, 1), sun_h_dec21=round(yr[354].sum() / 6, 1), svf=round(float(svfs["svf"].mean()), 2),
                 kwh_jun21=round(day_energy(hzq / 2.5, N, np.round(svfs["svf"] * 250) / 250, base, w["lat"], w["lon"], 171), 2),
                 kwh_dec21=round(day_energy(hzq / 2.5, N, np.round(svfs["svf"] * 250) / 250, base, w["lat"], w["lon"], 354), 2))
    print(stats, flush=True)
    # routes (how many) and view (front view w, h) let the viewer lay the page out before the wall's own file arrives
    return stats, dict(canyon=w["canyon_id"], area=w["area"], id=w["id"], name=w["name"], aspect=round(float(asp0)), n=len(R), routes=len(out["routes"]),
                       **({"view": [out["view"]["w"], out["view"]["h"]]} if out.get("view") else {}),
                       **({"draft": True} if w.get("draft") else {}), **({"rough": True} if w.get("rough") else {}),
                       **({"detailed": True} if model.detailed(out) else {}),
                       sun=b64(np.clip(np.round(yr.sum(1) / 6 * 10), 0, 255).astype(np.uint8)))   # hours of direct sun (wall average) x10, per day of the typical year

if __name__ == "__main__":
    todo = model.pick(CANYONS, sys.argv[1:]); res = []
    for sq in dict.fromkeys(w["terrain"] for w in todo):       # terrain squares in the order they are first needed
        use_terrain(sq)
        horizons(np.zeros(1), np.zeros(1), np.zeros(1), z, lx0, ly0, 1.0, *lb, zf, fx0, fy0, TF.a, DIST, CURV, 4, 0.0)  # JIT warm-up
        res += [build(w) for w in todo if w["terrain"] == sq]
    # index.json and build_stats.json keep the configuration's order; faces not rebuilt in this run keep their rows
    order = [model.key(w) for c in CANYONS for w in c["faces"]]; k = lambda e: e["canyon"] + "/" + e["id"]
    def merged(path, new, rows=lambda j: j):
        prev = {k(e): e for e in rows(json.load(open(path)))} if os.path.exists(path) else {}
        prev.update({k(e): e for e in new})
        return [prev[i] for i in order if i in prev]
    walls = merged(f"{OUT}/index.json", [e for _, e in res], lambda j: j["walls"])
    t0 = REGION["terrain"][CANYONS[0]["terrain"]]
    json.dump(dict(region=REGION["name"], lat=t0["lat"], lon=t0["lon"], canyons=[dict(id=c["id"], name=c["name"]) for c in CANYONS], walls=walls), open(f"{OUT}/index.json", "w"))
    json.dump(merged("data/build_stats.json", [s for s, _ in res]), open("data/build_stats.json", "w"), indent=1)
