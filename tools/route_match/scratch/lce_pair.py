"""La Cierta Edad with the owner's first clicked pair (the route's base): at every ground position the pair fixes the aim, so only roll
and zoom are searched. Cost: skyline + printed pitch lengths + the corner along the line. lce_pair.py <x0,y0,x1,y1,step> <out.json> [fov lo,hi]"""
import sys,json,numpy as np
box=[float(v) for v in sys.argv[1].split(',')];out=sys.argv[2];FL,FH=[float(v) for v in (sys.argv[3] if len(sys.argv)>3 else '54,66').split(',')]
sys.argv=['x','0,0,0,0,1','/dev/null'];sys.path.insert(0,'tools/route_match/scratch');import lce_corner as G;S=G.S;K=S.K
PR=json.load(open('pipeline/photos/ib-lce-007.json'))['pairs'];P0=np.array([[q['X'],q['Y'],q['Z']] for q in PR]);px0=np.array([PR[0]['px'],PR[0]['py']])
def aim(x,y,roll,fov):
    p=np.array([x,y,0,0,roll,fov,0,0,1.6]);v=P0[0]-np.array([x,y,K.ground(x,y)+1.6]);p[2]=np.degrees(np.arctan2(v[0],v[1]))%360;p[3]=np.degrees(np.arctan2(v[2],np.hypot(v[0],v[1])))+np.degrees(np.arctan((px0[1]/K.PH-.5)*2*np.tan(np.radians(fov/2))))
    for _ in range(6):
        u=K.project(p,P0[:1])[0][0]-px0;J=np.zeros((2,2))
        for k in(0,1):
            q=p.copy();q[2+k]+=.05;J[:,k]=(K.project(q,P0[:1])[0][0]-px0-u)/.05
        p[2:4]-=np.linalg.solve(J,u)
    return p
def cost(p):
    if not 5<p[3]<65: return None
    sky=np.abs(K.sky_err(p));_,_,t=S.dist(p,S.BEL[1:]);C,D=S.dirs(p,S.BEL[1:]);Q=np.vstack([P0[0],C+D*np.where(t>0,t,9e3)[:,None]]);L=np.linalg.norm(np.diff(Q,axis=0),axis=1)
    ln=np.minimum(np.abs(np.log(np.maximum(L,.1)/S.PUB)),1.5).mean();g=G.groove(p)
    return np.minimum(sky,60).mean()+50*ln-5*np.clip(g[0],-2,3)+.1*abs(g[1]),np.median(sky),np.minimum(sky,60).mean(),ln,g,L,Q,p
if __name__=='__main__':
    R=[]
    for x in np.arange(box[0],box[2]+.1,box[4]):
        for y in np.arange(box[1],box[3]+.1,box[4]):
            if np.hypot(x-P0[0,0],y-P0[0,1])<12 or K.B.slope[int(K.Y0-y),int(x-K.X0)]>55: continue
            b=[r for ro in np.arange(-9,9.1,3) for fo in np.arange(FL,FH+.1,3) if (r:=cost(aim(x,y,ro,fo)))]
            if not b: continue
            b=min(b,key=lambda r:r[0])
            for st in (1.5,.75):
                ro,fo=b[7][4],b[7][5];b=min([b]+[r for a in(-st,0,st) for c in(-st,0,st) if FL<=fo+c<=FH and (r:=cost(aim(x,y,ro+a,fo+c)))],key=lambda r:r[0])
            R.append(b)
    R.sort(key=lambda r:r[0]);print(len(R),'positions')
    for c,m,sk,ln,g,L,Q,p in R[:16]: print('%.1f sky med %.0f mean %.0f len %.2f groove %.1f (%+d)'%(c,m,sk,ln,g[0],g[1]),[round(float(v),1) for v in p[:6]],L.round().astype(int).tolist(),'top',Q[-1].round().astype(int).tolist())
    json.dump({'top':[[float(v) for v in r[7]] for r in R[:16]]},open(out,'w'))
