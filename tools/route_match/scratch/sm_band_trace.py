import numpy as np, json, sys
WAY=[(710.,2100.)] if 'left' in sys.argv else []
OUT='left' if 'left' in sys.argv else 'direct'
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
P="data/photos/trip-reports/pine-creek/red-rocks-2015-2/006_overlay-sour-mash-updated-again-scaled.jpg"
im=Image.open(P).convert("RGB"); a=np.asarray(im).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]
G=g-0.5*(r+b)                                   # greenness; red rock is strongly negative, the see-through band lifts it
bg=ndimage.median_filter(G[::4,::4],size=41); bg=np.kron(bg,np.ones((4,4),np.float32))[:G.shape[0],:G.shape[1]]
m=(G-bg>14)&(g>60); m[:330]=False; m[:, :480]=False; m[:,1450:]=False; m[2420:]=False
txt=((r>200)&(g>200)&(b<120))|((r<60)&(g<60)&(b<60))|((b>150)&(g>150)&(r<120))      # yellow labels, black outlines, cyan arrows
m&=~ndimage.binary_dilation(txt,iterations=3)
m=ndimage.binary_closing(ndimage.binary_opening(m,iterations=2),iterations=9)
lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); big=np.isin(lab,1+np.nonzero(sz>1500)[0]); print('components kept',(sz>1500).sum(),sorted(sz.astype(int))[-8:])
# join the kept pieces along the band: dilate a little for the graph only
S=4; ms=ndimage.binary_dilation(big,iterations=14)[::S,::S]; dt=ndimage.distance_transform_edt(big[::S,::S])+ndimage.distance_transform_edt(ms)*0.15
idx=-np.ones(ms.shape,int); ys,xs=np.nonzero(ms); idx[ys,xs]=np.arange(len(ys)); cost=1.0/(dt[ys,xs]+0.2)**2
R=[];C=[];W=[]
for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
    y2,x2=ys+dy,xs+dx; ok=(y2<ms.shape[0])&(x2>=0)&(x2<ms.shape[1]); j=np.where(ok,idx[np.clip(y2,0,ms.shape[0]-1),np.clip(x2,0,ms.shape[1]-1)],-1); k=j>=0
    R+=list(np.nonzero(k)[0]); C+=list(j[k]); W+=list(((cost[k]+cost[j[k]])/2)*np.hypot(dy,dx))
Gm=coo_matrix((W,(R,C)),shape=(len(ys),len(ys))); 

def node(x,y):
    k=np.argmin((xs*S-x)**2+(ys*S-y)**2); return int(k)
def leg(p,q):
    s_=node(*p); t_=node(*q); d_,pred=dijkstra(Gm,directed=False,indices=s_,return_predecessors=True); path=[t_]
    while path[-1]!=s_ and pred[path[-1]]>=0: path.append(pred[path[-1]])
    return path[::-1]
# belays: red numerals with the magenta mark beside each
red=(r>190)&(g<70)&(b<70); red[:330]=False; red[:, :480]=False; rl,rn=ndimage.label(ndimage.binary_closing(red,iterations=2)); rs=ndimage.sum(red,rl,range(1,rn+1))
mag=(r>130)&(b>130)&(g<0.6*np.minimum(r,b)); ml,mn=ndimage.label(ndimage.binary_dilation(mag,iterations=3)); mc=np.array(ndimage.center_of_mass(mag,ml,range(1,mn+1))); msz=ndimage.sum(mag,ml,range(1,mn+1))
nums=[]
for k in np.nonzero(rs>250)[0]:
    cy,cx=ndimage.center_of_mass(red,rl,k+1); dd=np.hypot(mc[:,0]-cy,mc[:,1]-cx); cand=np.nonzero((dd<110)&(msz>25))[0]
    if len(cand): j=cand[np.argmax(msz[cand]/ (1+dd[cand]/40))]; nums.append((cy,cx,mc[j][1],mc[j][0],int(msz[j]),int(rs[k])))
nums.sort(key=lambda q:-q[0]); print('numerals (bottom to top): numeral x,y -> mark x,y (mark px)'); 
for q in nums: print(' ',round(q[1]),round(q[0]),'->',round(q[2]),round(q[3]),q[4])
b1=np.nonzero((np.hypot(mc[:,1]-920,mc[:,0]-2026)<70)&(msz>15))[0]; b1=mc[b1[np.argmax(msz[b1])]] if len(b1) else np.array([2026.,920.]); print('belay 1 dot',np.round(b1[::-1]))
B=[[float(b1[1]),float(b1[0])]]+[[q[2],q[3]] for q in nums]
lm=ndimage.label(big)[0]; yb,xb=np.nonzero(lm==lm[int(b1[0]),int(b1[1])] if lm[int(b1[0]),int(b1[1])] else big); foot=(float(xb[yb==yb.max()].mean()),float(yb.max()))
anchors=[foot]+WAY+[tuple(q) for q in B]; path=[]
for u,v in zip(anchors[:-1],anchors[1:]): path+=leg(u,v)[:-1]
path.append(node(*anchors[-1])); T=np.c_[xs[path]*S+S/2, ys[path]*S+S/2].astype(float); print('path nodes',len(path),'foot',foot)
T=np.c_[ndimage.uniform_filter1d(T[:,0],7,mode='nearest'),ndimage.uniform_filter1d(T[:,1],7,mode='nearest')][::2]
json.dump({"trace":T.tolist(),"belays":B},open('/private/tmp/claude-501/s/278164140354/scratchpad/sm-auto-'+OUT+'.json','w'))
o=im.copy(); dr=ImageDraw.Draw(o,"RGBA"); 
ov=np.zeros(a.shape[:2]+(4,),np.uint8); ov[big]=(0,255,255,90); o.paste(Image.fromarray(ov),(0,0),Image.fromarray(ov))
dr=ImageDraw.Draw(o); dr.line([tuple(q) for q in T],fill=(255,0,255),width=5)
for q in B: dr.ellipse([q[0]-16,q[1]-16,q[0]+16,q[1]+16],outline=(255,255,0),width=5)
o.crop((560,330,1420,2420)).resize((430,1045)).save('/private/tmp/claude-501/s/278164140354/scratchpad/sm-auto-'+OUT+'.jpg',quality=88)
