"""Column scan for single-curve Won 2014 figures: prints dark runs per 1/3-octave column, and a tracked pick."""
import sys, math
from PIL import Image
F=[20,25,31.5,40,50,63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000,6300,8000,10000,12500,16000,20000]
def runs(px,x,y0,y1,thr=100):
    out=[];s=None
    for y in range(y0,y1):
        d=px[x,y]<thr
        if d and s is None: s=y
        if not d and s is not None: out.append((s,y-1)); s=None
    return out
def go(f,p1,p2,L,R,T,B):
    im=Image.open(f).convert('L'); px=im.load(); prev=None; picks=[]
    for fr in F:
        x=round(p1[0]+(math.log10(fr)-math.log10(p1[1]))*(p2[0]-p1[0])/(math.log10(p2[1])-math.log10(p1[1])))
        if x<=L+2: x=L+4
        if x>=R-2: continue
        rs=[r for r in runs(px,x,T+3,B-3) if r[1]-r[0]>=2]
        if not rs: print(fr,x,'none'); continue
        c=[(a+b)/2 for a,b in rs]
        y=min(c,key=lambda v:abs(v-prev)) if prev is not None else c[0]
        prev=y; picks.append([x,y]); print(fr,x,rs,'->',y)
    print('PICKS',picks)
if __name__=='__main__':
    a=sys.argv; go(a[1],(float(a[2]),float(a[3])),(float(a[4]),float(a[5])),*[int(v) for v in a[6:10]])
