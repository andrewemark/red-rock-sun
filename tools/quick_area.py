"""Tools for adding an area the quick way (docs/adding-an-area.md, "The quick way"). Run from the repo root.

  quick_area.py routes <rrb place path or its last word>
      The area's routes from data/rrb/bundle.json, left to right: grade, type, length, stars, where the text says each starts,
      and the one map point, with its distance from each edge of every terrain square that holds it.

  quick_area.py look <terrain> <lat> <lon> [half_m=250] [--bearing B] [--name N]
      Two pictures to find the crag from one map point: data/quick/<N>-plan.png (steep rock coloured by the way it faces,
      on shaded terrain, beside the aerial photo of the same box; the point is circled) and data/quick/<N>-front.png (the
      terrain seen from in front, level, coloured from the aerial; ticks are metres along the wall and elevation).
      Prints the steep bands near the point (size, height, facing) and the bearing it looked along: the direction a viewer
      in front of the wall looks, which is the facing of the largest band near the point plus 180, unless --bearing is given.

  quick_area.py starts <terrain> <lat> <lon> <bearing> [--rrb <place path>] [--name N] [--steep 55] "Route=u" "Route=u@d" ...
      Puts each route's start at the foot of the cliff `u` metres to the right of the map point, for a viewer looking along
      <bearing>. The foot is the first 6 m run of rock steeper than 55 degrees going into the wall from 30 m in front of
      the point (`@d`: start looking d metres behind the point instead, for a tier set back above the main wall; --steep 45 for a slab).
      Prints one line per route for the canyon's file, with grade and length from the bundle when --rrb names the area,
      the height of steep rock above each start to compare with the route's length, and writes data/quick/<N>-starts.png.

  quick_area.py show <canyon>/<face> [out.png]
      The picture for the owner's check, after build_walls.py: the selected rock in orange, in plan on the aerial and from in
      front, with each route's line numbered left to right. Default out: data/quick/<face>-selected.png.

`u` is metres along the wall, increasing to the right of a viewer facing it (the site's convention). Pictures and aerials
are scratch (data/quick/ and data/naip/ are not in git); copy the one for the check to docs/tasks/checks/<slug>/.
"""
import sys, os, json, base64, colorsys, urllib.request, urllib.parse, numpy as np, rasterio
from numba import njit
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont
from pyproj import Transformer
sys.path.insert(0, "pipeline"); import model

TO_UTM = Transformer.from_crs("EPSG:4326", "EPSG:26911", always_xy=True); TO_LL = Transformer.from_crs("EPSG:26911", "EPSG:4326", always_xy=True)
FNT = ImageFont.load_default(size=15); OUT = "data/quick"; RAMP = np.array([colorsys.hsv_to_rgb(k / 360, 1, 1) for k in range(360)]) * 255


def opts(args, *names):
    """Split `--name value` pairs from positional arguments."""
    o, pos, i = {}, [], 0
    while i < len(args):
        if args[i].startswith("--") and args[i][2:] in names: o[args[i][2:]] = args[i + 1]; i += 2
        else: pos.append(args[i]); i += 1
    return o, pos


