"""Offline render. Arguments: Frames, proof, role cel directory, RailImpact."""
from Sweep import *
from pathlib import Path
from PIL import Image, ImageOps
import math,sys,csv,hashlib
from functools import lru_cache
a,v,role,imp=map(Path,sys.argv[1:5])
home=Path(__file__).resolve().parents[2]
csvpath=home/'角色与动作'/'源件'/'刀位.csv'
vectors={row[0]:list(map(float,row[1:])) for row in list(csv.reader(csvpath.open(encoding='utf8')))[1:]}
station=home/'终点站与界面'/'源件'/'Seventh.png'
bg=Image.open(station).convert('RGB').resize((1600,900),Image.Resampling.LANCZOS)
cels=['JA3','JA2','JJ2','XA3','XA2','XJ2']
deltas=[(126.6,179.4,16,0),(175.5,186.1,19.5,0),(104.8,48.4,14.8,-15.8)]
anchors=[(235,328),(213,328),(228,286),(288,328),(184,328),(194,298)]
def transform(img,reg,origin,fac,theta,dim=(600,370)):
    c,s=cos(theta)/fac,sin(theta)/fac
    x,y=origin
    return img.transform(dim,Image.Transform.AFFINE,(c,s,reg[0]-c*x-s*y,-s,c,reg[1]+s*x-c*y),resample=Image.Resampling.BICUBIC)
def pos(i):
    x,y=anchors[i]
    if i>=3:
        dx,dy,vx,vy=vectors[cels[i]][:4]
    else:dx,dy,vx,vy=deltas[i]
    return (x+dx,y-dy),math.hypot(vx,vy)/(200 if i>=3 else 36),math.atan2(-vy,vx)
@lru_cache(None)
def actor(i):
    im=Image.open(role/('RailCel'+cels[i]+'.png')).convert('RGBA')
    return transform(im,(496,784) if i>=3 else (436,666),anchors[i],1/2.4,0)
@lru_cache(None)
def part(i,f,layer):
    k=keys[i]
    o,factor,theta=pos(i)
    l,t,w,h=bounds[k]
    im=Image.open(a/f'Ink{k}{layer}_{f}.png').convert('RGBA')
    return transform(im,(-1.5*l,-1.5*t),o,factor/1.5,theta)
@lru_cache(None)
def hit(i,f,guard):
    key='Guard' if guard else keys[i]
    sprite=Image.open(imp/'Frames'/f'Rail{key}_{f}.png').convert('RGBA')
    point,fac,angle=pos(i)
    arm=fac*(200 if i>=3 else 36)
    return transform(sprite,(sprite.width/2,sprite.height/2),(point[0]+arm*cos(angle),point[1]+arm*sin(angle)),.76,0)
@lru_cache(None)
def compose(i,f,contact=-1,guard=False,show=('Wake','Edge')):
    b=bg.crop((500,374,1100,744)).convert('RGBA')
    b.alpha_composite(actor(i))
    if f>=0:
        for layer in show:b.alpha_composite(part(i,f,layer))
    if contact>=0:b.alpha_composite(hit(i,contact,guard))
    return b.convert('RGB')
def sheet():
    collage=Image.new('RGB',(1200,1110))
    for j,i in enumerate([0,3,1,4,2,5]):
        collage.paste(compose(i,3),(j%2*600,j//2*370))
    collage.save(v/'同姿.png')
    ImageOps.grayscale(collage).save(v/'灰度.png')
    files=[station,csvpath]+[role/('RailCel'+k+'.png') for k in cels]
    (v/'人物与舞台.sha256').write_text('\n'.join(f.name+' '+hashlib.sha256(f.read_bytes()).hexdigest() for f in files))
if __name__=='__main__':sheet()

