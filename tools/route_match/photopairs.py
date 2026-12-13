"""Click pairs between a photo that will not register and a photo of the same rock that is registered, instead of between
the photo and the lidar. For a topo taken from the foot of a wall looking up, where the lidar seen from there is a smooth
lump with nothing to click (Sour Mash on Black Velvet Wall, 2026-12-13: the owner, "it doesn't seem like we're even
close"). Roofs, arches, corners and bushes show in both photos; each click on the registered photo is cast through its
camera onto the lidar, so the pair saved is a pixel of the new photo and a point on the ground, as pick.py saves them.
Run from the repo root:
  python tools/route_match/photopairs.py <photo> <id> <registered photo> <registered id> [port=8018] [--terrain pine-creek]
Open http://localhost:<port>. Left: the photo to place. Right: the registered photo. Click a feature on the left, then the
same feature on the right (either order). Scroll or pinch over a photo to zoom at the pointer, drag to move it, click to mark. Pairs go to pipeline/photos/<id>.json (`pairs`, with
`via`, `bpx`, `bpy`: the registered photo's id and pixel). Then posgrid.py or scratch/pairs_grid.py as after pick.py.
A click on the registered photo that meets no ground (sky) is refused. The pair is only as good as the registered
photo's camera there: say in the route's record which photo the pairs came through.
"""
import sys, os, json, numpy as np
from http.server import BaseHTTPRequestHandler, HTTPServer
a = sys.argv[1:]; PA, IDA, PB, IDB = a[:4]; PORT = int(a[4]) if len(a) > 4 and a[4].isdigit() else 8018
sys.argv = ["pick", PB, IDB] + (["--terrain", a[a.index("--terrain") + 1]] if "--terrain" in a else [])
sys.path.insert(0, "tools/route_match"); import pick as K
CAM = np.array(json.load(open(K.OUT))["p"], float); OUTA = f"pipeline/photos/{IDA}.json"
from PIL import Image
SZA = Image.open(PA).size


def cast(uv):
    C, f, rt, up, fl = K.basis(CAM); d = f * fl + rt * ((uv[0] + 0.5) / K.PH - 0.5 * K.ASP - CAM[6]) + up * (0.5 + CAM[7] - (uv[1] + 0.5) / K.PH); d /= np.linalg.norm(d)
    t = K.hits(K.z, K.X0, K.Y0, C + d * K.NEAR, d, 5000.0); return None if t < 0 else C + d * (t + K.NEAR)


def load():
    d = json.load(open(OUTA)) if os.path.exists(OUTA) else {}
    d.setdefault("photo", PA); d.setdefault("size", list(SZA)); d.setdefault("pairs", []); d.setdefault("traces", {}); return d