class Box:
    """A square of the 1 m terrain around a point: elevation, slope, facing, and metres along (U) and into (D) the wall."""
    def __init__(s, terrain, cx, cy, half, bearing=None):
        reg = model.load()[0]["terrain"][terrain]; L = rasterio.open(reg["local_dem"]); T = L.transform; n = L.height
        c0, r0 = (int(v) for v in ~T * (cx, cy)); half = int(min(half, c0 - 2, r0 - 2, n - c0 - 2, n - r0 - 2))
        s.z = L.read(1, window=((r0 - half, r0 + half), (c0 - half, c0 + half))).astype(np.float64); L.close()
        s.cx, s.cy, s.half = cx, cy, half; s.x0, s.y1 = T.c + c0 - half, T.f - (r0 - half)          # west and north edge
        gy, gx = np.gradient(ndimage.gaussian_filter(s.z, 1.0)); s.gx, s.gy = gx, gy
        s.slope = np.degrees(np.arctan(np.hypot(gx, gy))); s.aspect = (np.degrees(np.arctan2(-gx, gy)) + 360) % 360
        rr, cc = np.mgrid[0:2 * half, 0:2 * half]; s.X = s.x0 + cc + 0.5 - cx; s.Y = s.y1 - rr - 0.5 - cy
        if bearing is not None: s.look(bearing)

    def look(s, bearing):
        b = np.radians(bearing); s.bearing = bearing; s.f = np.array([np.sin(b), np.cos(b)]); s.rt = np.array([np.cos(b), -np.sin(b)])
        s.U = s.X * s.rt[0] + s.Y * s.rt[1]; s.D = s.X * s.f[0] + s.Y * s.f[1]

    def xy(s, u, d): return s.cx + u * s.rt[0] + d * s.f[0], s.cy + u * s.rt[1] + d * s.f[1]
    def rc(s, x, y): return int(s.y1 - y), int(x - s.x0)
    def inside(s, x, y): r, c = s.rc(x, y); return 1 <= r < 2 * s.half - 1 and 1 <= c < 2 * s.half - 1

    def shade(s):
        return np.clip(0.55 + 0.6 * (-s.gx * 0.7 - s.gy * 0.7) / np.sqrt(1 + s.gx ** 2 + s.gy ** 2), 0, 1)

    def aerial(s):
        """Public-domain aerial photo (USGS NAIP, about 0.6 m) of the box as float RGB at 1 m, or None. Kept in data/naip/."""
        bb = [round(s.x0), round(s.y1 - 2 * s.half), round(s.x0 + 2 * s.half), round(s.y1)]; f = f"data/naip/quick_{bb[0]}_{bb[1]}_{2 * s.half}.jpg"
        if not os.path.exists(f):
            q = urllib.parse.urlencode(dict(bbox=",".join(map(str, bb)), bboxSR=26911, imageSR=26911, size=f"{4 * s.half},{4 * s.half}", format="jpgpng", f="image"))
            try:
                os.makedirs("data/naip", exist_ok=True)
                req = urllib.request.Request("https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer/exportImage?" + q, headers={"User-Agent": "terrain-research/0.1"})
                open(f, "wb").write(urllib.request.urlopen(req, timeout=120).read())
            except Exception as e: print("no aerial photo:", e); return None
        return np.asarray(Image.open(f).convert("RGB").resize((2 * s.half, 2 * s.half), Image.BILINEAR)).astype(np.float64) / 255


