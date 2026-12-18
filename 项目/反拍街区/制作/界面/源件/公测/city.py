"""Draw Public Tour plates offline into the isolated UI/Art folder."""
from PIL import Image, ImageDraw
import math,random,sys
from pathlib import Path
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
C,L,P,A,K,W='#43f6e2','#ddff29','#ff92dd','#ffb74f','#080c1c','#fff3dd'
def new(w,h): return Image.new('RGBA',(w,h))
def save(im,n): im.save(out/(n+'.png'),optimize=True)
def ln(d,p,c,w): d.line(p,fill=c,width=w,joint='curve')
def ring(d,x,y,r,c,w=3): d.ellipse((x-r,y-r,x+r,y+r),outline=c,width=w)
def poly(d,x,y,r,n,a,c,edge=None):
    d.polygon([(x+r*math.cos(a+t*math.tau/n),y+r*math.sin(a+t*math.tau/n)) for t in range(n)],fill=c,outline=edge,width=4 if edge else 1)
def board(n,c,w,h,f=False):
    im=new(w,h);d=ImageDraw.Draw(im)
    q=[(3,h*.14),(w*.17,8),(w*.91,3),(w-4,h*.11),(w*.96,h*.90),(w*.56,h-4),(19,h*.97)]
    if f:q=[(w-x,y) for x,y in q]
    mask=Image.new('L',(w,h));ImageDraw.Draw(mask).polygon(q,fill=255)
    fr=Image.new('RGBA',(w,h),'#151c32');dr=ImageDraw.Draw(fr)
    if n!='TourBoard':
        dr.polygon([(0,h*.68),(w,h*.24),(w,h*.73),(0,h*.98)],fill=c)
        dr.polygon([(0,h*.77),(w,h*.34),(w,h*.5),(0,h*.89)],fill='#25304b')
    for y in range(11,h,13):
        for x in range(11,w,13):
            r=1+int((x+y)/(w+h)*3);dr.ellipse((x,y,x+r*2,y+r*2), fill='#0f1527')
    im.paste(fr,(0,0),mask);ln(d,q+[q[0]],c,5 if n!='TourBoard' else 3);save(im,n)
board('TourBoard','#476791',512,256);board('TourAcid',L,658,686);board('TourPeach',P,658,686,True)
board('TourWingTide',C,360,136,True);board('TourWingSky',A,360,136)

def city():
    w,h=1728,640; im=Image.new('RGBA',(w,h),'#0e172b');d=ImageDraw.Draw(im);random.seed(63)
    p=[(0,544),(205,515),(360,568),(505,502),(670,514),(805,475),(1010,490),(1124,422),(1321,445),(1470,386),(1728,397),(1728,h),(0,h)]
    d.polygon(p,fill='#14334b');ln(d,p[:11],'#27718a',3)
    for x in range(-72,w+100,72):ln(d,[(x,0),(x+114,h)],'#24344b',2)
    for y in range(20,h,43):ln(d,[(0,y),(w,y-9)],'#203249',2)
    for x in range(16,w-40,48):
        for y in range(20,448,39):
            xx=x+int(y*.17)+random.randrange(0,12)
            if random.random()<.84:d.rounded_rectangle((xx,y,xx+random.randint(11,32),y+random.randint(7,23)),radius=3,fill=random.choice(['#19263c','#19263c','#26344d','#212b45']))
    for x,y in [(142,208),(1061,155),(1632,268)]:
        for r in [38,74,109,156,202]:ring(d,x,y,r,'#244258',2)
    for i in range(6):ln(d,[(x,594-17*i+10*math.sin(x*.013+i*.82)+8*math.cos(x*.028)) for x in range(710,1728,9)],'#1d4661',2)
    d.rectangle((1,1,w-2,h-2),outline='#557a9f',width=3);save(im,'TourCity')

