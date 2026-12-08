"""List candidate walls under an OpenBeta area (e.g. a canyon) with route counts and map points,
printed as stubs to copy into an area of pipeline/canyons/<canyon>.json (id and name on the area; lat, lon and src on its face). OpenBeta data is CC0. Note: OpenBeta usually gives every route on a wall
the wall's single coordinate, so it is good for wall anchors, not for route positions.

  python pipeline/openbeta_areas.py "Pine Creek Canyon" [min_routes] [parent, e.g. "Red Rocks"]
"""
import sys, json, re, urllib.request
name, min_routes = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5
parent = sys.argv[3] if len(sys.argv) > 3 else None   # several areas can share a name
sub = "area_name metadata{lat lng} climbs{name}"
q = "{ areas(filter:{area_name:{match:%s}}) { area_name pathTokens children { %s children { %s children { %s } } } } }" % (json.dumps(name), sub, sub, sub)
req = urllib.request.Request("https://api.openbeta.io", json.dumps({"query": q}).encode(), {"Content-Type": "application/json", "User-Agent": "redrock-sun/0.1 (+https://openbeta.io)"})
data = json.load(urllib.request.urlopen(req, timeout=60))["data"]["areas"]
rows = []
def walk(a, path):
    if a.get("climbs") and a.get("metadata"):
        rows.append((len(a["climbs"]), path + [a["area_name"]], a["metadata"]))
    for c in a.get("children") or []: walk(c, path + [a["area_name"]])
for a in data:
    if parent and parent not in a["pathTokens"]: continue
    print("#", " > ".join(a["pathTokens"]), file=sys.stderr); walk(a, [])
for k, path, m in sorted(rows, key=lambda r: -r[0]):
    if k < min_routes: continue
    wid = re.sub(r"[^a-z0-9]+", "-", path[-1].lower()).strip("-")
    print(json.dumps({"id": wid, "name": path[-1], "lat": m["lat"], "lon": m["lng"], "src": "OpenBeta area point", "_routes": k}) + ",")
