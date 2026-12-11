"""Scratch, 2026-12-11 (docs/tasks/rainbow-wall-original-route.md): cast The Original Route from each camera given
(x,y,yaw,pitch,roll,fov ...), and print its length, foot and top heights, slipped points, pitch lengths against the
published ones and control.py's corner check. It overwrites `p` in pipeline/photos/rw-004.json: put it back after.
Run from the repo root: .venv/bin/python tools/route_match/scratch/rw004_score_cameras.py 635497,3997321,219.9,48.0,1.7,32.9 ..."""
import json, subprocess, sys, re, numpy as np
P4 = "data/photos/trip-reports/juniper/rainbow-wall/004_overlay-rainbow-wall-1.jpg"; f = "pipeline/photos/rw-004.json"
cams = [[float(v) for v in c.split(",")] for c in sys.argv[1:]]; pub = {0: 43, 1: 24, 2: 21, (3, 4): 40, 5: 21, 9: 21, 10: 18, 11: 24, 12: 27}
for c in cams:
    d = json.load(open(f)); d["p"] = c[:6] + [0, 0, 1.6]; json.dump(d, open(f, "w"), indent=1)
    o = subprocess.run([".venv/bin/python", "tools/route_match/cast.py", P4, "rw-004"], capture_output=True, text=True).stdout
    m = re.search(r"The Original Route: (\d+) points, (\d+) m.*foot \[([\d., ]+)\], top \[([\d., ]+)\].*?(\d+) slipped", o); pt = re.search(r"pitches \(m\): \[([\d, ]+)\]", o)
    if not m or not pt: print(c[:2], "cast failed"); continue
    pl = [int(v) for v in pt.group(1).split(",")]; foot = m.group(3).split(","); top = m.group(4).split(",")
    if len(pl) < 13: print(f"{c[0]:.0f},{c[1]:.0f} pitch {c[3]:.1f}: only {len(pl)} pitches, {m.group(5)} slipped, foot z {foot[2]}, top z {top[2]}"); continue
    err = [abs((pl[k] if isinstance(k, int) else pl[k[0]] + pl[k[1]]) - v) / v for k, v in pub.items()]
    k = subprocess.run([".venv/bin/python", "tools/route_match/control.py", P4, "rw-004", "The Original Route", "--from", "1", "--to", "6"], capture_output=True, text=True).stdout; kc = re.search(r"corner: (.*)", k)
    print(f"{c[0]:.0f},{c[1]:.0f} pitch {c[3]:.1f}: {m.group(2)} m, foot z {foot[2].strip()}, top z {top[2].strip()}, {m.group(5)} slipped, pitches {pl}, mean error vs published {100 * np.mean(err):.0f} %, corner: {kc.group(1)[:70] if kc else '?'}", flush=True)
