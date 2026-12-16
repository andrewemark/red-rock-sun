"""Lidar from candidate cameras beside the La Cierta Edad topo, the traced line in red: lce_view.py <cameras json> <out.png> <0,1,2>"""
import sys,json,numpy as np
src,out,idx=sys.argv[1],sys.argv[2],[int(v) for v in sys.argv[3].split(',')]
sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch');import lce_search as S;K=S.K
from PIL import Image,ImageDraw
top=json.load(open(src))['top'];w,h=512,682;ims=[Image.open('data/photos/trip-reports/pine-creek/red-rocks-2015-2/007_red-rocks-la-cierta-edad.jpg').convert('RGB').resize((w,h))]
for i in idx:
    p=np.array(top[i]);C,f,rt,up,fl=K.basis(p);t=K.render(K.z,K.X0,K.Y0,C,f,rt,up,fl,p[6],p[7],K.ASP,w,h);ok=np.isfinite(t[...,3])
    r=np.clip((K.Y0-np.where(ok,t[...,1],K.Y0-5)).astype(int),0,K.z.shape[0]-1);c=np.clip((np.where(ok,t[...,0],K.X0+5)-K.X0).astype(int),0,K.z.shape[1]-1)
    n=K.B.nrm[r,c];L=-rt*.6+up*.4-f*.65;L/=np.linalg.norm(L);s=np.clip(n@L,0,1)*215+35;a=np.zeros((h,w,3),np.uint8);a[...]=(80,110,180);a[ok]=s[ok][:,None].repeat(3,1)
    im=Image.fromarray(a);d=ImageDraw.Draw(im);d.line([(x/2,y/2) for x,y in S.tr],fill=(255,0,0),width=1);d.text((4,4),f'{i}: '+','.join(str(round(v)) for v in p[:4]),fill=(255,255,0));ims.append(im)
s=Image.new('RGB',(w*len(ims),h))
for k,im in enumerate(ims): s.paste(im,(k*w,0))
s.save(out)
