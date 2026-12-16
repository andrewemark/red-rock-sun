"""La Cierta Edad's final camera: pairs, skyline, printed pitch lengths and the corner in one cost, at every position of a grid.
The skyline counts up to 200 px, so the far towers at the left hold the standpoint; --wp weights the pairs. lce_final.py <x0,y0,x1,y1,step> <out.json> <fov lo,hi> [--no-len] [--no-corner]"""
import sys,json,numpy as np
from scipy import optimize
A=sys.argv;WP=float(A[A.index('--wp')+1]) if '--wp' in A else 1.0;box=[float(v) for v in A[1].split(',')];out=A[2];FL,FH=[float(v) for v in A[3].split(',')];NL='--no-len' in A;NC='--no-corner' in A
sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch');import lce_corner as G;S=G.S;K=S.K
PR=[q for q in json.load(open('pipeline/photos/ib-lce-007.json'))['pairs'] if not q.get('hold')];P=np.array([[q['X'],q['Y'],q['Z']] for q in PR]);px=np.array([[q['px'],q['py']] for q in PR]);R=[]
def parts(p):
    uv,zc=K.project(p,P);e=np.where(zc>1,np.hypot(*(uv-px).T),999.);sk=np.abs(K.sky_err(p));_,ln,L,Q=S.terms(p);g=G.groove(p)
    return np.minimum(e,120).mean()*WP+np.minimum(sk,200).mean()+(0 if NL else 25*ln)-(0 if NC else 3*np.clip(g[0],-2,3)),e,sk,ln,g,L,Q
for x in np.arange(box[0],box[2]+.1,box[4]):
    for y in np.arange(box[1],box[3]+.1,box[4]):
        v=P.mean(0)-np.array([x,y,K.ground(x,y)+1.6]);b=np.array([x,y,np.degrees(np.arctan2(v[0],v[1]))%360,np.degrees(np.arctan2(v[2],np.hypot(v[0],v[1]))),0,48,0,0,1.6])
        def mk(q): p=b.copy();p[2:6]=q;return p
        r=optimize.least_squares(lambda q:(K.project(mk(q),P)[0]-px).ravel(),b[2:6],bounds=([-720,0,-14,FL],[720,80,14,FH]),x_scale=[2,2,1,3],max_nfev=60)
        q=r.x;r=optimize.minimize(lambda q:parts(mk(q))[0] if FL<=q[3]<=FH else 1e3,q,method='Nelder-Mead',options=dict(maxfev=220,initial_simplex=q+np.array([[0]*4,[1.5,0,0,0],[0,1.5,0,0],[0,0,1.5,0],[0,0,0,1.5 if q[3]<FH-2 else -1.5]])))
        p=mk(r.x);R.append((r.fun,p)+parts(p)[1:])
R.sort(key=lambda r:r[0])
for c,p,e,sk,ln,g,L,Q in R[:10]: print('%.1f pairs %s sky med %.0f mean %.0f len %.2f groove %.1f(%+d)'%(c,e.round().astype(int).tolist(),np.median(sk),np.minimum(sk,60).mean(),ln,g[0],g[1]),[round(float(v),1) for v in p[:6]],L.round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
json.dump({'top':[[float(v) for v in r[1]] for r in R[:6]]},open(out,'w'))
for r in R[:2]:
    e=K.sky_err(r[1]);print('skyline error across the photo, left to right:',e.round().astype(int).tolist())
