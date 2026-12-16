"""Second stage: from each camera of a search, refit with the corner too. Groove score: at each height of the corner stretch, the
pixel offset of the deepest point of the concave corner from the traced line, and how deep it is against the rock either side."""
import sys,json,numpy as np
src,out=sys.argv[1:3];sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch');import lce_search as S;K=S.K
from scipy import optimize
ys=np.arange(230,690,23);lx=np.interp(ys,S.tr[::-1,1],S.tr[::-1,0])
def groove(p,rng=range(-60,61,6)):
    """Corner depth profile: distance along the ray at offsets across the line; returns median depth (m) of line below the chord of +-36 px, and best offset."""
    off=np.array(list(rng));px=np.array([(x+o,y) for x,y in zip(lx,ys) for o in off]);_,_,t=S.dist(p,px);t=np.where(t>0,t,np.nan).reshape(len(ys),-1);i0=len(off)//2;k=6
    g=t[:,k:-k]-0.5*(t[:,:-2*k]+t[:,2*k:]);gm=np.nanmedian(np.clip(g,-8,8),axis=0);o=off[k:-k];return gm[len(gm)//2],o[np.argmax(gm)],gm.max()
def cost(q,b):
    c=S.cost(q,b)
    if c>900: return c
    p=b.copy();p[2:6]=q;g=groove(p)[0];return c-6*np.clip(g,-2,3)
if __name__=='__main__':
    R=[]
    for p0 in json.load(open(src))['top']:
        p0=np.array(p0)
        for dx,dy in((0,0),(6,0),(-6,0),(0,6),(0,-6)):
            b=p0.copy();b[0]+=dx;b[1]+=dy;q=b[2:6]
            r=optimize.minimize(cost,q,args=(b,),method='Nelder-Mead',options=dict(maxfev=160,initial_simplex=q+np.array([[0]*4,[4,0,0,0],[0,3,0,0],[0,0,2,0],[0,0,0,.8]])));p=b.copy();p[2:6]=r.x;R.append((r.fun,p))
    R.sort(key=lambda r:r[0])
    for c,p in R[:16]:
        sk,ln,L,Q=S.terms(p);print('cost %.1f sky %.1f len %.2f groove %.1f m (best %+d px %.1f m)'%((c,sk,ln)+groove(p)),'cam',[round(float(v),1) for v in p[:6]],L.round().astype(int).tolist(),'foot',Q[0].round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
    json.dump({'top':[[float(v) for v in p] for _,p in R[:16]]},open(out,'w'))