PAGE = """<!doctype html><meta charset=utf-8><title>Photo pairs</title><style>
body{margin:0;background:#16130f;color:#eee;font:14px system-ui}#bar{padding:8px;display:flex;gap:14px;align-items:center}
.wrap{display:flex;gap:6px;padding:0 6px}.pane{flex:1;min-width:0}.sc{overflow:auto;height:calc(100vh - 110px);background:#000}
canvas{display:block;cursor:crosshair;image-rendering:auto}button{font:inherit;padding:4px 10px}h3{margin:4px 0;font-size:13px;font-weight:600}</style>
<div id=bar><b>__IDA__</b><span id=n></span><button id=undo>Undo last</button><span style='color:#aaa'>scroll or pinch over a photo to zoom where the pointer is; drag to move; click to mark</span><span id=msg style="color:#f6c177"></span></div>
<div class=wrap><div class=pane><h3>Photo to place <input type=range id=za min=0.15 max=8 step=0.05 value=0.25></h3><div class=sc><canvas id=ca></canvas></div></div>
<div class=pane><h3>Registered photo (__IDB__) <input type=range id=zb min=0.2 max=8 step=0.05 value=0.45></h3><div class=sc><canvas id=cb></canvas></div></div></div>
<script>
const im={a:new Image(),b:new Image()},z={a:.25,b:.45},pend={a:null,b:null};let pairs=[];
im.a.src='/a.jpg';im.b.src='/b.jpg';im.a.onload=im.b.onload=draw;
function draw(){for(const k of['a','b']){const c=document.getElementById('c'+k),i=im[k];if(!i.width)continue;c.width=i.width*z[k];c.height=i.height*z[k];
 const g=c.getContext('2d');g.drawImage(i,0,0,c.width,c.height);g.font='bold 15px system-ui';g.lineWidth=2;
 pairs.forEach((p,n)=>{const x=(k=='a'?p.px:p.bpx)*z[k],y=(k=='a'?p.py:p.bpy)*z[k];g.strokeStyle='#000';g.beginPath();g.arc(x,y,7,0,7);g.stroke();g.strokeStyle='#3f6';g.beginPath();g.arc(x,y,6,0,7);g.moveTo(x-10,y);g.lineTo(x+10,y);g.moveTo(x,y-10);g.lineTo(x,y+10);g.stroke();g.fillStyle='#000';g.fillText(n+1,x+10,y-8);g.fillStyle='#3f6';g.fillText(n+1,x+9,y-9)});
 if(pend[k]){g.strokeStyle='#fc3';g.beginPath();g.arc(pend[k][0]*z[k],pend[k][1]*z[k],7,0,7);g.stroke()}}
 document.getElementById('n').textContent=pairs.length+' pair(s)'}
async function state(){pairs=(await (await fetch('/state')).json()).pairs;draw()}
for(const k of['a','b']){const c=document.getElementById('c'+k),sc=c.parentElement,sl=document.getElementById('z'+k);let drag=null,moved=0;
 function zoomAt(f,cx,cy){const r=sc.getBoundingClientRect(),ix=(sc.scrollLeft+cx-r.left)/z[k],iy=(sc.scrollTop+cy-r.top)/z[k];z[k]=Math.min(8,Math.max(.15,z[k]*f));sl.value=z[k];draw();sc.scrollLeft=ix*z[k]-(cx-r.left);sc.scrollTop=iy*z[k]-(cy-r.top)}
 sl.oninput=e=>{const r=sc.getBoundingClientRect();zoomAt(+e.target.value/z[k],r.left+r.width/2,r.top+r.height/2)};
 sc.addEventListener('wheel',e=>{e.preventDefault();zoomAt(Math.exp(-e.deltaY*(e.ctrlKey?.01:.002)),e.clientX,e.clientY)},{passive:false});
 c.onmousedown=e=>{drag=[e.clientX,e.clientY,sc.scrollLeft,sc.scrollTop];moved=0};
 window.addEventListener('mousemove',e=>{if(!drag)return;const dx=e.clientX-drag[0],dy=e.clientY-drag[1];moved=Math.max(moved,Math.abs(dx)+Math.abs(dy));sc.scrollLeft=drag[2]-dx;sc.scrollTop=drag[3]-dy});
 window.addEventListener('mouseup',()=>{drag=null});
 c.onclick=async e=>{if(moved>5)return;pend[k]=[e.offsetX/z[k],e.offsetY/z[k]];
  if(pend.a&&pend.b){const r=await (await fetch('/pair',{method:'POST',body:JSON.stringify(pend)})).json();document.getElementById('msg').textContent=r.error||'';pend.a=pend.b=null;await state()}else draw()}}
document.getElementById('undo').onclick=async()=>{await fetch('/undo',{method:'POST'});pend.a=pend.b=null;state()};state();
</script>""".replace("__IDA__", IDA).replace("__IDB__", IDB)


class H(BaseHTTPRequestHandler):
    def log_message(s, *k): pass
    def out(s, body, ct="application/json"):
        if not isinstance(body, bytes): body = (body if isinstance(body, str) else json.dumps(body)).encode()
        s.send_response(200); s.send_header("Content-Type", ct); s.send_header("Cache-Control", "no-store"); s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
    def do_GET(s):
        p = s.path.split("?")[0]
        if p == "/a.jpg": s.out(open(PA, "rb").read(), "image/jpeg")
        elif p == "/b.jpg": s.out(open(PB, "rb").read(), "image/jpeg")
        elif p == "/state": s.out({"pairs": [q for q in load()["pairs"] if "bpx" in q]})
        else: s.out(PAGE, "text/html; charset=utf-8")
    def do_POST(s):
        body = s.rfile.read(int(s.headers.get("Content-Length", 0))); d = load()
        if s.path == "/undo":
            if d["pairs"]: d["pairs"].pop(); json.dump(d, open(OUTA, "w"), indent=1)
            return s.out({"ok": 1})
        q = json.loads(body); w = cast(q["b"])
        if w is None: return s.out({"error": "that click on the registered photo is sky: pair not saved"})
        d["pairs"].append({"px": q["a"][0], "py": q["a"][1], "X": float(w[0]), "Y": float(w[1]), "Z": float(w[2]), "via": IDB, "bpx": q["b"][0], "bpy": q["b"][1]})
        json.dump(d, open(OUTA, "w"), indent=1); s.out({"ok": 1})


print(f"photo pairs for {IDA} through {IDB}: http://localhost:{PORT}", flush=True)
HTTPServer(("127.0.0.1", PORT), H).serve_forever()
