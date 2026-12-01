import sys, json, math, numpy as np
from PIL import Image
f=sys.argv[1]; cfg=json.load(open(sys.argv[2])); g=np.array(Image.open(f).convert('L'))<cfg['thr']
c0,c1,r0,r1=cfg['plot']
FR=[125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000,6300,8000]
(p1,v1),(p2,v2)=cfg['x_axis']['p1'],cfg['x_axis']['p2'];(q1,w1),(q2,w2)=cfg['y_axis']['p1'],cfg['y_axis']['p2']
for fr in FR:
    x=round(p1+(p2-p1)*(math.log10(fr)-math.log10(v1))/(math.log10(v2)-math.log10(v1)))
    if not c0<=x<c1: continue
    out=[]
    for xx in (x-2,x,x+2):
        d=np.where(g[r0:r1,xx])[0]; R=[]
        for i in d:
            if R and i-R[-1][-1]<=1: R[-1].append(i)
            else: R.append([i])
        out.append(' '.join(f"{r0+np.mean(r):.0f}/{len(r)}" for r in R))
    print(fr,x,' | '.join(out))