def glyph(d,k,c):
    paths=[[(23,59),(33,43),(43,72),(53,33),(63,80),(76,47),(88,58)],[(24,79),(34,55),(49,70),(54,33),(65,70),(87,49)],[(31,77),(31,34),(80,34),(80,77),(31,77),(31,56),(80,56)],[(24,77),(24,51),(43,37),(54,50),(70,37),(88,51),(88,77),(24,77)],[(56,28),(56,82),(38,82),(74,82)],[(23,58),(37,47),(50,54),(64,45),(78,54),(90,47)],[(22,64),(38,42),(55,42),(72,60),(89,60)],[(29,52),(43,32),(70,32),(82,51),(82,73),(28,73),(29,52)],[(26,59),(40,40),(56,58),(70,40),(84,58),(84,79),(26,79),(26,59)],[(30,32),(81,32),(81,80),(30,80),(30,32),(81,80)],[(22,64),(38,42),(55,42),(72,60),(89,60),(75,45),(85,28)],[(26,31),(49,55),(87,55),(73,43),(87,55),(73,68),(87,55),(49,55),(26,81)],[(30,83),(54,26),(82,83),(30,83),(74,63),(38,63)]]
    ln(d,paths[k],c,7)
    if k in (4,12):
        for r in [16,27]:d.arc((56-r,39-r,56+r,39+r),209,331,fill=c,width=5)
    if k in (5,6):ln(d,[(25,75),(39,64),(52,71),(67,62),(85,70)],c,5)

city()
cols=[C,L,C,P,'#ff746d',C,A,C,C,A,A,W,L]
for k,c in enumerate(cols):
    im=new(112,112);d=ImageDraw.Draw(im);poly(d,56,56,55,6,math.pi/6,K,c);ring(d,56,56,44,'#3b516e',2);glyph(d,k,c);save(im,f'TourPin{k:02}')
for k in range(12):
    c=L if k<2 else P if k<8 else C
    im=new(336,336);d=ImageDraw.Draw(im);d.ellipse((6,6,330,330),fill=K,outline=c,width=6)
    for r in (145,138,132,124,115,105,94,87):ring(d,168,168,r,'#36415d',2)
    for a in range(36):
        z=(k*11+a*13)%36;d.arc((12+a%5,12+a%5,324-a%5,324-a%5),z*10,z*10+5,fill=c,width=4)
    poly(d,168,168,80,6,math.pi/6,'#1d233c',c)
    stamp=new(112,112);glyph(ImageDraw.Draw(stamp),(k+4)%13,c);im.alpha_composite(stamp.resize((143,143)),(97,97));d=ImageDraw.Draw(im)
    d.ellipse((164,164,172,172),fill=W);save(im,f'Disc{k+10:02}')
for mio in (False,True):
    im=new(448,448);d=ImageDraw.Draw(im);c=P if mio else L
    for r in (192,179,154,133):ring(d,224,224,r,'#495479' if r>174 else c,3)
    for k in range(24):d.arc((8,8,439,439),k*15,k*15+5,fill=c,width=6)
    poly(d,224,224,143,6,math.pi/6,K,c)
    if mio:
        d.polygon([(151,318),(162,333),(192,303),(305,175),(331,123),(315,103),(282,110),(247,160),(157,298),(139,316)],fill=W,outline=A,width=7)
        ln(d,[(155,312),(207,253)],A,13)
        ln(d,[(116,187),(188,171),(196,136)],c,9);ln(d,[(241,310),(272,278),(326,277)],c,8)
    else:
        d.arc((110,103,338,330),180,361,fill=c,width=23)
        d.rounded_rectangle((107,204,158,288),radius=14,fill=c);d.rounded_rectangle((291,204,342,288),radius=14,fill=c)
        ln(d,[(177,231),(200,216),(213,261),(239,203),(250,238),(274,227)],C,7)
    save(im,'TourBat' if mio else 'TourPhones')
if len(sys.argv)>2:
    # Approved player-art UI frames. Preserve a fixed box and the same floor anchor across frames.
    for tag in ('Apai','Mio'):
        src=sorted(Path(sys.argv[2]).glob(f'{tag}_Select_*.png'))
        if len(src)<18: raise ValueError(f'{tag} Select missing')
        entries=[(f,Image.open(f).convert('RGBA')) for f in src]
        bbs=[im.getbbox() for f,im in entries]; top=min(b[1] for b in bbs);bottom=max(b[3] for b in bbs)
        width=max(max(abs(b[0]-480),abs(b[2]-480)) for b in bbs)*2; side=max(width,bottom-top)+34
        y=bottom+17-side
        for f,im in entries:
            crop=im.crop((480-side//2,y,480+(side+1)//2,y+side));save(crop.resize((352,352),Image.Resampling.LANCZOS),'Tour'+tag+f.stem.split('_')[-1])
