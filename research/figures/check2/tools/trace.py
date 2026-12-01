import sys, json, math, numpy as np
from PIL import Image, ImageDraw
# args: img cfg.json  ; cfg: x_axis,y_axis (fig_points format), plot [c0,c1,r0,r1], thr, curves {name:{seed:[x,y],W,mode:'track'|'top'|'bottom', mingap}}
img, cfgf, out = sys.argv[1], sys.argv[2], sys.argv[3]
cfg=json.load(open(cfgf))
FR=[125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000,6300,8000]
g=np.array(Image.open(img).convert('L')).astype(int)
c0,c1,r0,r1=cfg['plot']; thr=cfg['thr']
def xmap(f):
    (p1,v1),(p2,v2)=cfg['x_axis']['p1'],cfg['x_axis']['p2']
    return p1+(p2-p1)*(math.log10(f)-math.log10(v1))/(math.log10(v2)-math.log10(v1))
def yval(q):
    (q1,w1),(q2,w2)=cfg['y_axis']['p1'],cfg['y_axis']['p2']; return w1+(w2-w1)*(q-q1)/(q2-q1)
def runs(x):
    d=np.where(g[r0:r1,x]<thr)[0]; R=[]
    for i in d:
        if R and i-R[-1][-1]<=1: R[-1].append(i)
        else: R.append([i])
    return [(r0+np.mean(r),len(r),r0+r[0],r0+r[-1]) for r in R]
res={}; ov=Image.open(img).convert('RGB'); dr=ImageDraw.Draw(ov)
cols=['red','blue','green','magenta']
for k,(name,c) in enumerate(cfg['curves'].items()):
    path={}
    if c.get('mode','track') in('top','bottom'):
        for x in range(c0,c1):
            R=[r for r in runs(x) if r[1]>=c.get('minlen',2) and r[2]>c.get('skip_top',-1)]
            if R:
                hw=c.get('hw',None)
                if hw is None: path[x]=(R[0] if c['mode']=='top' else R[-1])[0]
                else: path[x]=R[0][2]+hw if c['mode']=='top' else R[-1][3]-hw
    else:
        for direction in (1,-1):
            xs,ys=[c['seed'][0]],[c['seed'][1]]; x=c['seed'][0]
            while c0<=x+direction<c1:
                x+=direction
                if len(xs)>=2:
                    n=min(len(xs),c.get('fit',8)); A=np.polyfit(xs[-n:],ys[-n:],1); pred=np.polyval(A,x)
                else: pred=ys[-1]
                R=[r for r in runs(x) if abs(r[0]-pred)<=c['W'] and r[1]>=c.get('minlen',1) and r[1]<=c.get('maxlen',40)]
                if R:
                    y=min(R,key=lambda r:abs(r[0]-pred))[0]; xs.append(x); ys.append(y); path[x]=y
    for x,y in path.items(): dr.point((x,y),fill=cols[k%4])
    pts=[];vals=[]
    for f in FR:
        x=round(xmap(f))
        if not(c0<=x<c1): continue
        near=[path[xx] for xx in range(x-2,x+3) if xx in path]
        gap=min([abs(xx-x) for xx in path] or [999])
        if near: y=float(np.mean(near)); pts.append([x,round(y,1)]); vals.append((f,round(yval(y),1),len(near)))
        else: vals.append((f,None,gap))
    res[name]=pts; print(name,vals)
ov.save(out); json.dump(res,open(out+'.json','w'))
