"""How far do a photo's route lines move between equally good cameras? Run from the repo root:
  python tools/route_match/spread.py <photo> <id> <edgefit's out.json | x,y,yaw,pitch,roll,fov,height> ... [--terrain pine-creek]
Casts every trace in pipeline/photos/<id>.json from each camera and prints, per camera, the mean and largest distance of
its line from the average line, and the largest along the line. That spread is the error bar of a camera fitted by edgefit.py."""
import sys, json, numpy as np
photo, pid = sys.argv[1:3]; files = sys.argv[3:]; ter = []
if "--terrain" in files: i = files.index("--terrain"); ter = files[i:i + 2]; files = files[:i] + files[i + 2:]
sys.argv = ["pick.py", photo, pid, "8099", "--no-skyline"] + ter; sys.path.insert(0, "tools/route_match")
import pick as K
d = json.load(open(K.OUT)); cams = []
for f in files:
    if "," in f: v = [float(t) for t in f.split(",")]; cams.append(v[:6] + [0, 0, v[6]])
    else: cams += json.load(open(f))["top"]
for name in [k for k in d["traces"] if not k.endswith("belays")]:
    tr = np.array(d["traces"][name]); L = []
    for p in cams:
        C, f, rt, up, fl = K.basis(p); row = []
        for px, py in tr:
            dd = f * fl + rt * ((px + 0.5) / K.PH - 0.5 * K.ASP - p[6]) + up * (0.5 + p[7] - (py + 0.5) / K.PH); dd /= np.linalg.norm(dd)
            t = K.hits(K.z, K.X0, K.Y0, C + dd * K.NEAR, dd, 5000.0); row.append(C + dd * (t + K.NEAR) if t > 0 else [np.nan] * 3)
        L.append(row)
    L = np.array(L); mean = np.nanmean(L, 0); dev = np.linalg.norm(L - mean, axis=2)
    print(name, "cameras", len(cams), "| per camera: mean / max distance from the average line (m):")
    for i, p in enumerate(cams): print("  cam %d  %.0f,%.0f  mean %.1f  max %.1f  foot %s top %s" % (i, p[0], p[1], np.nanmean(dev[i]), np.nanmax(dev[i]), L[i, 0].round(0), L[i, -1].round(0)))
    print("  along the line (bottom to top), max over cameras:", np.nanmax(dev, 0).round(1)[::4])
