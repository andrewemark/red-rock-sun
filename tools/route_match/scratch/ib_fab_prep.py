"""Repaint pale sky as plain blue so the skyline tools read it, and trace the red line row by row."""
from PIL import Image, ImageDraw; import numpy as np, json
from scipy import ndimage
P='data/photos/trip-reports/icebox/red-rocks-2016/005_red-rocks-frigid-air-buttress.jpg'
a=np.asarray(Image.open(P).convert('RGB')).astype(int).copy();H,W=a.shape[:2];r,g,b=a[...,0],a[...,1],a[...,2]
m=(a.min(2)>200)&(b>=r-4)
m=ndimage.binary_opening(m,iterations=1);m=ndimage.binary_dilation(m,iterations=1)&(a.min(2)>190)&(b>=r-8);l,n=ndimage.label(m);ids=set(l[0])-{0};sky=np.isin(l,list(ids))
sky[115:172,446:478]=True          # the pine: not in the bare-earth lidar
sky[172:180,446:478]|=False
top=np.argmin(sky,axis=0)           # first non-sky row per column
sky2=np.zeros_like(sky)
for x in range(W): sky2[:top[x],x]=True
o=a.astype(np.uint8);o[sky2]=(110,160,230);Image.fromarray(o).save('data/photos/scratch/ib-fab-005-sky.png')
red=(r-np.maximum(g,b)>38)&(r>1.45*np.maximum(g,b)); box=np.zeros_like(red);box[82:795,530:625]=True
red=ndimage.binary_closing(red&box,iterations=3);l,n=ndimage.label(red);s=ndimage.sum(red,l,range(1,n+1));red=l==1+np.argmax(s)
ys=[y for y in range(H) if red[y].any()];print('rows',ys[0],ys[-1],'missing',len(range(ys[0],ys[-1]))-len(ys))
pts=[(float(np.median(np.nonzero(red[y])[0])),float(y)) for y in ys]
xs=ndimage.gaussian_filter1d(np.array([p[0] for p in pts]),2);tr=[[round(float(x),1),y] for x,(_,y) in zip(xs,pts)][::-1]
tr=tr[::6]+[tr[-1]]
json.dump({"photo":P,"terrain":"icebox","traces":{"Frigid Air Buttress":tr}},open('pipeline/photos/ib-fab-005.json','w'),indent=1)
im=Image.fromarray(o);d=ImageDraw.Draw(im);d.line([tuple(p) for p in tr],fill=(0,255,255),width=1);im.save('data/photos/scratch/ib-fab-005-check.png');im.crop((480,60,680,460)).resize((800,1600)).save('data/photos/scratch/ib-fab-005-check-top.png');im.crop((480,430,680,830)).resize((800,1600)).save('data/photos/scratch/ib-fab-005-check-bot.png')
