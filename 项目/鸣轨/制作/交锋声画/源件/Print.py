"""Offline ink plates. python Print.py <Frames> <proofs>"""
import sys, math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageColor
from math import cos,sin,radians,pi
out,review=map(Path,sys.argv[1:])
SS=4
ink='#0b0c20'
white='#ffffee'
def plate(key,f):
    guard=key=='Guard'
    xi=key.startswith('Xi')
    heavy=key.endswith('Heavy')
    air=key.endswith('Air')
    n=320 if guard else 448 if heavy else 384 if air else 256
    c=n/2
    im=Image.new('RGBA',(n*SS,n*SS))
    d=ImageDraw.Draw(im)
    rng=random.Random(key)
    a=radians(60 if air else -13 if xi else -8)
    def polygon(p,col,angle=0):
        d.polygon([(round(SS*(c+x*cos(angle)-y*sin(angle))),round(SS*(c+x*sin(angle)+y*cos(angle)))) for x,y in p],fill=col)
    def shard(x,y,L,W,b,col):
        polygon([(x-L*.6,y),(x+L*.18,y-W),(x+L*.48,y),(x+L*.04,y+W)],col,b)
    def glint(x,y,r,b,col):
        polygon([(x+cos(i*math.pi/4)*r*(.16 if i%2 else .63 if i%4 else 1),y+sin(i*math.pi/4)*r*(.16 if i%2 else .63 if i%4 else 1)) for i in range(8)],col,b)
    if guard:
        # Concentric pressure fronts, short recoil on the incoming side.
        for k in range(2):
            L=[79,110,131,139,142,148][f]-(16*k)
            dx=[0,-1,-4,-12,-19,-24][f]-24*k
            w=[12,16,12,8,5,2][f]*(1-.68*k)
            for sign in [-1,1]:
                for layer,col in enumerate([ink,'#267474','#47f9ba','#f3fff1']):
                    def point(t,o):
                        return (dx+L*(.38*t*t-.09*t*sign)+o,sign*t*L)
                    ts=[(i/32)*(1-max(f-2,0)*.14)+max(f-2,0)*.14 for i in range(33)]
                    pts=[point(t,(1-t*t)*(w*(1-layer*.23)+2-layer*.6)) for t in ts]
                    pts+=[point(t,-(1-t*t)*(w*(1-layer*.14)+3-layer*2.5)) for t in reversed(ts)]
                    polygon(pts,col)
        if f<=2:
            for color,size in [(ink,41),('#b3ff94',36),(white,26)]:
                glint(-3,0,size*(1-f*.28),-.09,color)
        for i in range(17):
            b=radians(rng.choice([-1,1])*rng.uniform(113,172))
            x=rng.uniform(21,65)+f*13
            L=rng.uniform(12,55)*(1-.14*f)
            w=rng.uniform(1,3)*(1-.13*f)
            shard(x,0,L,w+1,b,ink)
            shard(x,0,L*.86,w,b,white if i%2 else '#8bffad')
    elif xi:
        # A directional ink stroke follows the leading edge, then splits past the contact.
        r=n*.481
        a=radians(51.34 if air else 0 if heavy else -16)
        base,mid,bright='#112285','#049ded','#51fffa'
        def path(z):
            return -r*(.135 if heavy else .089)*z*z
        for k in range(3 if heavy else 2):
            for j,color in enumerate((ink,base,mid,bright,white)):
                lo=[-.98,-1,-.89,.037,.32,.62][f]+k*.082+j*.012
                hi=[.83,1,1,.99,1,1][f]-k*.069-j*.013
                if hi<=lo:continue
                def curve(q,side):
                    z=lo+(hi-lo)*q
                    offset=(0,-1,1)[k]*r*(.19 if heavy else .16)*((1-q)**1.12)
                    w=r*(.104 if heavy else .084)*[.82,1,.76,.53,.34,.18][f]*(1-.176*j)*(1 if k==0 else .29)
                    taper=sin(pi*q)**.72
                    return (r*z,path(z)+offset+side*w*taper*(1.32-q))
                poly=[curve(i/40,-1) for i in range(41)]+[curve(i/40,1) for i in reversed(range(41))]
                polygon(poly,color,a)
        # Small opposing break, with a short compression flash.
        for i,b in enumerate([-68,109,37,-133,146,82]):
            angle=a+radians(b)
            L=r*[.52,.49,.36,.38,.39,.28][i]*[.8,1,1.09,1.18,1.29,1.42][f]
            inner=[-.03,0,.09,.39,.62,.88][f]*L
            for j,color in enumerate([ink,base,bright,white]):
                w=(.057*r if i<2 else .037*r)*(1-.17*f)*(1-j*.25)
                polygon([(inner,0),(.74*inner+.26*L,-w),(L*(1-j*.045),0),(.67*inner+.33*L,w)],color,angle)
        for i in range(33 if heavy else 21):
            angle=a+radians(rng.choice([-48,-23,-11,15,29,46])+rng.uniform(-7,8))
            x=r*(rng.uniform(.12,.59)+.071*f)
            L=r*rng.uniform(.06,.27)*(1-.15*f)
            W=rng.uniform(1,4)*(1-.126*f)
            shard(x,0,L,W+1.4,angle,ink)
            shard(x,0,L*.91,W,angle,bright if i%3 else white)
        if f<3:
            glint(0,0,r*[.43,.34,.14][f],a-.16,bright)
            glint(0,0,r*[.36,.28,.11][f],a-.16,white)
            glint(0,0,r*[.34,.31,.1][f],a+.59,white)
    else:
        base,mid,bright=('#1536ad','#00bce9','#86fff9') if xi else ('#ae0626','#ff4610','#ffcb29')
        r=n*.452
        # Split blades, pressure sickle and ink gaps
        if (heavy or air) and f<5:
            for sign in [1,-1]:
                for k in range(2 if xi else 1):
                    length=r*(.58+.083*f)*(1-k*.16)
                    for j,col in enumerate([ink,base,mid,bright,white]):
                        t0=(f*.15+.03*j)
                        ts=[t0+(1-t0)*i/30 for i in range(31)]
                        def edge(t,width):
                            return (length*(.23-.64*t*t+.14*sign)+width*(1-t*t)*(1-f*.17),sign*t*length*.82)
                        polygon([edge(t,13-j*1.6) for t in ts]+[edge(t,-11+j*4) for t in reversed(ts)],col,a)
        blades=[(0,.96,1.15),(174,.74,.58),(53,.56,.65),(-65,.58,.5),(126,.43,.44),(-123,.6,.57),(24,.65,.36),(-31,.82,.54)]
        if not xi: blades += [(85,.36,.46),(-97,.49,.33),(-153,.61,.45),(150,.35,.39)]
        for i,(angle,q,h) in enumerate(blades):
            b=a+radians(angle)
            lng=r*q*[.68,1,1.04,1.08,1.10,1.12][f]
            w=r*.105*h*[.78,1,.7,.49,.24,.09][f]
            start=[-.06,-.04,.04,.25,.53,.81][f]*lng
            for j,col in enumerate((ink,base,mid,bright,white)):
                if f>=3 and j in (1,3):continue
                p=start+j*.013*lng
                l=lng*(1-j*.062)
                if p>=l:continue
                w1=(w+3)*(1-j*.21)
                def pt(t,z):return (p+t*(l-p),z*w1)
                if xi:
                    poly=[pt(0,0),pt(.19,-1),pt(.82,-.36),pt(1,0),pt(.53,.51),pt(.63,.14),pt(.13,.86)]
                else:
                    poly=[pt(0,.06),pt(.11,-.84),pt(.36,-.54),pt(.26,-1.08),pt(.7,-.24),pt(.54,-.58),pt(1,0),pt(.44,.57),pt(.56,.14),pt(.22,.97)]
                polygon(poly,col,b)
            if i<3 and xi and f<4:
                shard(lng*.56,-w-4,lng*.63,1.8,b,ink)
                shard(lng*.62,-w-4,lng*.54,1,b,bright)
        if (air or heavy) and f<5:
            for i in range(10):
                b=a+radians(rng.uniform(-7,7) if not air else rng.uniform(2,15))
                y=r*rng.uniform(.09,.31)*(-1 if i%2 else 1)
                x=r*(rng.uniform(-.6,-.34)+.26*f)
                L=r*(rng.uniform(.23,.59)-.05*f)
                W=(2.9 if i%4 else 4.5)*(1-.16*f)
                shard(x,y,L,W,b,ink)
                shard(x,y,L*.85,W*.55,b,mid if i%3 else bright)
        # Ragged ejected chips in banks with velocity variation
        for i in range(55 if heavy else 38 if air else 22):
            b=a+radians(rng.choice([-29,7,44,-61,155,202,95])+rng.uniform(-22,22))
            speed=rng.uniform(.29,.71)
            x=r*(speed+.056*f)
            L=r*rng.uniform(.032,.28)*[.5,1,.86,.72,.43,.18][f]
            w=rng.uniform(.65,4)*(1-.14*f)
            if i%8==0:glint(x,0,w*4,b,ink);glint(x,0,w*3,b,bright)
            else:
                shard(x,0,L,w+1.35,b,ink)
                if i%3:shard(x,0,L*.93,w,b,mid if i%2 else bright)
                if i%4==0:shard(x*.98,w+3,L*.75,.69,b,white)
        if f<3:
            z=r*[.39,.31,.13][f]
            glint(0,0,z,a+.32,bright)
            glint(0,0,z*.88,a+.32,white)
            glint(0,0,z*1.4,a,white)
            glint(0,0,z*.62,a+1,white)
    sz=round(n*(1 if guard else .91 if heavy else .96 if air else 1)/2)*2
    m=im.resize((sz,sz),Image.Resampling.LANCZOS)
    im=Image.new("RGBA",(n,n))
    im.paste(m,((n-sz)//2,)*2)
    if f>=3:im.putalpha(im.getchannel('A').point(lambda p: round(p*[.94,.74,.46][f-3])))
    return im
keys=['JinLight','XiLight','JinHeavy','XiHeavy','JinAir','XiAir','Guard']
board=Image.new('RGB',(6*231,len(keys)*231),'#3a3b50')
for row,key in enumerate(keys):
    for f in range(6):
        im=plate(key,f)
        im.save(out/f'Rail{key}_{f}.png')
        sz=im.width//2
        tile=Image.new('RGB',(231,231),'#acaab1' if row%2 else '#373443')
        m=im.resize((sz,sz),Image.Resampling.LANCZOS)
        tile.paste(m,((231-sz)//2,)*2,m)
        board.paste(tile,(231*f,231*row))
board.save(review/'六帧.png')






