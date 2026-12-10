"""overlay.py <photo> <id> <out.jpg> x,y,yaw,pitch,roll,vfov[,cx,cy,h] [x0,y0,x1,y1 crop] : lidar edges (cyan) over the photo, and the lidar beside it, same framing"""
import sys, io, numpy as np
a = sys.argv[1:]; out = a[2]; cam = [float(v) for v in a[3].split(",")]; crop = [int(v) for v in a[4].split(",")] if len(a) > 4 else None
sys.argv = ["pick", a[0], a[1]]; sys.path.insert(0, "tools/route_match"); import pick as K
from PIL import Image
K.EDGE_MIN = 60.0
p = cam + [0, 0, 1.6][len(cam) - 6:] if len(cam) < 9 else cam
K.S["cam"] = p; K.S["pairs"] = []; K.redraw()
ed = Image.open(io.BytesIO(K.S["edges"])).resize(K.IM.size); ov = K.IM.copy(); ov.paste(ed, (0, 0), ed)
m = Image.open(io.BytesIO(K.S["match"])).resize(K.IM.size)
if crop: ov = ov.crop(crop); m = m.crop(crop); ph = K.IM.crop(crop)
else: ph = K.IM
o = Image.new("RGB", (ov.width * 3, ov.height)); o.paste(ph, (0, 0)); o.paste(ov, (ov.width, 0)); o.paste(m, (2 * ov.width, 0)); o.save(out, quality=90)
