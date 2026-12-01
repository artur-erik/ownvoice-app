import sys, json, math
from PIL import Image, ImageDraw
f,cf,out=sys.argv[1:4]; x0,y0,x1,y1,s=map(int,sys.argv[4:9]); cfg=json.load(open(cf))
im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im)
(p1,v1),(p2,v2)=cfg['x_axis']['p1'],cfg['x_axis']['p2'];(q1,w1),(q2,w2)=cfg['y_axis']['p1'],cfg['y_axis']['p2']
for fr in [400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000]:
    x=round(p1+(p2-p1)*(math.log10(fr)-math.log10(v1))/(math.log10(v2)-math.log10(v1)))
    d.line([(x,y0),(x,y1)],fill=(255,120,120)); d.text((x+2,y0+2),str(fr),fill=(200,0,0))
for db in range(-6,-46,-2):
    y=q1+(db-w1)*(q2-q1)/(w2-w1); d.line([(x0,y),(x1,y)],fill=(120,170,255)); d.text((x0+2,y-10),str(db),fill=(0,0,200))
im.crop((x0,y0,x1,y1)).resize(((x1-x0)*s,(y1-y0)*s),Image.NEAREST).save(out)
