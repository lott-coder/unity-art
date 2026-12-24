"""Offline G-pen plates, local coordinates in reference UI pixels, y down.
Usage: python Sweep.py [target/Frames] [proof directory]
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageColor
from math import pi,sin,cos,radians
import random,sys,json
import numpy as np
keys=['JinLight','JinHeavy','JinAir','XiLight','XiHeavy','XiAir']
# Left, top, width, height. Primary registration point is always (0,0).
bounds={'JinLight':(-142,-82,214,164),'JinHeavy':(-260,-124,356,248),'JinAir':(-198,-116,282,230),
        'XiLight':(-20,-111,252,160),'XiHeavy':(-132,-178,374,236),'XiAir':(-110,-278,362,344)}
def exposure(k):
    return [0,1,2,3,4,5,6,7,8] if 'Light' in k else [0,1,2,3,4,6,8,10,12] if 'Heavy' in k else [0,1,2,3,4,5,7,9,10]
def B(p,t):
    u=1-t
    return tuple(u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d for a,b,c,d in zip(*p))
def lerp(p,q,r):return tuple(x+(y-x)*r for x,y in zip(p,q))
def add(p,q):return (p[0]+q[0],p[1]+q[1])
def span(lo,hi,n=50):return [lo+(hi-lo)*i/n for i in range(n+1)]
def plate(k,f):
    xi=k.startswith('Xi')
    heavy=k.endswith('Heavy')
    air=k.endswith('Air')
    light=k.endswith('Light')
    r=random.Random(k)
    l,t,w,h=bounds[k]
    S=6
    wake,edge=[Image.new('RGBA',(w*S,h*S)) for _ in range(2)]
    dw,de=ImageDraw.Draw(wake),ImageDraw.Draw(edge)
    def poly(dst,points,color,alpha=255):
        dst.polygon([(round((x-l)*S),round((y-t)*S)) for x,y in points],fill=(*ImageColor.getrgb(color),alpha))
    def brush(dst,curve,width,color,lo=0,hi=1,bias=.5,opacity=255):
        if hi<=lo:return
        pts=[curve(x) for x in span(lo,hi,36)]
        p1=[];p2=[]
        for j,(x,y) in enumerate(pts):
            a,b=pts[max(0,j-1)],pts[min(j+1,len(pts)-1)]
            dx,dy=b[0]-a[0],b[1]-a[1]
            q=j/(len(pts)-1)
            z=width*(max(0,sin(pi*q))**.64)*(.3+1.4*(q*bias+(1-q)*(1-bias)))/max(.001,(dx*dx+dy*dy)**.5)
            p1.append((x-dy*z,y+dx*z));p2.append((x+dy*z,y-dx*z))
        poly(dst,p1+p2[::-1],color,opacity)
    def dash(dst,p,q,width,color,opacity=255):
        brush(dst,lambda u:lerp(p,q,u),width,color,0,1,.78,opacity)
    def path(pts):return lambda u:B(pts,u)
    ink='#13152c';paper='#fffada'
    width=[.24,.57,.92,1,.73,.44,.22,.10][f]
    power=[.38,.72,1,.94,.73,.49,.28,.12][f]
    if xi:
        black='#0d1634';dark='#133c99';blue='#006cdf';azure='#0bbef2';ice='#87ffff';white='#f0ffff'
        # Tip travels on a long ellipse for the horizontal cut and a rising short scoop for the quick cut.
        if heavy:
            outline=((-103,-92),(-33,-166),(189,-146),(200,0))
            inside=((-103,-92),(-50,-114),(112,12),(200,0))
        elif air:
            outline=((-86,-242),(135,-278),(211,-111),(200,0))
            inside=((-86,-242),(89,-156),(43,-61),(200,0))
        else:
            outline=((31,-47),(124,-103),(176,-51),(200,0))
            inside=((31,-47),(107,-48),(158,5),(200,0))
        lead=[.73,.42,.12,0,.11,.29,.44,.64][f]
        finish=1
        def sheet(u,z):
            q=lead+(finish-lead)*u
            v=lerp(B(outline,q),B(inside,q),z*width)
            return (v[0],v[1]*(.88+.12*power))
        def rib(dst,z0,z1,p,q,col,op=255,noise=0):
            seq=span(p,q,68)
            def row(x,j):
                off=sin(65*x+j)*noise*.32+sin(19*x+j)*noise
                return sheet(x,off+(z0 if j==0 else z1)*(.3+.7*sin(pi*x)**.3))
            poly(dst,[row(x,0) for x in seq]+[row(x,1) for x in seq[::-1]],col,op)
        # A dry, torn back edge; separated banks with windows of clear air.
        rib(dw,-.038,.96,.01,1,black,207,.035)
        rib(dw,.016,.88,.09,1,dark,234,.035)
        rib(dw,.005,.59,.04,.992,blue,255,.024)
        rib(dw,.05,.41,.23,.98,azure,255,.018)
        rib(dw,.091,.26,.38,.985,ice)
        for i in range(21 if heavy or air else 13):
            u=r.uniform(.01,.79)
            z=r.uniform(.22,1)
            length=r.uniform(.045,.24)
            y=r.uniform(.015,.15)
            col=r.choice([black,dark,azure,ice,blue])
            if i%4==0:col=black
            poly(dw,[sheet(u,z),sheet(min(.998,u+length),z-y),sheet(u+length*.28,z+y*.41),sheet(u-.016,z+y)],col,0 if i%3==0 else 235)
        for i in range(9):
            u=.012+i*.055
            z=r.uniform(.53,.95)
            poly(dw,[sheet(u,z),sheet(u+r.uniform(.08,.31),z-.22),sheet(u+.04,z+.18),sheet(u-.035,1.5)],ink,0)
        # Short groups of bristle marks, some cutting through the paint.
        for i in range(52 if heavy or air else 25):
            u=r.uniform(.06,.87);z=r.uniform(-.16,1.21)
            dur=r.uniform(.028,.19)
            col=r.choice([white,blue,azure,black,ice])
            brush(dw,lambda q:sheet(q,z-.21*(q-u)),r.uniform(.24,1.12)*(.55+.45*width),col,u,min(.999,u+dur),.4,0 if i%7==0 else 214)
        # A broken outer line and dark linked hatching, no luminous flare at the point.
        for i in range(8):
            z=-r.uniform(.09,.42)
            q=r.uniform(.025,.62)
            brush(dw,lambda u:sheet(u,z),r.uniform(.45,1.67)*width,ice if i%3 else black,q,min(.98,q+r.uniform(.12,.45)),.72)
        brush(dw,lambda u:sheet(u,.012),2.4*width,white,.24,.995,.78)
        brush(dw,lambda u:sheet(u,.17),1.2*width,white,.055,.61,.52)
        for i in range(16):
            u=.11+i*.024
            dash(dw,sheet(u,.55),sheet(u+.026,.805),.55*width,ink,209)
        # Blade-speed striations connect the broad bank to the advancing edge.
        for i in range(20):
            u=r.uniform(.44,.9)
            reach=r.uniform(.09,.62)
            near=sheet(u,r.uniform(.44,.94))
            dest=(200*(u*.84+.16),4)
            brush(dw,lambda q:lerp(near,dest,q),r.uniform(.4,1.25)*width,r.choice([dark,blue,azure,ice]),0,reach,.15,156)
        for j in range(3):
            p=sheet(.57+j*.1,.22)
            q=sheet(.79+j*.068,.55)
            path0=path((p,q,(188+j,-4),(199,0)))
            brush(dw,path0,(2.1-j*.5)*width,ice if j==2 else azure,.04,1,.47,191)
        # A separate bevel aligned to the actual chord, not the wake.
        def blade(q,off=0):
            return (200*q,31*q*(1-q)+off)
        start=[.15,.19,.11,.13,.28,.45,.63,.79][f]
        end=1
        side=-1
        for shift,weight,col,op in [(0,8,blue,118),(1,5.8,azure,216),(2,3.8,ice,248),(1,2.05,white,255)]:
            brush(de,lambda q:blade(q,side*shift*width),weight*width,col,start,end,.77,op)
        for i in range(7):
            q=r.uniform(.13,.72)
            brush(de,lambda x:blade(x,side*(4+i*1.15)*width),r.uniform(.3,.95)*width,ice if i%2 else white,max(q,start),min(end,q+.25),.63,212)
        if f<5:
            brush(de,lambda x:blade(x,-2*side),.79,white,.72,min(end,1),.77)
    else:
        deep='#6b1423';red='#e92912';hot='#ff6319';gold='#ffbd48';cream='#fff3be'
        # Fist radius 36. Window around knuckles with pressure displaced to either side.
        W=1.0 if heavy else .89 if air else .72
        X=[-16,-8,-2,0,1,0,-3,-6][f]
        def loop(u,off=0):
            theta=radians((-113 if heavy else -105 if air else -84)+(216 if heavy else 197 if air else 166)*u)
            dist=(45 if heavy else 43 if air else 39)+off
            return (X+dist*cos(theta),dist*sin(theta)*(1.27 if heavy else 1.17 if air else 1.04)+sin(theta*3)*3.5)
        # Two billows wrapping back from the glove. Heavy turns into a corkscrew, air is a pair of shears.
        if heavy:
            jets=[((-163,-12),(-118,-19),(-72,-83),(24,-42)),((-211,64),(-106,51),(-34,34),(31,44)),((-162,15),(-110,61),(-37,103),(38,34))]
        elif air:
            jets=[((-143,-36),(-111,-15),(-58,-97),(23,-38)),((-157,79),(-84,83),(-5,37),(27,41)),((-112,33),(-85,45),(-48,36),(-7,49))]
        else:
            jets=[((-121,-16),(-72,-32),(-15,-50),(19,-36)),((-101,53),(-55,28),(-14,46),(26,27))]
        shrink=[.21,.51,.84,1,.89,.71,.49,.30][f]
        for j,pts in enumerate(jets):
            sign=-1 if j==0 else 1
            last=1-max(0,f-3)*.016
            def jet(u,off=0):
                xx,yy=B(pts,u)
                return (X+xx,yy+sign*off*(.46+.54*sin(pi*u)))
            size=W*width*(1.29 if j!=1 else .92)
            for off,bw,col,op in [(1,14,ink,214),(1,12,deep,237),(2,10,red,245),(2,6.9,hot,255),(3,4.5,gold,255),(4,2.0,paper,250)]:
                brush(dw,lambda u:jet(u,off*size),size*bw,col,last*(1-shrink),last,.88,op)
            for i in range(15 if heavy else 9):
                q=r.uniform(.04,.8)
                dur=r.uniform(.07,.41)
                off=r.uniform(-17,23)*W
                z=r.uniform(.42,2.35)
                col=r.choice([hot,red,ink,gold,cream])
                brush(dw,lambda u:jet(u,off),z*width,col,max(last*(1-shrink),q),min(last,q+dur),.89,0 if i%3==0 else 236)
            # Scuff cuts expose streaks of the background.
            for i in range(12):
                q=r.uniform(.19,.76)
                o=r.uniform(-11,13)
                if q>last*(1-shrink) and q+.07<last:
                    poly(dw,[jet(q,o),jet(q+.18,o-3),jet(q+.04,o+2)],ink,0)
        # Loose streaks are dragged back toward the elbow, never projected forward.
        for i in range(20 if heavy else 13):
            rear=r.uniform(38,133 if heavy else 100 if air else 82)
            y=r.choice([-1,1])*r.uniform(30,74 if heavy else 62 if air else 47)
            x=-rear*shrink
            dash(dw,(x,y),(x+r.uniform(9,55)*width,y*.88),r.uniform(.5,1.76)*width,r.choice([ink,red,gold,paper]),224)
        if heavy:
            # A single rolling crest wrapping across the forearm, broken at its back edge.
            roll=path(((-144,53),(-92,80),(-68,20),(-39,-40)))
            for j,col in enumerate([ink,red,hot,gold,cream]):
                brush(dw,roll,(8.2-1.77*j)*width,col,1-shrink,.98,.42)
            brush(dw,path(((-114,58),(-74,63),(-68,12),(-35,-41))),1.7*width,gold,1-shrink,.91,.45)
        if air:
            for i in range(6):
                side=1 if i%2 else -1
                yy=side*(63+i*3.5)
                dash(dw,(-132*shrink,yy*.97),(-9,yy*.69),width*(.9+i*.24),gold if i%2 else red)
        # Pressure front only, deliberately hollow. Break up into curling wedges during recovery.
        for j,(lo,hi) in enumerate([(.014,.415),(.32,.65),(.56,.979)]):
            lo+=max(0,f-3)*.034
            hi-=max(0,f-3)*.022
            for off,bw,col in [(1,9,ink),(1,7.7,red),(3,5.5,hot),(4,3.6,gold),(5,1.7,cream)]:
                brush(de,lambda u:loop(u,off*width),bw*W*width,col,lo,hi,.48 if j==1 else .75 if j==2 else .25)
        for i in range(8 if heavy else 5):
            q=r.uniform(.04,.81)
            o=r.uniform(10,23)*W
            brush(de,lambda u:loop(u,o),r.uniform(.55,1.6)*width,gold if i%2 else ink,q,min(.98,q+r.uniform(.09,.27)),.43)
        for i in range(9):
            u=.098+i*.021
            if f<5:dash(de,loop(u,8),loop(u+.037,1),.6*W,deep)
    images=[]
    for im,gain in [(wake,[.50,.83,.98,.86,.49,.30,.17,.085][f]),(edge,[.52,.83,1,1,.82,.55,.33,.15][f])]:
        im=im.resize((int(w*1.5),int(h*1.5)),Image.Resampling.LANCZOS)
        im.putalpha(im.getchannel('A').point(lambda p:round(p*gain)))
        images.append(im)
    return images
def bake(out,proof):
    out.mkdir(parents=True,exist_ok=True)
    board=Image.new('RGB',(1440,1020),'#222236')
    config=[]
    for i,k in enumerate(keys):
        config.append(dict(key=k,bounds=bounds[k],ticks=exposure(k)))
        for j in range(8):
            w,e=plate(k,j)
            for layer,im in zip(['Wake','Edge'],[w,e]):
                x=np.array(im)[:,:,3]
                if max(x[:,[0,-1]].max(),x[[0,-1],:].max())>10: print('border',k,layer,j)
                im.save(out/f'Ink{k}{layer}_{j}.png')
            if j in (1,2,3,5):
                u=[1,2,3,5].index(j)
                tile=Image.new('RGB',(360,170),'#32344a' if i%2 else '#181826')
                comp=Image.alpha_composite(w,e)
                comp.thumbnail((350,165),Image.Resampling.LANCZOS)
                tile.paste(comp,((360-comp.width)//2,(170-comp.height)//2),comp)
                board.paste(tile,(360*u,170*i))
    board.save(proof/'分解.png')
    (proof/'时序.json').write_text(json.dumps(config,indent=2))
if __name__=='__main__':bake(*map(Path,sys.argv[1:]))




