"""How far off is a registration where it was not fitted? Run from the repo root:
  python tools/route_match/holdout.py <photo> <id> [--terrain pine-creek] [--no-skyline]
Prints, for the camera saved in pipeline/photos/<id>.json: the error of the pairs used and of the pairs ticked "hold out"
on the picking page; then leave-one-out: the camera is solved again without each pair in turn and that pair's error is
measured (pixels, and metres on the rock at its distance). The saved camera is not changed. About 20 s per pair."""
import sys, json, copy, numpy as np
a = sys.argv[1:]; sys.argv = ["pick"] + a; sys.path.insert(0, "tools/route_match"); import pick as K
d = json.load(open(K.OUT)); pairs = d["pairs"]; K.S.update(cam=d["p"], pairs=pairs); K.redraw = lambda: None; K.save = lambda: None
e = K.errors(d["p"]); print(f"saved camera: used {e['rms_px']:.1f} px / {e['rms_m']:.1f} m" + (f"; held out ({e['held']}) {e['held_px']:.1f} px / {e['held_m']:.1f} m" if e["held"] else "") + (f"; skyline {e['sky_px']:.0f} px" if e["sky_px"] is not None else ""))
for i, q in enumerate(pairs): print(f"  pair {i + 1} at {q['Z']:.0f} m: {e['px'][i]:.0f} px / {e['m'][i]:.1f} m" + ("  (held out)" if q.get("hold") else ""))
res = []
for i in range(len(pairs)):
    if pairs[i].get("hold"): continue
    K.S["cam"] = list(d["p"]); K.S["pairs"] = [dict(q, hold=True) if j == i else q for j, q in enumerate(pairs)]; K.solve(); r = K.S["err"]; res.append(r["m"][i])
    print(f"  without pair {i + 1}: it lands {r['px'][i]:.0f} px / {r['m'][i]:.1f} m off", flush=True)
res = np.array(res); print(f"leave-one-out: {np.sqrt((res ** 2).mean()):.1f} m root mean square, median {np.median(res):.1f} m, worst {res.max():.1f} m over {len(res)} pairs")
