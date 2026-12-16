"""Camera search for La Cierta Edad: skyline + the printed pitch lengths between the marked belays + the corner (the route's
line should be a groove in distance: rock nearer on its right than on it)."""
import sys,json,numpy as np,time
from scipy import optimize
P='data/photos/scratch/ib-lce-007-sky.png'
X0,Y0,X1,Y1,ST=[float(v) for v in sys.argv[1].split(',')];OUT=sys.argv[2]
sys.argv=['pick',P,'ib-lce-007','--terrain','icebox'];sys.path.insert(0,'tools/route_match');import pick as K
W,H=K.PW,K.PH
BEL=np.array([(532,975),(590,708),(636,418),(642,288),(522,112),(540,72)],float);PUB=np.array([33.5,30.5,24.4,48.8,24.4])
tr=np.array(json.load(open('pipeline/photos/ib-lce-007.json'))['traces']['La Cierta Edad'],float)
cor=np.array([p for p in tr if 200<=p[1]<=690])          # the corner stretch: P2 to mid P4
def dirs(p,px):
    C,f,rt,up,fl=K.basis(p);u=px[:,0]/H-0.5*K.ASP-p[6];v=0.5+p[7]-px[:,1]/H
    d=f+np.outer(u/fl,rt)+np.outer(v/fl,up);return C,d/np.linalg.norm(d,axis=1)[:,None]
def dist(p,px):
    C,D=dirs(p,px);t=np.full(len(px),np.nan)
    for i,d in enumerate(D):
        h=K.hits(K.z,K.X0,K.Y0,C,d,1500.0);h=np.atleast_1d(np.asarray(h,float)).ravel();t[i]=h[-1] if len(h)>1 else h[0]
    return C,D,t
def terms(p):
    C,D,t=dist(p,BEL);t=np.where(np.isfinite(t)&(t>0),t,9e3);Q=C+D*t[:,None];L=np.linalg.norm(np.diff(Q,axis=0),axis=1)
    ln=np.minimum(np.abs(np.log(np.maximum(L,.1)/PUB)),1.5).mean()
    sk=np.minimum(np.abs(K.sky_err(p)),60).mean();return sk,ln,L,Q
def cost(q,b,full=False):
    if not 61<q[3]<65 or not 5<q[1]<60 or abs(q[2])>9: return 1e3
    p=b.copy();p[2:6]=q;sk,ln,L,Q=terms(p);c=sk+60*ln;return (c,sk,ln,L,Q,p) if full else c
if __name__=='__main__':
    t0=time.time();res=[]
    for x in np.arange(X0,X1+.1,ST):
        for y in np.arange(Y0,Y1+.1,ST):
            if K.B.slope[int(K.Y0-y),int(x-K.X0)]>45: continue
            b=np.array([x,y,0,0,0,63.3,0,0,1.6]);g=[]
            for yaw in range(110,251,7):
                for pi in (18,25,32,39): g.append((cost([yaw,pi,0,63.3],b),yaw,pi))
            g.sort();best=None
            for c,yaw,pi in g[:4]:
                r=optimize.minimize(cost,[yaw,pi,0,63.3],args=(b,),method='Nelder-Mead',options=dict(maxfev=220,initial_simplex=np.array([yaw,pi,0,63.3])+np.array([[0]*4,[5,0,0,0],[0,4,0,0],[0,0,3,0],[0,0,0,1]])))
                if best is None or r.fun<best[0]: best=(r.fun,r.x)
            res.append(cost(best[1],b,True) if best[0]<900 else (1e3,)+(0,)*5)
    res=sorted([r for r in res if r[0]<900],key=lambda r:r[0]);print(len(res),'positions',round(time.time()-t0),'s')
    for c,sk,ln,L,Q,p in res[:14]: print('cost %.1f sky %.1f len %.2f'%(c,sk,ln),'cam',[round(float(v),1) for v in p[:6]],'pitches',L.round().astype(int).tolist(),'foot',Q[0].round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
    json.dump({'top':[[float(v) for v in r[5]] for r in res[:12]]},open(OUT,'w'))
