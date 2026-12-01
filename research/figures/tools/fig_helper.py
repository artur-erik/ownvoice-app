import sys, json, math
from PIL import Image, ImageDraw
def crop(page, box, out):
    im=Image.open(page).convert("RGB"); W,H=im.size
    x0,y0,x1,y1=[float(v) for v in box.split(",")]
    c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); c.save(out)
    g=c.copy(); d=ImageDraw.Draw(g)
    for x in range(0,g.width,25):
        d.line([(x,0),(x,g.height)],fill=(255,150,150) if x%100 else (255,0,0),width=1)
        if x%100==0: d.text((x+2,2),str(x),fill=(255,0,0))
    for y in range(0,g.height,25):
        d.line([(0,y),(g.width,y)],fill=(150,150,255) if y%100 else (0,0,255),width=1)
        if y%100==0: d.text((2,y+2),str(y),fill=(0,0,255))
    g.save(out.replace(".png","_grid.png")); print(out,c.size)
def runs(im,x,y0,y1,thr=110):
    px=im.load(); res=[]; s=None
    for y in range(y0,y1):
        dark=px[x,y]<thr
        if dark and s is None: s=y
        if not dark and s is not None: res.append((s,y-1)); s=None
    if s is not None: res.append((s,y1-1))
    return res
def scan(img,y0,y1,xs,thr=110):
    im=Image.open(img).convert("L")
    for x in xs: print(x, [(a+b)/2 if b-a<3 else f"{a}-{b}" for a,b in runs(im,x,y0,y1,thr)])
def hscan(img,x0,x1,ys,thr=110):
    im=Image.open(img).convert("L").transpose(Image.Transpose.TRANSPOSE)
    for y in ys: print("row",y, [(a+b)/2 if b-a<3 else f"{a}-{b}" for a,b in runs(im,y,x0,x1,thr)])
def xpix(p1,v1,p2,v2,freqs,log=True):
    f=math.log10 if log else (lambda v:v)
    return [round(p1+(f(v)-f(v1))*(p2-p1)/(f(v2)-f(v1))) for v in freqs]
def check(js):
    import pathlib
    cfg=json.loads(pathlib.Path(js).read_text(encoding="utf-8"))
    base=pathlib.Path(js).parent.parent
    im=Image.open(base/cfg["image"].split(" ")[0]).convert("RGB"); d=ImageDraw.Draw(im)
    cols=[(255,0,0),(0,170,0),(0,0,255),(255,0,255),(255,140,0),(0,170,170)]
    for i,(n,pts) in enumerate(cfg["curves"].items()):
        c=cols[i%len(cols)]
        for x,y in pts:
            d.line([(x-5,y-5),(x+5,y+5)],fill=c,width=2); d.line([(x-5,y+5),(x+5,y-5)],fill=c,width=2)
        d.text((5,5+12*i),n,fill=c)
    for ax,k in (("x_axis",0),("y_axis",1)):
        for p in ("p1","p2"):
            q=cfg[ax][p][0]
            if k==0: d.line([(q,im.height-12),(q,im.height)],fill=(0,0,255),width=3)
            else: d.line([(0,q),(12,q)],fill=(0,0,255),width=3)
    out=str(js).replace(".json","_check.png"); im.save(out); print(out)
if __name__=="__main__":
    cmd=sys.argv[1]; a=sys.argv[2:]
    if cmd=="crop": crop(*a)
    elif cmd=="scan": scan(a[0],int(a[1]),int(a[2]),[int(v) for v in a[3].split(",")], int(a[4]) if len(a)>4 else 110)
    elif cmd=="hscan": hscan(a[0],int(a[1]),int(a[2]),[int(v) for v in a[3].split(",")], int(a[4]) if len(a)>4 else 110)
    elif cmd=="check": check(a[0])
def lines(img,box,frac=0.15,thr=160):
    im=Image.open(img).convert("L"); px=im.load(); x0,y0,x1,y1=box
    cols=[(x,sum(px[x,y]<thr for y in range(y0,y1))) for x in range(x0,x1)]
    rows=[(y,sum(px[x,y]<thr for x in range(x0,x1))) for y in range(y0,y1)]
    def peaks(v,n):
        out=[];
        for i,(q,c) in enumerate(v):
            if c>frac*n and (i==0 or c>=v[i-1][1]) and (i==len(v)-1 or c>v[i+1][1]): out.append((q,c))
        return out
    print("cols",peaks(cols,y1-y0)); print("rows",peaks(rows,x1-x0))
if __name__=="__main__" and sys.argv[1]=="lines":
    lines(sys.argv[2],[int(v) for v in sys.argv[3].split(",")],float(sys.argv[4]) if len(sys.argv)>4 else 0.15)
