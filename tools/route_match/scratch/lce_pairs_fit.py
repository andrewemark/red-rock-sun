"""La Cierta Edad: fit aim, roll and zoom to the owner's pairs at every ground position, for several subsets and weights, and print each
pair's miss (px), the skyline, the pitch lengths and the corner. lce_pairs_fit.py <x0,y0,x1,y1,step> <out.json> <weights w1,w2,..> [fov lo,hi] [sky weight]"""
import sys,json,numpy as np
from scipy import optimize
box=[float(v) for v in sys.argv[1].split(',')];out=sys.argv[2];w=np.array([float(v) for v in sys.argv[3].split(',')]);FL,FH=[float(v) for v in (sys.argv[4] if len(sys.argv)>4 else '54,66').split(',')];WS=float(sys.argv[5]) if len(sys.argv)>5 else 0.0
sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch');import lce_corner as G;S=G.S;K=S.K
PR=json.load(open('pipeline/photos/ib-lce-007.json'))['pairs'];P=np.array([[q['X'],q['Y'],q['Z']] for q in PR]);px=np.array([[q['px'],q['py']] for q in PR]);use=w>0;R=[]
for x in np.arange(box[0],box[2]+.1,box[4]):
    for y in np.arange(box[1],box[3]+.1,box[4]):
        if K.B.slope[int(K.Y0-y),int(x-K.X0)]>60: continue
        v=np.average(P,axis=0,weights=w)-np.array([x,y,K.ground(x,y)+1.6]);p0=np.array([x,y,np.degrees(np.arctan2(v[0],v[1]))%360,np.degrees(np.arctan2(v[2],np.hypot(v[0],v[1]))),0,(FL+FH)/2,0,0,1.6])
        def mk(q): p=p0.copy();p[2:6]=q;return p
        def res(q):
            uv,zc=K.project(mk(q),P);r=np.where(zc[:,None]>1,uv-px,3000.)*w[:,None];r=r[use].ravel()
            return np.append(r,q[2]*1.5)            # a weak pull to a level camera
        r=optimize.least_squares(res,p0[2:6],bounds=([-720,-30,-14,FL],[720,80,14,FH]),x_scale=[2,2,1,3],max_nfev=80);p=mk(r.x);e=np.hypot(*(K.project(p,P)[0]-px).T)
        sk=np.abs(K.sky_err(p));rms=float(np.sqrt(((e*w)[use]**2).mean()));_,ln,L,Q=S.terms(p)
        R.append((rms+WS*np.minimum(sk,60).mean(),rms,float(np.median(sk)),e,ln,L,Q,p))
R.sort(key=lambda r:r[0]);print(len(R),'positions, weights',w.tolist())
for c,rm,sk,e,ln,L,Q,p in R[:12]:
    g=G.groove(p);print('rms %.0f sky %.0f pairs %s len %.2f groove %.1f(%+d)'%(rm,sk,e.round().astype(int).tolist(),ln,g[0],g[1]),[round(float(v),1) for v in p[:6]],L.round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
json.dump({'top':[[float(v) for v in r[7]] for r in R[:12]]},open(out,'w'))
