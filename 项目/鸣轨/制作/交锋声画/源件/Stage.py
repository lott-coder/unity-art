"""Read-only offline overlay, role sources stay with their authors.
python -B Stage.py <RailImpact> <review> <temp>
"""
from pathlib import Path
import hashlib, sys,subprocess
from PIL import Image,ImageDraw
import imageio_ffmpeg
a,v,tmp=map(Path,sys.argv[1:])
home=Path(__file__).resolve().parents[2]
src=home/'角色与动作'/'源件'
station=home/'终点站与界面'/'源件'/'Seventh.png'
sys.path.insert(0,str(src))
from poses import motion,render,paint
files=[station,src/'ink.py',src/'poses.py']
(v/'同场取样.sha256').write_text('\n'.join(f.name+' '+hashlib.sha256(f.read_bytes()).hexdigest() for f in files),encoding='utf8')
bg=Image.open(station).convert('RGB').resize((1600,900),Image.Resampling.LANCZOS)
picks=[('JinLight',1,192),('XiLight',-1,207),('JinHeavy',1,238),('XiHeavy',-1,310),('Guard',-1,296),('Guard',1,184)]
board=Image.new('RGB',(1360,1140))
def pose(who,name,u):
    states=motion(who)
    if name in states:
        options=states[name][1]
        d=options[max(i for i in options if i<=u)]
    else:d={}
    im=render(paint(who,name,**d)).resize((574,369),Image.Resampling.LANCZOS)
    return im if not who else im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def fx(key,direction,f):
    im=Image.open(a/'Frames'/('Rail'+key+'_'+str(f)+'.png')).convert('RGBA')
    n=round(im.width*.76/2)*2
    im=im.resize((n,n),Image.Resampling.LANCZOS)
    return im if direction==1 else im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
def put(b,im,x,y):
    b.paste(im,(round(x-im.width/2),round(y-im.height/2)),im)
def base(key,direction,reach):
    x=800-reach*direction//2
    target=x+reach*direction
    who=int(direction<0)
    move=key[3:] if key.startswith('Jin') else key[2:] if key.startswith('Xi') else ('Heavy' if who else 'Light')
    at=(7 if who else 5) if move=='Light' else (17 if who else 12)
    b=bg.copy()
    for i,pos in [(1-who,target),(who,x)]:
        img=pose(i,move if i==who else 'Guard' if key=='Guard' else 'Hit',at if i==who else 0)
        b.paste(img,(pos-(348 if i else 225),686-328),img)
    return b,target-direction*47,686-134
for i,(key,direction,reach) in enumerate(picks):
    b,x,y=base(key,direction,reach)
    put(b,fx(key,direction,1),x,y)
    board.paste(b.crop((460,368,1140,748)),(680*(i%2),380*(i//2)))
board.save(v/'接点合景.png')


