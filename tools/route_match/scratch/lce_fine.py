"""Third stage: every position in a box, cost = skyline + lengths (pitch 1 at half weight) + groove on the line + lidar rock edges on photo edges."""
import sys,json,numpy as np,time
box=[float(v) for v in sys.argv[1].split(',')];out=sys.argv[2];sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch')
import lce_corner as G;S=G.S;K=S.K
from scipy import optimize,ndimage
W8=np.array([.5,1,1,1,1])/4.5
def cost(q,b,full=False):
    if not 58<q[3]<65 or not 5<q[1]<60 or abs(q[2])>9: return 1e3
    p=b.copy();p[2:6]=q;sk,_,L,Q=S.terms(p);ln=(np.minimum(np.abs(np.log(np.maximum(L,.1)/S.PUB)),1.5)*W8).sum()
    gm=G.groove(p);c=sk+50*ln-6*np.clip(gm[0],-2,3)+0.12*abs(gm[1])
    return (c,sk,ln,gm,L,Q,p) if full else c
R=[]
for x in np.arange(box[0],box[2]+.1,box[4]):
    for y in np.arange(box[1],box[3]+.1,box[4]):
        if K.B.slope[int(K.Y0-y),int(x-K.X0)]>50: continue
        b=np.array([x,y,0,0,0,63.3,0,0,1.6]);v=np.array([635300,4000915,1480])-np.array([x,y,K.ground(x,y)]);yw=np.degrees(np.arctan2(v[0],v[1]))%360
        g=sorted((cost([yw+a,pi,ro,63],b),yw+a,pi,ro) for a in range(-21,22,6) for pi in (20,25,30,35,40) for ro in(-4,0,4));best=(1e9,None)
        for c,a,pi,ro in g[:3]:
            q=np.array([a,pi,ro,63]);r=optimize.minimize(cost,q,args=(b,),method='Nelder-Mead',options=dict(maxfev=200,initial_simplex=q+np.array([[0]*4,[4,0,0,0],[0,3,0,0],[0,0,2,0],[0,0,0,-1.5]])))
            if r.fun<best[0]: best=(r.fun,r.x)
        if best[0]<900: R.append(cost(best[1],b,True))
R.sort(key=lambda r:r[0])
for c,sk,ln,gm,L,Q,p in R[:14]: print('%.1f sky %.1f len %.2f groove %.1f (best %+d)'%(c,sk,ln,gm[0],gm[1]),[round(float(v),1) for v in p[:6]],L.round().astype(int).tolist(),'foot',Q[0].round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
json.dump({'top':[[float(v) for v in r[6]] for r in R[:14]]},open(out,'w'))
