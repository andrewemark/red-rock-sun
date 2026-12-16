"""The configuration: region (Red Rock) -> canyon -> area -> face -> route.

pipeline/region.json            name, `defaults` for face selection, `terrain` (named terrain squares: centre, half-width,
                                the 1 m and the far elevation files) and `canyons` (ids, in the order the site lists them)
pipeline/canyons/<canyon>.json  id, name, `terrain` (which square it lies in; canyons can share one) and `areas`

An area is what climbers call the place. It has `id`, `name`, optionally `rough` (placed quickly, not checked: shown and
labelled "Rough draft"; its routes that are not traced are published as starts only, unless `show_lines`), `starts_only` (not labelled a draft, but routes still published as starts only: a sport crag), `unplaced` (text) and `rrb` (its Red Rock Beta path), its `routes`, and its `faces`.
A face is one stretch of rock facing one way: the thing that is built and has a page. It has either an anchor (`lat`, `lon`
and selection parameters) or `from_routes` (made from the routes it lists), optionally `view`, and `src` (our own record,
never written to the site). An area with one face leaves the face's `id` and `name` out; with several, each face has both
and lists its routes by name in `routes`.
Routes belong to the area: `n` name, `g` grade, and a position: `line` or `lat`/`lon` (in the world) or `u`/`up` (metres
along and up the area's face).

load() returns the region and the canyons; each canyon gets `faces`: one flat dict per face, which is what build_walls.py
builds. A face's `id` is its area's id, plus "-<face id>" when the area has several, and is unique within its canyon.
"""
import json

SKIP_AREA = ("id", "name", "routes", "faces", "rrb")


def faces(canyon, area):
    by = {r["n"]: r for r in area.get("routes", [])}
    fs = area.get("faces") or [{}]
    if len(fs) > 1 and not all(f.get("id") and f.get("name") and "routes" in f for f in fs):
        raise ValueError(f"{canyon['id']}/{area['id']}: with several faces, each needs id, name and routes")
    for f in fs:
        w = {k: v for k, v in area.items() if k not in SKIP_AREA}
        w.update({k: v for k, v in f.items() if k not in ("id", "name", "routes")})
        missing = [n for n in f.get("routes", []) if n not in by]
        if missing: raise ValueError(f"{canyon['id']}/{area['id']}: face lists routes the area does not have: {missing}")
        w.update(id=area["id"] + ("-" + f["id"] if f.get("id") else ""), name=area["name"] + (": " + f["name"] if f.get("name") else ""),
                 routes=[by[n] for n in f["routes"]] if "routes" in f else list(area.get("routes", [])),
                 canyon=canyon["name"], canyon_id=canyon["id"], area=area["id"], terrain=canyon["terrain"])
        yield w


def detailed(wall):
    """A face made the detailed way, read from what its built file has (`<id>.json`): a front view, at least one route
    with a carefully mapped topo line (`fit` "traced" and its line `vl`), and not a rough draft. Pitch marks are not needed: a
    topo may mark no belays (owner, 2026-12-16: "anything with a carefully mapped topo line is!"). Marked `detailed` in index.json and
    the canyon's overview.json, and "Detailed" in the viewer's wall lists."""
    return bool(wall.get("view")) and not wall.get("rough") and any(r.get("fit") == "traced" and r.get("vl") for r in wall.get("routes", []))


def load():
    region = json.load(open("pipeline/region.json")); canyons = []
    for cid in region["canyons"]:
        c = json.load(open(f"pipeline/canyons/{cid}.json"))
        if c["id"] != cid: raise ValueError(f"pipeline/canyons/{cid}.json has id {c['id']}")
        if c["terrain"] not in region["terrain"]: raise ValueError(f"{cid}: no terrain square named {c['terrain']} in region.json")
        c["faces"] = [w for a in c["areas"] for w in faces(c, a)]
        ids = [w["id"] for w in c["faces"]]
        if len(ids) != len(set(ids)): raise ValueError(f"{cid}: face ids are not unique: {sorted(i for i in set(ids) if ids.count(i) > 1)}")
        canyons.append(c)
    return region, canyons


def pick(canyons, names):
    """The faces named on a command line, in configuration order: nothing = all; `<canyon>` = that canyon;
    `<canyon>/<face id>` or a bare `<face id>` = that face (a bare id is looked up in every canyon)."""
    allf = [w for c in canyons for w in c["faces"]]
    if not names: return allf
    cids = {c["id"] for c in canyons}; want = set()
    for nm in names:
        hit = [w for w in allf if nm in (w["canyon_id"], w["canyon_id"] + "/" + w["id"]) or (nm not in cids and nm == w["id"])]
        if not hit and nm not in cids: raise SystemExit(f"no canyon or face called {nm}")
        want.update(id(w) for w in hit)
    return [w for w in allf if id(w) in want]


key = lambda w: w["canyon_id"] + "/" + w["id"]