def plan(b, sc, base, marks=(), lines=(), ticks=None, legend=False):
    """North-up picture of the box at `sc` pixels per metre. `base` is an RGB array at 1 m. marks: (x, y, label, colour);
    lines: (array of x y, colour); ticks: metres along the wall to rule across it."""
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).resize((2 * b.half * sc,) * 2, Image.BILINEAR); d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - b.x0) * sc, (b.y1 - y) * sc)
    for u in ticks or ():
        d.line([P(*b.xy(u, -25)), P(*b.xy(u, 70))], fill=(255, 255, 0) if u % 50 == 0 else (255, 255, 170), width=1)
        d.text(P(*b.xy(u, -31)), f"{u}", fill=(255, 255, 0), font=FNT, anchor="mm")
    for L, col in lines: d.line([P(x, y) for x, y in L], fill=col, width=max(2, sc // 2))
    for x, y, t, col in marks:
        px, py = P(x, y); d.ellipse([px - 5, py - 5, px + 5, py + 5], outline=col, width=2)
        if t: d.text((px + 7, py - 8), t, fill=col, font=FNT, stroke_width=2, stroke_fill=(0, 0, 0))
    step = 50 if b.half > 120 else 20
    for g in range(int(np.ceil(b.x0 / step)) * step, int(b.x0 + 2 * b.half), step): d.text(((g - b.x0) * sc + 2, 2), f"E{g % 10000}", fill=(255, 255, 255), font=FNT, stroke_width=2, stroke_fill=(0, 0, 0))
    for g in range(int(np.ceil((b.y1 - 2 * b.half) / step)) * step, int(b.y1), step): d.text((2, (b.y1 - g) * sc - 8), f"N{g % 10000}", fill=(255, 255, 255), font=FNT, stroke_width=2, stroke_fill=(0, 0, 0))
    if legend:
        for k, t in zip(range(0, 360, 45), "N NE E SE S SW W NW".split()):
            x = 8 + k // 45 * 44; d.rectangle([x, im.size[1] - 26, x + 40, im.size[1] - 6], fill=tuple(RAMP[k].astype(int))); d.text((x + 20, im.size[1] - 16), t, fill=(0, 0, 0), font=FNT, anchor="mm")
    return im


def facing_colours(b):
    img = np.stack([b.shade() * 225] * 3, -1); st = b.slope > 50
    img[st] = 0.35 * img[st] + 0.65 * RAMP[b.aspect[st].astype(int) % 360]; return img


@njit(cache=True)
def _paint(U, D, z, zlo, col, tag, umin, zmin, W, H, sc):
    img = np.zeros((H, W, 3)); dep = np.full((H, W), 1e9); hit = np.zeros((H, W), np.int32)
    for i in range(U.shape[0]):
        for j in range(U.shape[1]):
            u0 = int((U[i, j] - umin) * sc); a = int((zlo[i, j] - zmin) * sc); t = int((z[i, j] - zmin) * sc) + 1
            for uu in range(u0 - 1, u0 + sc):
                if uu < 0 or uu >= W: continue
                for v in range(a, t + 1):
                    if 0 <= v < H and D[i, j] < dep[H - 1 - v, uu]: dep[H - 1 - v, uu] = D[i, j]; img[H - 1 - v, uu] = col[i, j]; hit[H - 1 - v, uu] = tag[i, j]
    return img, hit


def front(b, sc, col, tag=None, lines=(), labels=()):
    """Level view from in front (along b.bearing): every 1 m cell is drawn as a strip from its own height down to its lowest
    neighbour, nearest rock wins. col: RGB 0..1 at 1 m. tag: int array, cells > 0 are tinted orange. lines: (array of
    x y z, colour) drawn where they are not hidden; labels: (x, y, z, text)."""
    n = np.stack([-b.gx, b.gy, np.ones_like(b.z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    lt = np.array([-b.f[0] - 0.6 * b.rt[0], -b.f[1] - 0.6 * b.rt[1], 0.7]); lt /= np.linalg.norm(lt)
    c = col * (0.45 + 0.75 * (np.clip((n * lt).sum(-1), 0, 1) * 0.85 + 0.15))[..., None]
    umin, zmin = b.U.min(), b.z.min(); W, H = int((b.U.max() - umin) * sc) + 2, int((b.z.max() - zmin) * sc) + 2
    img, hit = _paint(b.U, b.D, b.z, ndimage.minimum_filter(b.z, 3), c, (tag if tag is not None else np.zeros(b.z.shape)).astype(np.int32), umin, zmin, W, H, sc)
    img = np.clip(img, 0, 1) * 255; sel = hit > 0; img[sel] = 0.45 * img[sel] + 0.55 * np.array([255, 130, 0])
    im = Image.fromarray(img.astype(np.uint8)); d = ImageDraw.Draw(im)
    P = lambda x, y, e: (((x - b.cx) * b.rt[0] + (y - b.cy) * b.rt[1] - umin) * sc, H - 1 - (e - zmin) * sc)
    for L, colr in lines: d.line([P(*p) for p in L], fill=colr, width=3)
    for x, y, e, t in labels: px, py = P(x, y, e); d.text((px, py + 12), t, fill=(255, 255, 255), font=FNT, anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
    for u in range(int(np.ceil(umin / 25)) * 25, int(b.U.max()), 25): x = (u - umin) * sc; d.line([x, H - 14, x, H], fill=(255, 255, 0)); d.text((x + 3, H - 17), str(u), fill=(255, 255, 0), font=FNT)
    for e in range(int(np.ceil(zmin / 25)) * 25, int(b.z.max()), 25): y = H - 1 - (e - zmin) * sc; d.line([0, y, 14, y], fill=(255, 255, 0)); d.text((17, y - 8), f"{e} m", fill=(255, 255, 0), font=FNT)
    return im


def crop_rows(im, tag_rows=None, pad=40):
    """Drop the empty sky above the terrain."""
    a = np.asarray(im).sum(-1); rows = np.nonzero(a.sum(1) > 0)[0]
    return im.crop((0, max(0, rows[0] - pad), im.size[0], im.size[1])) if len(rows) else im


def side_by_side(ims, pad=6):
    h = max(i.size[1] for i in ims); o = Image.new("RGB", (sum(i.size[0] for i in ims) + pad * (len(ims) - 1), h), (20, 20, 20)); x = 0
    for i in ims: o.paste(i, (x, 0)); x += i.size[0] + pad
    return o


def bundle_routes(place):
    b = json.load(open("data/rrb/bundle.json")); pl = [p for p in b["places"] if p["path"] == place or p["path"].endswith("/" + place)]
    if len(pl) != 1: raise SystemExit(f"{len(pl)} places match {place}: " + ", ".join(p["path"] for p in pl[:8]))
    cs = sorted((c for c in b["climbs"] if c.get("placePath") == pl[0]["path"]), key=lambda c: c.get("leftRightIndex", 999)); return pl[0], cs


def cmd_routes(args):
    p, cs = bundle_routes(args[0]); co = p.get("coordinates") or {}; reg = model.load()[0]
    print(p["path"], "|", p.get("name"), "| point", co.get("lat"), co.get("lng"), "| elevation", p.get("elevationM"), "| faces", (p.get("exposure") or {}).get("aspect"))
    if co:
        x, y = TO_UTM.transform(co["lng"], co["lat"])
        for name, t in reg["terrain"].items():
            tx, ty = TO_UTM.transform(t["lon"], t["lat"]); m = t["local_half_m"] - max(abs(x - tx), abs(y - ty))
            print(f"  terrain square {name}: " + (f"inside, {m:.0f} m from its nearest edge" if m > 0 else f"outside by {-m:.0f} m"))
    print((p.get("description") or "").strip(), "\n")
    pts = {(c.get("coordinates") or {}).get("lat") for c in cs}
    print(f"{len(cs)} routes, {len(pts)} distinct map point(s) among them" + (" (all the same: the starts must be placed by eye)" if len(pts) == 1 else ""))
    for c in cs:
        L = c.get("length") or {}; ct = c.get("content") or {}; where = (ct.get("location") or "").strip() or (ct.get("description") or "").strip().split(". ")[0]
        print(f"{c.get('leftRightIndex', '?'):>3} {c['name'][:32]:32} {(c.get('grade') or {}).get('yds', '?'):8} {c.get('discipline', '?'):6} {L.get('totalM') or '?':>3} m  {'*' + str(c['stars']) if c.get('stars') else '':5} {where[:150]}")


def cmd_look(args):
    o, a = opts(args, "bearing", "name"); terrain, lat, lon = a[0], float(a[1]), float(a[2]); half = int(a[3]) if len(a) > 3 else 250
    name = o.get("name", "look"); cx, cy = TO_UTM.transform(lon, lat); b = Box(terrain, cx, cy, half)
    m = ndimage.binary_closing(b.slope > 50, iterations=2); lab, n = ndimage.label(m); r0, c0 = b.rc(cx, cy); bands = []
    for k in range(1, n + 1):
        rr, cc = np.nonzero(lab == k)
        if len(rr) < 400: continue
        an = np.radians(b.aspect[rr, cc]); bands.append((float(np.hypot(rr - r0, cc - c0).min()), len(rr), float(np.ptp(b.z[rr, cc])), float(np.degrees(np.arctan2(np.sin(an).mean(), np.cos(an).mean())) % 360), k))
    bands.sort(); print("steep bands (over 50 degrees), nearest the point first:")
    for dist, cells, ht, asp, k in bands[:8]: print(f"  {dist:4.0f} m away: {cells:6d} m2 in plan, {ht:3.0f} m from lowest to highest, faces {asp:3.0f}")
    near = [x for x in bands if x[0] < 40] or bands[:1]; big = max(near, key=lambda x: x[1])
    rr, cc = np.nonzero((lab == big[4]) & (np.hypot(*np.mgrid[0:2 * half, 0:2 * half] - np.array([r0, c0])[:, None, None]) < 80)); an = np.radians(b.aspect[rr, cc])
    asp = float(np.degrees(np.arctan2(np.sin(an).mean(), np.cos(an).mean())) % 360) if len(rr) else big[3]
    bearing = float(o["bearing"]) if "bearing" in o else round((asp + 180) % 360); b.look(bearing)
    print(f"the rock within 80 m of the point faces {asp:.0f}; front view looks along bearing {bearing:.0f}")
    A = b.aerial(); os.makedirs(OUT, exist_ok=True); sc = max(1, round(1000 / (2 * half))); mk = [(cx, cy, "map point", (255, 255, 255))]
    ims = [plan(b, sc, facing_colours(b), mk, legend=True)] + ([plan(b, sc, A * 255, mk)] if A is not None else [])
    side_by_side(ims).save(f"{OUT}/{name}-plan.png")
    crop_rows(front(b, 3 if half <= 200 else 2, A if A is not None else np.ones(b.z.shape + (3,)) * 0.8, labels=[(cx, cy, b.z[r0, c0], "map point")])).save(f"{OUT}/{name}-front.png")
    print(f"wrote {OUT}/{name}-plan.png and {OUT}/{name}-front.png (u = 0 is the map point)")


def foot(b, u, d0=-30.0, run=6, steep=55):
    """First place going into the wall along the view direction, u metres to the right of the point, where the next `run`
    metres are all steeper than `steep`. Returns x, y, elevation, and the height of rock above it up to the first 8 m run
    under 40 degrees."""
    ds = np.arange(d0, d0 + 150, 1.0); pts = [b.xy(u, d) for d in ds]; ok = [b.inside(x, y) for x, y in pts]
    sl = np.array([b.slope[b.rc(x, y)] if k else 0 for (x, y), k in zip(pts, ok)]); zz = np.array([b.z[b.rc(x, y)] if k else np.nan for (x, y), k in zip(pts, ok)])
    for i in range(len(ds) - run):
        if (sl[i:i + run] > steep).all():
            j = i
            while j < len(ds) - 8 and not (sl[j:j + 8] < 40).all(): j += 1
            return pts[i][0], pts[i][1], float(zz[i]), float(zz[j] - zz[i])
    return None


def cmd_starts(args):
    o, a = opts(args, "rrb", "name", "steep"); steep = float(o.get("steep", 55)); terrain, lat, lon, bearing = a[0], float(a[1]), float(a[2]), float(a[3]); name = o.get("name", "look")
    cx, cy = TO_UTM.transform(lon, lat); want = []
    for s in a[4:]:
        n, _, v = s.rpartition("="); u, _, d = v.partition("@"); want.append((n, float(u), float(d) if d else -30.0))
    us = [u for _, u, _ in want]; half = int(max(abs(min(us)), abs(max(us))) + 70); b = Box(terrain, cx, cy, half, bearing)
    by = {c["name"]: c for c in bundle_routes(o["rrb"])[1]} if "rrb" in o else {}; marks = [(cx, cy, "", (255, 255, 255))]; rows = []
    for k, (n, u, d0) in enumerate(sorted(want, key=lambda w: w[1])):
        ft = foot(b, u, d0, steep=steep)
        if ft is None: print(f"  {n}: no steep rock found at u = {u:.0f}"); continue
        x, y, e, ht = ft; ln, la = TO_LL.transform(x, y); c = by.get(n); L = ((c or {}).get("length") or {}).get("totalM")
        if by and c is None: print(f"  {n}: not in the bundle under that name; grade and length left for you")
        pl = [q.get("lengthM") for q in (c or {}).get("pitches") or []]
        r = {"n": n, "g": ((c or {}).get("grade") or {}).get("yds", "?"), "fit": "approx", "pitches": pl if pl and all(pl) else [L or 0], "lat": round(la, 6), "lon": round(ln, 6)}
        rows.append(json.dumps(r, ensure_ascii=False)); marks.append((x, y, str(k + 1), (0, 255, 255)))
        flag = "" if not L else ("   <- rock is much shorter than the route: wrong tier or wrong place?" if ht < 0.6 * L else "")
        print(f"  {k + 1:2d} u {u:5.0f}  foot {e:6.0f} m  steep rock above {ht:3.0f} m  route {L or '?'} m  {n}{flag}")
    print("\nfor the area's \"routes\" in pipeline/canyons/<canyon>.json (add a \"src\" note to each):\n    " + ",\n    ".join(rows))
    os.makedirs(OUT, exist_ok=True); sc = max(2, 1000 // (2 * half)); img = np.stack([b.shade() * 235] * 3, -1)
    for th, col, wgt in ((55, (255, 120, 0), 0.45), (70, (255, 0, 110), 0.55)): st = b.slope > th; img[st] = img[st] * (1 - wgt) + np.array(col) * wgt
    A = b.aerial(); ticks = range(int(np.floor(min(us) / 10)) * 10, int(max(us)) + 11, 10)
    side_by_side([plan(b, sc, img, marks, ticks=ticks)] + ([plan(b, sc, A * 255, marks)] if A is not None else [])).save(f"{OUT}/{name}-starts.png")
    print(f"wrote {OUT}/{name}-starts.png (orange: steeper than 55 degrees, pink: than 70; numbers are the starts, left to right)")


def cmd_show(args):
    import build_walls as B
    w = model.pick(B.CANYONS, [args[0]])[0]; out = args[1] if len(args) > 1 else f"{OUT}/{w['id']}-selected.png"
    d = json.load(open(f"web/walls/{w['canyon_id']}/{w['id']}.json")); B.use_terrain(w["terrain"])
    ax, ay = TO_UTM.transform(d["lon"], d["lat"]); px = ax + np.frombuffer(base64.b64decode(d["px"]), np.float32); py = ay + np.frombuffer(base64.b64decode(d["py"]), np.float32)
    lines = [B.route_line(r) for r in w["routes"] if "lat" in r or "line" in r]; allx = np.concatenate([px] + [L[:, 0] for L in lines]); ally = np.concatenate([py] + [L[:, 1] for L in lines])
    cx, cy = (allx.min() + allx.max()) / 2, (ally.min() + ally.max()) / 2; half = int(max(np.ptp(allx), np.ptp(ally)) / 2 + 60)
    b = Box(w["terrain"], cx, cy, half, (d["aspect"] + 180) % 360); tag = np.zeros(b.z.shape, np.int32); cell = int(d.get("cell", 2))
    for dx in range(cell):
        for dy in range(cell):
            r = (b.y1 - py).astype(int) + dy; c = (px - b.x0).astype(int) + dx; ok = (r >= 0) & (r < 2 * half) & (c >= 0) & (c < 2 * half); tag[r[ok], c[ok]] = 1
    A = b.aerial(); base = (A if A is not None else np.stack([b.shade()] * 3, -1)) * 255; col = np.array([255, 130, 0]); sel = tag > 0
    base[sel] = base[sel] * 0.5 + col * 0.5; order = np.argsort([float((L[0, 0] - cx) * b.rt[0] + (L[0, 1] - cy) * b.rt[1]) for L in lines])
    sc = max(2, 800 // (2 * half)); marks = [(lines[i][0, 0], lines[i][0, 1], str(k + 1), (255, 255, 255)) for k, i in enumerate(order)]
    P = plan(b, sc, base, marks, lines=[(L[:, :2], (0, 255, 255)) for L in lines])
    F = crop_rows(front(b, sc, (A if A is not None else np.ones(b.z.shape + (3,)) * 0.8), tag, lines=[(L, (0, 255, 255)) for L in lines],
                        labels=[(lines[i][0, 0], lines[i][0, 1], lines[i][0, 2], str(k + 1)) for k, i in enumerate(order)]))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True); side_by_side([P, F]).save(out)
    print(f"wrote {out}: {len(px)} points selected, facing {d['aspect']:.0f}; left: plan, north up; right: from in front, looking along {b.bearing:.0f}")
    for k, i in enumerate(order): print(f"  {k + 1:2d} {w['routes'][i]['n']}")


if __name__ == "__main__":
    cmds = dict(routes=cmd_routes, look=cmd_look, starts=cmd_starts, show=cmd_show)
    if len(sys.argv) < 3 or sys.argv[1] not in cmds: raise SystemExit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
