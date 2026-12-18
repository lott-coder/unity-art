"""Backbeat Sun Circuit. Offline, authored vectors. Canonical canvas coordinates are centimetres."""
from pathlib import Path
import os,sys,math,io,json,hashlib
here=Path(__file__).resolve().parent
wd=here.parents[1]
sys.path[:0]=[str(wd/p/'源件') for p in ('全城开麦','第五关双首领','零号天井')]
import Live,Gates,Crown
from Live import *
import Ink
from PIL import Image
import resvg_py
home=Path(__file__).resolve().parent
Live.here=Gates.base=home
HOT2='#ff5527';VIO='#af7bff';ICE='#85ecff';SNOW='#dbfffd';CUT='#ff4335';FIRE='#ff7326';VINE='#581536';ROSE='#ff4977';DARK='#20182b';GILT='#ffce48';AMBER='#ff9841';LIME='#ccff31';SEA='#51dbc8'
def smooth(t):
    t=clamp(t);return t*t*(3-2*t)
def kick(t):return math.sin(math.pi*clamp(t))
def burn(t):return 1-smooth((t-.37)/.63)
def jet(s):return ease(clamp(s))
def glow(t):return .42+.58*kick(t)**.58
def marks(n,d):return [round((j+1)*d/n)-round(j*d/n) for j in range(n)]
def points(seq):return 'M'+' L'.join('%.2f %.2f'%x for x in seq)
def vec(t,r,ang,mode=0):
    x,y=polar(ang,r);return x, y
def flare(c=W):
    return path('M-32 0L-7 -5L2 -24L6 -5L35 0L6 4L-1 25L-5 5Z',c,3)+path('M-18 0L-2 -2L1 -14L2 0L14 0L1 2L-1 13L-3 2Z',W)
def shard(a,b=W):
    return path('M-61 -6L-10 -9L-21 -15L21 -1L-18 11L-9 6L-50 9L-36 3L-72 1Z',a,3)+path('M-49 -3L-4 -5L12 -1L-12 3L-32 2L-21 -1Z',b)
def cresc(a,c,w=4):
    return path('M-75 -28Q-18 -65 36 -26L24 -44L75 2L39 -7L42 3L-11 -21L5 -22Q-31 -40 -75 -28Z',a,w)+path('M-61 -31Q-4 -57 40 -17Q5 -37 -28 -33L-16 -37Z',c)
def pulse(t,w,h,c=HOT2):
    z=''
    for i in range(2):
        p=(t+i*.5)%1
        z+=g(ring((w-6)*(.14+.85*jet(p)),(h-5)*(.17+.77*jet(p)),c if i else W,5-3*p),op=1-p)
    return z
def edge(w,h,t,ink=R,axis=0):
    # The footprint stays fixed. Only the ink and spark race through it.
    z=g(rect(-w,-h,2*w,2*h,VINE),op=.48)+g(rect(-w+3,-h+3,2*w-6,2*h-6,ink),op=.16+.25*kick(t))
    for d in [-1,1]:
        z+=g(rect(-w,-h,2*w,7,K)+rect(-w,-h+1,2*w,4,ink)+rect(-w,-h,5,2*h,ink),s=d,sy=d)
        e=kick(t);x=-w+2*w*smooth(t)
        z+=g(path('M-98 0L-20 -4L-41 -7L18 0L-28 4L-16 1Z',W),d*x,d*(h-4),d*min(2,w/90),1,0,.7)
        z+=g(path('M0 0H28L21 8H8V20H0Z',W,2),-d*w,-d*h,d,d)
    return z
def arcband(t,tx,ty,w,h,r,col,sk=0):
    z=orbit_arc(r+sk,104,w,h,6,col,K)+orbit_arc(r+sk+14,59,w*.96,h*.94,2,W,col)
    return g(z,tx,ty)
def slashwave(t,dual=False):
    # Propagating subwoofer diaphragm, leading curling tip and tearing wake.
    amp=jet(t*9);a=5*t*2*pi;z=''
    for j in range(4):
        phase=(t*5+j*.25)%1
        z+=g(oval(0,0,9+16*phase,29*phase,'none',4,R if j%2 else HOT),22-55*phase,0,1,1,-7,1-phase)
    for d in [-1,1]:
        ys=sin(a+1.37*d);part=path('M-57 -9Q-14 -30 21 -16L7 -28Q45 -22 47 0L38 2Q17 -12 -23 1L-11 -7L-44 -1Z',RED,3)
        part+=path('M-38 -9Q-10 -26 27 -10L15 -18Q33 -14 39 -2L17 -9L24 -5L-6 -10Z',HOT)
        z+=g(part,0,-2*d,1,d*(.84+.25*ys),4*ys)
        z+=g(shard(ROSE if dual else HOT,W),-12-8*sin(a+1.2*d),d*(16+6*sin(a+d)),.77,d*.4,-8*d)
    z+=g(oval(0,0,29,29,DARK,5,R),6,0,.91+.07*sin(a),.92+.09*cos(a))
    for i in range(3 if dual else 2):
        deg=i*(120 if dual else 180)+t*1690
        z+=g(arc(0,0,25,deg,99,GILT if dual else HOT,6)+arc(0,0,25,deg+21,59,W,3),6,0)
    z+=g(oval(0,0,13,14,RED,3,W)+line('M-17 0H-8L-4 -9L3 10L7 -1H14',W,4),7,0,.96+.12*sin(a*2),.97+.1*cos(a*2),16*sin(a))
    for j in (0,1):
        u=(5*t+.5*j)%1
        z+=g(arc(0,0,28,-54,120,HOT if j else W,5-2*u),14-27*u,0,1+.28*u,1+.26*u,0,kick(u))
    z+=path('M23 -29Q47 -24 47 0Q46 24 23 30Q52 1 23 -29Z',W,2)
    if dual:z+=g(line('M-43 -17L-33 -8L-41 -3L-21 0L-35 6L-26 13',ICE,4),x=2*sin(a))
    # A curling white rim opens and contracts toward the trailing edge, inside the collision mat.
    for j in range(2):
        v=(t*4.1+.5*j)%1
        z+=g(arc(0,0,32,182+119*v,88,W if not j else GILT,5),9-12*v,-1,.98,1.01,3,kick(v))
    return g(z,s=.57+.43*amp,sy=.78+.16*amp+.12*sin(a))
def wavecrest(t,k):
    # Standalone wake anchored to the actual edge. All streaks peel off toward -X.
    dual=k=='TwinCrest';hot=ROSE if dual else HOT2;c=ICE if dual else GILT
    z='';u=t*4.5;rise=.31+.69*jet(t*10)
    for j in range(3):
        p=(u+j/3)%1
        y=-16-19*kick(p);x=-4-147*jet(.65*p)
        band=arc(0,0,26,103+114*p,139,hot,7-4*p)+arc(0,0,25,117+114*p,84,c,3)
        z+=g(band,x,y,.69+.37*p,.63+.57*p,-27*p,kick(p)*.81)
    for j in range(9):
        p=(t*5.2+j*.27)%1
        x=-12-(93+13*(j%4))*p;y=-19-((j%5)*10+10)*kick(p)+21*p
        z+=g(shard(c if j%3==0 else hot),x,y,.56*kick(p),.28*(1-p),(-19+45*p)*(1-j%2),.84*kick(p))
    for j in range(2 if dual else 1):
        v=(u+.5*j)%1
        # Pointed head breaks over a hollow curl.
        shape=path('M-76 -14Q-21 -27 -5 -48Q-34 -44 -56 -33Q-26 -68 12 -59L0 -70Q47 -58 38 -11L28 -19Q26 -29 13 -28Q-12 -8 -76 -14Z',VINE,4)
        shape+=path('M-66 -14Q-8 -26 1 -50Q-17 -52 -45 -40Q-18 -65 16 -55L8 -64Q38 -52 36 -19Q22 -46 3 -30Q-24 -14 -66 -14Z',hot)
        shape+=path('M-44 -42Q-14 -64 16 -51L10 -58Q31 -49 33 -29Q22 -46 4 -43Q-11 -23 -41 -20Q-13 -29 5 -51Q-17 -53 -44 -42Z',c)
        shape+=line('M-23 -52Q5 -61 23 -44',W,3)
        z+=g(shape,-58*v,6,1,.75+.38*kick(v),-11+36*v,(.4 if dual and j else .85)*kick(v)**.6)
    return g(z,s=rise,sy=rise,op=.90)
def shock(t,w,h,kind):
    # Open fracture front. Stagger debris by radius and maintain a dark perimeter.
    hammer=kind=='Hammer';full=kind in ('ZeroCrash','HelioFlare')
    z=edge(w,h,t,ROSE if full else R)
    count=5 if full else 1;rad=w/count
    for j in range(count):
        xx=(j-(count-1)*.5)*2*rad
        if hammer:xx=w*.06
        p=clamp((t-.048*abs(j-count//2))*1.2)
        fract=jet(p);q=burn(p);yy=0
        u=oval(0,0,rad*.9*fract,h*.8*fract,K,3,RED)
        u+=g(ring(rad*.83*fract,h*.7*fract,W,6),op=q)
        if kind=='AnchorSlam':u+=g(Live.anchor(GILT),0,0,1.6,1.5,25*p,q)
        elif full:u+=g(line('M-47 13L-19 4L-10 -28L5 21L19 -9L41 3',VIO,8),s=1.4,sy=1.3,op=q)
        for d in [-1,1]:
            for m in range(5):
                v=clamp((p-m*.027)*1.32)
                if not v:continue
                r=jet(v);ang=-75+37*m
                a,b=polar(ang,1);x=a*r*rad*.92;y=b*r*h*.89
                shape='M0 0L%.2f %.2fL%.2f %.2fL%.2f %.2f'%(x*.61,y*.3,x*.35,y*.5,x,y)
                u+=g(line(shape,RED,9)+line(shape,W,3.5),s=d,sy=1,op=.32+.65*q)
                u+=g(shard(HOT if m%2 else RED),d*x,y-12*kick(v),d*(.27+.4*kick(v)),.37+.35*kick(v),d*ang+207*v,burn(v))
            u+=g(orbit_arc(165+63*p,138,rad*.86*fract+1,h*.78*fract+2,10,HOT,K),s=d,sy=d,op=q)
        u+=g(flare(GILT),0,0,1.5*(1-.65*p),1.35*(1-p),32*p,q)
        z+=g(u,xx,yy)
    return z
def rail(t,w,h,kind):
    # Racing speaker slugs for DROP, opposed glass ribbons for PRISM.
    prism=kind.startswith('Prism');second=kind=='Second'
    z=edge(w,h,t,ROSE if prism else R)
    p=.03+.97*smooth(t);q=burn(t)
    for d in [-1,1]:
        for j in range(11):
            x=-w+2*w*((j+.5)/11);u=clamp(t*1.42-.35*(j/11 if not prism else abs(x/w)))
            y=(.17+.61*sin(pi*u))*h
            if prism:
                z+=g(path('M-84 8L36 -25L82 2L-10 31Z',VINE,4)+path('M-76 8L34 -19L11 3L38 6L-10 23Z',ROSE)+path('M-55 7L11 0L-13 13Z',W),x,d*y*.52,d*w/824,d*(.27+.68*kick(u)),0,.8)
            else:
                for i in range(4):
                    a=sin(8*t+1.12*i+j*.92)**2
                    z+=g(rect(-6,0,12,h*(.22+.64*a),HOT if i%2 else RED)+rect(-6,h*(.22+.64*a)-4,12,4,W),x+(i-1.5)*22,0,w/700,d,0,.69)
                if second:z+=g(path('M-10 -14H-1L-6 13H-15ZM6 -14H15L10 13H1Z',W,3),x,0,1,1,op=.94)
        hpos=(-w+2*w*p) if not prism else w*p
        z+=g(shard(W,ROSE if prism else GILT),d*hpos,d*h*.16,d*w/170,1.36,0,.85)
        z+=g(flare(W),d*hpos,d*h*.14,d*1.8,1.21,24*d,q)
    return z
def stab(t,w,h,k):
    z=edge(w,h,t,R)
    p=jet(t*2.7);q=burn(t);a=2*pi*t
    for j in range(2 if k!='ZeroReturn' else 3):
        d=j-1 if k=='ZeroReturn' else j-.5
        z+=g(shard(HOT if j%2 else ROSE,W),w*(.28+.27*cos(a*2+j)),d*h*.53,w/63,.74+.32*sin(a+j),-3+6*j,.94)
    if k!='Rush':
        for j in (-1,1):
            z+=g(path('M-86 -3L-31 -14L-51 -9L25 -11L66 -2L-10 6L8 0Z',VIO if k=='ZeroReturn' else ROSE,3)+line('M-71 -3L16 -8L54 -3',W,2),11*cos(13*t),j*(24+4*sin(14*t)),1,j)
    for j in range(5):
        u=(t*3+j*.2)%1
        z+=g(line('M-16 -26L7 -4L-16 19',K,10)+line('M-16 -26L7 -4L-16 19',W if j%2 else HOT,5),w*(1-2*u),0,1,h*.032,0,1-u)
    return z
def chain(t,w,h,k):
    z=edge(w,h,t)
    for i in range(12):
        x=-w+2*w*((i+.5)/12);a=sin(i*.95-t*9)*11*(1-t)
        z+=g(path('M-23 -10L13 -7L29 0L9 10L-19 10L-8 2Z',HOT,3)+line('M-12 -6L15 0L-7 7',W,3),x,a,.74,.81,5*sin(i+t),.6+.24*sin(i-t*4))
    return z+g(shard(GILT),w*(2*jet(t*1.8)-1),0,1.74,1,0,burn(t))
def rope(t,k):
    if k=='HookLine':
        z='';p=t*2*pi
        for j in range(17):
            x=-210+26*j
            y=3.1*sin(j*.53-p*2)*sin(j*pi/16)
            z+=g(ring(16,5,K,7)+ring(16,5,SV if j%2 else HOT,4)+line('M-9 -4H8',W,2),x,y,1,.78+.21*sin(p*2+j),9*cos(j*.53-p*2))
        return z+g(flare(W),-205+410*t,0,.57,.37)
    head=Live.props(t,'HookHead')
    z=g(arc(0,7,43,-115+121*t,92,HOT,5)+arc(0,7,47,-125+121*t,57,W,2),x=-11,op=.77)
    return g(z+head,0,0,1+.18*kick(t),1-.09*kick(t),-19+31*smooth(t)+6*sin(4*pi*t))
def pillar(t,k):
    # Full dangerous width visible from tick zero. Core traverses the rails and breaks on landing.
    twin=k=='TwinBeam';mute=k=='MuteBeam';prism=k=='PrismBeam'
    c=ROSE if prism else VIO if mute else GILT if twin else HOT
    sub=VIO if prism else ROSE if mute else RED
    w=134 if prism else 80
    z=g(rect(-w,-738,w*2,738,RED),op=.12+.12*kick(t))
    for d in [-1,1]:
        z+=g(path('M-6 -740L5 -737L10 -143L4 -171L6 -2H-8L-3 -597L-8 -520Z',sub,3)+rect(-2,-738,4,734,W),d*(w-11),0,d,1,op=.96-.52*t)
        for j in range(5):
            u=(j*.2+t*.85)%1
            z+=g(shard(c,W),d*(w-21),-735+730*u,.58+.49*u,.62,89+6*d,.79)
    # A thin leader touches the ground on the first live tick. The wider blade follows it.
    for s in ([-1,1] if twin or prism else [0]):
        lead=path('M-8 -737L8 -737L3 -462L12 -491L4 -158L10 -202L2 -1H-3L-8 -295L-4 -257Z',c,3)
        lead+=line('M0 -738L-2 -374L4 -389L0 -7',W,4)
        z+=g(lead,s*w*.26,0,1-.57*t,1,0,.84*burn(t))
    z+=g(flare(c),0,-13,1.74*(1-t),1.25,0,.93*burn(1.84*t))
    p=clamp((t/.54)**1.53);q=1-smooth((t-.45)/.55)
    for d in ([-1,1] if twin or prism else [0]):
        end=-705+682*p
        px=d*(w*.26)
        pen=path('M1 -490L17 -150L28 -183L21 -56L28 -68L4 2L-19 -43L-13 -31L-22 -184L-9 -149Z',sub,4)+path('M1 -402L9 -89L17 -126L3 -8L-11 -73L-5 -58Z',W)
        z+=g(pen,px,end,(1.01+.54*kick(p))*q,1,-3*d,q)
        z+=g(flare(c),px,end,1.1+.66*kick(p),1.2,45*d,q)
    if mute:
        for j in range(4):
            v=(.86*t+j*.25)%1
            z+=g(ring(49+18*v,16,ROSE,7)+ring(49+18*v,16,W,2),0,-710+664*v)
        z+=g(ring(39,39,W,4)+line('M-27 26L27 -27',K,13)+line('M-27 26L27 -27',ROSE,7),0,-506+348*jet(t),op=.81)
    if prism:
        for j in range(4):
            u=(t*.88+.21*j)%1
            z+=g(path('M-96 -32L0 -5L96 -32L0 32Z',VIO,4)+path('M-90 -26L0 0L88 -24L1 12Z',W),0,-705+u*676,1,.77,op=.84)
    r=clamp((t-.26)/.74)
    for d in [-1,1]:
        for i in range(4):
            u=clamp(r*1.33-.11*i)
            z+=g(shard(c,W),d*(w-17)*jet(u)*(.37+.19*i),-8-(64+41*i)*kick(u),.39+.6*kick(u),.73,(-82+14*i)*d,kick(u))
    return z+g(oval(0,-10,w-6,11,RED,3,K)+oval(0,-10,(w-5)*(.36+.52*kick(t)),6,W),op=.9)
def floorpoint(t,w,h,key):
    z=edge(w,h,t,ROSE if 'Prism' in key else R)
    z+=pulse(t,w,h)
    for j in range(5):
        z+=arcband(t,0,0,w*.78,h*.8,310*t+j*72,W if j%2 else HOT)
    return z+g(flare(W),0,0,1.19*glow(t),1.04*glow(t),45*t,.91)


def surge(t):
    z=Gates.surge_roll(t,True)
    for j in range(6):
        y=-149+j*59
        u=(t*4.3+j*.23)%1
        z+=g(Gates.curl(HOT2,W),17-51*u,y+11*sin(t*26+j),.69*glow(u),.68*glow(u),15+131*u,.95*kick(u))
        z+=g(spray(6,827+j,u,[GILT,W,HOT2],69,.32,142,223,scale=1.23),22,y,op=burn(u))
    return z
def ringpulse(t):
    z=Live.lock(t,'FireZeroRing')
    p=jet(t*.95);q=burn(t)
    for i in range(5):
        z+=arcband(t,0,0,12+235*p,7+36*p,72*i+97*t,W if i%2 else ROSE)
    for d in [-1,1]:
        z+=g(flare(ROSE),d*233*p,0,1.07,.79,-9*d,q)
    return z
def glass(t,k):
    # Two moving edges on top of an always present collision floor, never a trailing red rectangle.
    col=k=='PrismColumn'
    w,h=(135,171) if col else (810,46)
    z=Gates.zone(t,'Fire'+k)
    for d in [-1,1]:
        x=(2*smooth(t)-1)*w;y=(2*smooth(t)-1)*h
        if col:
            z+=g(path('M-131 -14L-72 -4L-56 -26L-6 -6L7 -16L60 -9L128 -18L92 8L13 17L-83 9Z',VIO,5)+path('M-95 -4L-51 -10L0 5L103 -9L17 10Z',W),0,d*y,d,d,op=.92)
        else:
            z+=g(shard(ROSE,W),x*d,d*13,4*d,1.06,op=.85)
            z+=g(flare(W),x*d,0,1.24,1.35,36*t)
    return z
def downpour(t,k):
    if k=='SurgeSpout':
        z=Gates.lift(t,k)
        for j in range(5):
            u=clamp(1.22*t-.045*j);p=jet(u)
            ink=path('M-48 4Q-17 -95 -40 -163L-22 -123L-1 -405L12 -237L27 -270L27 -71L36 -106L51 -2Z',RED,5)
            ink+=path('M-26 -3L-5 -113L-6 -255L19 -60L28 -85L19 -5Z',GILT)
            z+=g(ink,-204+j*102,-1,.8,p*(1-.39*smooth(u)),0,.42*burn(u))
            z+=g(spray(13,214+j,u,[W,GILT,RED],92,.62,190,345,gravity=70,scale=1.66),-204+j*102,-344*p,op=burn(u))
        return g(z,0,0,1,.32+.68*jet(t*2.2),op=.96-.43*smooth(t))
    if k=='ZeroCurtain':
        # A sharp, opaque crest. Retain at least 1.09 m of negative space above the near safe lane.
        z=Crown.curtain(t)
        for j in range(12):
            u=clamp(1.38*t-j*.029)
            z+=g(shard(ROSE,W),-740+j*134,-394+230*jet(u),1.05,1.38,90,kick(u))
        return g(g(z,y=395),0,-395,1,.25+.75*jet(t*2.1),0,.92*burn(t)+.08)
    return pillar(t,k)
def oldfloor(t,k):
    key=k[4:]
    if key in ('Wave','TwinWave'):return slashwave(t,key=='TwinWave')
    if key=='ZeroRing':return ringpulse(t)
    if key=='SurgeRoll':return surge(t)
    if key=='SurgeFlood':return Gates.flood(t,True)+g(rail(t,285,171,key),op=.47)
    if key in ('PrismRow','PrismColumn'):return glass(t,key)
    if key=='ZeroMute':
        z=Crown.mute(t,True)
        for i in range(2):
            p=smooth(t+.06*i)
            z+=g(shard(VIO,W),(2*p-1)*806*(-1)**i,32*(-1)**i,(-1)**i*4,1.31,0,.92)
        return z
    if key=='ZeroCrash':return Crown.ground(t,True)+g(shock(t,810,171,key),op=.53)
    w,h=old[key][:2];w/=2;h/=2
    if key in ('Hammer','Quake','AnchorSlam'):return shock(t,w,h,key)
    if key in ('Track','Second'):return rail(t,w,h,key)
    if key in ('Rush','ZeroRush','ZeroReturn'):return stab(t,w,h,key)
    if key in ('Hook','AnchorHook'):return chain(t,w,h,key)
    return floorpoint(t,w,h,key)

def wheelparts(t,big,turn=False):
    # Direction is controlled by the sprite flip. The fore edge always faces +X.
    r=143 if big else 49
    glow1=GILT if big else HOT2
    # Preserve distinct silhouettes at 60 fps. A highlighted single blade makes angular direction unambiguous.
    twist=(t*662 if big else ((t-.43*sin(2*pi*t)/(2*pi))*540 if not turn else 74*math.sin(t*pi)))
    z=oval(0,0,r-4,r-4,DARK,7,K)+ring(r-6,r-6,HOT2,7)
    z+=oval(0,0,r*.65,r*.65,VINE,6,RED)
    n=9 if big else 4
    for j in range(n):
        ang=360*j/n+twist
        if big:
            spoke=path('M-6 -19L-7 -89L-25 -106L-16 -114L6 -107L20 -67L8 -78L14 -34Z',FIRE,5)
            spoke+=path('M1 -16L2 -93L8 -84L8 -39Z',GILT)
            spoke+=path('M-26 -105L-1 -138L56 -126L37 -125L60 -111L18 -106L8 -97Z',GILT,6)
            spoke+=path('M-9 -118L1 -132L36 -125L7 -123Z',W)
            spoke+=g(dots(5,3,K,5),8,-115,a=8)
        else:
            spoke=path('M-8 -13Q-27 -30 -10 -48Q21 -55 41 -24Q19 -38 4 -24L13 -24L0 -11Z',SV,4)
            spoke+=path('M-7 -44Q13 -49 31 -33Q3 -45 -11 -21L-7 -32L-18 -26Z',W)
            spoke+=path('M-6 -10L-2 -26L17 -28L9 -23L22 -21L6 -12Z',HOT2,2)
        if j==0:
            if big:spoke+=path('M-22 -106L-1 -136L50 -126L17 -114L5 -119Z',W)+line('M-6 -78L-5 -98L5 -106',W,4)
            else:spoke+=path('M-12 -40Q12 -53 34 -28Q14 -40 0 -27Z',GILT,2)
        z+=g(spoke,a=ang)
    if big:
        z+=ring(86,86,VINE,4)+ring(78,78,GILT,4)
        z+=g(oval(0,0,67,67,RED,6,K)+oval(0,0,48,48,K,4,GILT)+oval(15,-4,36,36,VINE),a=twist*.77)
        z+=path('M-43 -9L-4 -17L5 -33L9 -14L43 -9L21 6L27 23L-2 12L-29 25L-21 6Z',GILT,4)+line('M-33 -6L6 1L30 -7',W,4)
    else:
        z+=oval(0,0,19,19,DARK,3,HOT)+oval(0,0,12,12,W,3,RED)+oval(0,0,5,5,K)
    for d in [-1,1]:
        z+=arc(0,0,r+1,twist+90*d,103,W,4)
        z+=arc(0,0,r+6,twist+109*d,54,glow1,3)
    if turn:
        z+=g(arc(0,0,69,21+80*t,206,HOT,7)+g(arrow(W),-48,-53,a=210),op=.95)
        z+=g(flare(GILT),36,-38,kick(t),kick(t),27)
    return z
def wheels(t,k):
    big=k=='HelioWheel';turn=k=='SkipTurn';r=143 if big else 49
    u=t*6 if big else t*3.2;pos=sin(pi*u);boost=1 if big else .78+.22*kick(t);z=''
    for j in range(5):
        q=(u+j*.2)%1
        yy=(-1)**j*(.41+.43*sin(j*u+.69))*r
        z+=g(shard(HOT if j%2 else GILT),-(r*(.72+1.03*q)),yy,(-.23-1.65*q)*(1.51 if big else .8),.71 if big else .43,5*pos,kick(q)*(.42 if turn else .79))
    for j in range(4):
        v=(u*.88+j*.25)%1
        z+=g(spray(8,861+j,v,[GILT,W,HOT],r*1.52,.47,172,238,gravity=5,scale=1.4 if big else .84),-r*.31,r*.89,op=kick(v))
    if not turn:
        for j in range(3):
            v=(t*(5 if big else 3.4)+j/3)%1
            z+=g(shard(GILT if j%2 else HOT2),-r*(.36+.92*v),r*(.93-.15*j-.26*kick(v)),(1.88 if big else .7)*kick(v),.45 if big else .27,8+11*j,.78*kick(v))
        if big:
            z+=g(arc(0,0,151,161+158*t,73,GILT,5)+arc(0,0,157,164+158*t,37,W,3),op=.74)
    z+=wheelparts(t,big,turn)
    z+=g(flare(GILT),-.11*r,r*.93,1.15 if big else .54,.39,0,.67+.28*pos)
    if big:return g(z,0,-143+3*pos,.93+.07*jet(t*6),.93+.07*jet(t*6))
    return g(z,0,-3*pos,.93*boost,.9*boost,.5*pos)
def checker(t,s=1):
    z=''
    for j in range(4):
        for l in range(6):
            a=7*sin(t*11+j*.8+l*.57)
            z+=g(rect(-12,-12,24,24,W if (j+l)%2 else I),24*l,24*j+a)
    return g(z,-60,-36,s)
def jumpcue(c):
    return path('M-40 15Q-17 -40 9 -12L24 0L30 -9L37 13L15 10L21 5Q-8 -16 -29 16Z',c,4)+line('M-28 22H30',W,4)
def sun(c):
    z=oval(0,0,22,22,DARK,3,c)+oval(0,0,13,13,c)
    for j in range(9):z+=g(path('M-4 -27L-3 -35L5 -29Z',c,2),a=40*j)
    return z
def flag(t):
    # Rod tip falls on a non-linear path, flag body follows four frames later.
    a=smooth(1.75*t);p=clamp(t/.41)**1.75;z=''
    for d in [-1,1]:
        z+=g(rect(-6,-476,13,470,K)+rect(-3,-475,7,470,HOT2),d*104,0,d,1,op=.89-.43*t)
        for j in range(4):
            y=-430+((j*106+t*449)%397)
            z+=g(shard(W,RED),d*94,y,.63,.6,90,op=.85)
    z+=g(path('M-20 -468L3 -455L-4 -416L4 -440L10 -120L20 -143L2 -4L-13 -46Z',HOT,4)+line('M-9 -458L3 -55L0 -13',W,5),op=.76*burn(t*1.75))
    z+=g(flare(GILT),0,-22,2,.92,0,burn(t*1.91))
    y=-426+402*p-32*kick(clamp((t-.41)/.59))
    z+=g(path('M-87 -394L-83 1L-69 1L-72 -416Z',GILT,6)+rect(-80,-417,3,417,W),0,y)
    for j in range(5):
        v=clamp((t-.05*j)*1.9);yy=y-179-33*sin(7*t+.7*j)+22*j*(1-a)
        ribbon=''
        for n in range(5):
            ribbon+=rect(0,n*29,30,31,W if (j+n)%2 else I)
        z+=g(ribbon,-72+30*j,yy,1,.74+.3*sin(4*t+j*.73)**2,3-5*v,.95-.47*t)
    z+=g(path('M-73 -53L-82 -7L-16 13L41 -5L75 1L85 -25L11 -42Z',RED,5)+path('M-66 -12L-4 -23L-18 -8L53 -19L-12 4Z',W),0,y)
    for d in [-1,1]:
        q=clamp((t-.25)*1.5)
        z+=g(shard(HOT),d*59*jet(q),-17-43*kick(q),d*.93,.95,-28*d,kick(q))
    return z
def eclipse(t):
    # The left edge is the permanent inner boundary. No bleed onto the central slit.
    w=410;z=''
    p=smooth(t*1.7)
    z+=g(rect(-w,-476,820,469,VINE),op=.11+.21*kick(t))
    for j in range(6):
        u=clamp(t*1.51-.08*j)
        x=624-907*jet(u)
        z+=g(path('M-101 -31Q-8 -102 140 -46L66 -29L242 -11L107 28L84 15L-79 38Z',RED,4)+path('M-87 -11L15 -49L167 -21L-21 8Z',GILT),x,-437+68*j,1.68,.82,0,.62*burn(u))
    x=927-950*p
    z+=g(oval(0,0,384,357,K,15,RED)+ring(365,338,GILT,10),x,-245,op=.63-.24*t)
    for i in range(14):
        z+=g(path('M-364 -8L-377 -21L-427 11L-401 6L-385 18Z',GILT,5),x,-245,1,.94,25.71*i+82*t,op=.77)
    z+=g(rect(-410,-479,9,479,GILT)+rect(-403,-479,4,479,W),op=.8)
    for i in range(7):
        v=(t+i/7)%1
        z+=g(arc(0,0,18,40,102,GILT,4)+g(shard(W,HOT),21,1,.54,.51,-9),-386+76*(1-p),-451+422*v,1,1,op=kick(v))
    return z
def fireline(t):
    z=edge(810,171,t,HOT)
    for j in range(5):
        u=clamp(1.42*t-j*.08)
        y=-136+68*j
        for d in [-1,1]:
            x=787*jet(u)
            z+=g(path('M-569 -23Q-372 14 -276 -20L-319 2L-116 -21L-156 -7L-37 -34L15 -5L38 0L-9 28L-143 7L-83 26L-276 14L-234 22L-481 17Z',RED,5)+path('M-406 4L-219 -6L-268 6L-129 -1L-17 -22L8 0L-64 12L-183 7Z',GILT)+path('M-221 3L-124 -2L-132 6L-68 0L-11 -13L-65 9Z',W),x*d,y,d,.5+.56*kick(u),0,.88*burn(u))
            z+=g(spray(12,j+554,u,[W,FIRE,GILT],186,.17,140,215,scale=1.15),d*x,y,d,1,op=kick(u))
            z+=g(arc(0,0,29,137+311*u,223,HOT,7),d*x,y,d*1.6,1,op=burn(u))
    # Keep the live ground readable on the two last ticks. The torn ends scatter away from the centre.
    for d in [-1,1]:
        for j in range(12):
            v=clamp(1.78*t-.49-.022*j)
            a=j*.48+d
            x=(46+49*j+186*jet(v))*d
            y=-122+(j%5)*62+18*sin(a+7*v)
            z+=g(shard(HOT2 if j%3 else GILT,W),x,y,d*(.31+1.19*kick(v)),.34+.45*kick(v),9*d*sin(a),(.19+.71*kick(v))*smooth(t*2.5))
        for j in range(4):
            v=clamp((t-.38-.07*j)*2.03)
            z+=g(arc(0,0,43+24*v,124+264*v,133,GILT,7),d*(245+483*v),-109+j*72,d,.65,0,.81*kick(v))
    return z
def newfloor(t,k):
    if k=='HelioSafe':
        z=g(rect(-124,-171,248,342,'#173641'),op=.55)
        for d in [-1,1]:
            z+=g(rect(-124,-171,11,342,K)+rect(-121,-171,6,342,SEA)+rect(-116,-171,3,342,W),s=d,sy=1)
            for j in range(3):z+=g(arrow('#99ffec'),-d*(79-14*sin(2*pi*t)),104*(j-1),d*.96,.95)
        return z
    kind=k[4:];w,h=dims[kind][:2]
    w/=2;h/=2;act=k.startswith('Fire')
    if act:
        if kind=='HelioFlare':return fireline(t)
        if kind=='FlagPress':
            z=shock(t,w,h,kind)
            for d in [-1,1]:
                z+=g(checker(t,.81),0,d*h*jet(t),1.32,.63,0,.66*burn(t))
            return z
        if kind=='HelioEclipse':
            z=edge(w,h,t,HOT)
            for d in [-1,1]:
                for j in range(4):
                    u=jet(clamp(t*1.25-j*.07))
                    z+=g(shard(GILT if j%2 else RED,W),w*(1-2*u),d*(26+j*42),-3.31,1.54,0,.8)
            return z+rect(-w,-h,9,h*2,W)
        if kind in ('SkipWheel','HelioRoll'):
            w,h=(57.5,40) if kind=='SkipWheel' else (123,62.5)
            a=sin(8*pi*t)
            return edge(w,h,t)+g(oval(0,0,w-4,h-6,DARK,4,RED)+ring(w-11,h-11,W,3),s=1,sy=.87+.08*a)+g(arrow(HOT),8,0)
    z=edge(w,h,t,R)
    vertical=kind in ('FlagPress','HelioEclipse')
    color=GILT if t<.77 else W
    for d in [-1,1]:
        z+=g(rect(-w,-h,2*w*t*.5,5,W)+rect(w-w*t,-h,w*t,5,W),sy=d)
        if vertical:z+=g(rect(-w,-h,5,h*t,W)+rect(-w,h-h*t,5,h*t,W),s=d,sy=1)
        else:z+=g(path('M-11 0H11L0 10Z',W,3),d*w*(1-t)*.96,-d*(h-6),d,d)
    if kind=='FlagPress':
        z+=g(checker(t,.68),0,0,1.34,.86)
        for d in [-1,1]:
            for y in [-113,98]:
                z+=g(arrow(color),d*(w*.59+11*t),y,d*1.2,1.13)
        z+=g(line('M-27 -131H28M-31 131H31',HOT,8),sy=.98-.61*t)
    elif kind=='HelioEclipse':
        z+=rect(-w,-h,9,2*h,GILT)
        for j in range(4):
            x=-w+(j+.5)*w*.5
            z+=g(sun(color),x,0,1.38,1.38,65*t)
            for d in [-1,1]:z+=g(arrow(color),x-44*t,85*d,-1.86,1.53)
    elif kind=='HelioFlare':
        for j in range(7):
            x=(j-3)*217
            z+=g(sun(HOT),x,0,1.19,1.19,73*t)
            for d in [-1,1]:z+=g(jumpcue(color),x,d*94-6*sin(4*pi*t),1.55,1.43)
    elif kind=='HelioRoll':
        for j in range(6):
            x=(j-2.5)*243
            z+=g(sun(color),x,0,1.11,1.11,72*t)
            for d in [-1,1]:z+=g(arrow(W),x+73,d*(27+6*t),.93,.92,-90*d)
    else:
        back=kind=='SkipReturn'
        for j in range(4):
            x=(j-1.5)*177
            z+=g(jumpcue(color),x+21*t,0,1.05,.92)
            z+=g(arrow(color),x-61+17*t,0,1,.91)
            if back:z+=g(arrow(W),x-80+17*t,0,.89,.88)
        if back:z+=rect(-w,-h+9,2*w,4,GILT)+rect(-w,h-13,2*w,4,GILT)
    return z


def highlights(t,k):
    if k=='SkipWheel' or k=='SkipTurn' or k=='HelioWheel':return wheels(t,k)
    if k=='FlagDrop':return flag(t)
    if k=='HelioCurtain':return eclipse(t)
    p=jet(t);q=burn(t);z=''
    if k=='HelioGap':
        for j in (-1,1):z+=g(arc(0,0,35,-70,140,GILT,9)+arc(0,0,39,-68,117,W,3),j*18*(1-t),0,j,1)
        return z+g(jumpcue(W),0,-10+6*sin(6*t),.76,.87)
    if k in ('FadeLane','FadePillar','FadeWheel','FadeCrest'):
        lane=k=='FadeLane';rise=k=='FadePillar';wave=k=='FadeWheel'
        for j in range(9):
            d=j%2*2-1
            x=(j-4)*(75 if lane else 12)
            y=-17-45*(j%5) if rise else (j%3-1)*9
            u=clamp(t*1.19-.02*j);a=jet(u)
            z+=g(shard(SV if j%3 else AMBER,W),x+(d*34 if not wave else -72)*a,y+(-66*math.sin(2*u)+55*u*u)*(1 if rise else .33),(.42+.72*a)*(1 if lane else .53),.34*(1-u),-70 if rise else 9*d,1-u)
        z+=g(spray(18,928,t,[W,GILT,SV],180 if lane else 87,.41,gravity=16,scale=1.1),0,-14)
        if wave:z+=g(arc(0,0,19+50*p,105+t*154,97,SV,5),0,-26)
        return g(z,op=.77*q)
    if k.endswith('Hit'):
        if k=='SkipHit':
            for d in (-1,1):z+=g(arc(0,0,19+46*p,-65+158*t,105,HOT,6)+arc(0,0,22+46*p,-82+158*t,65,W,3),s=d,sy=d)
        elif k=='FlagHit':
            for j in range(7):
                x,y=polar(52*j,83*p)
                z+=g(rect(-9,-9,18,18,W if j%2 else K)+rect(7,6,18,17,R if j%2 else SV),x,y,.6+q*.29,.61+q*.34,61*j+140*t)
        else:z+=g(sun(GILT),s=.91+1.23*p,sy=.91+1.23*p,a=120*t,op=.57)
        return g(z+spray(12,302,t,[W,RED,HOT],114,.9),op=q)
    phase=k=='HelioPhase';out=k=='HelioOut'
    for i in range(9):
        a=40*i+14; x,y=polar(a,(43 if not out else 107)+(162 if out else 119)*p)
        z+=g(path('M-29 -12L-6 -41L-2 -26L24 -34L15 -7L33 11L-16 6Z',GILT if i%2 else FIRE,5)+path('M-22 -11L-7 -30L-9 -18L18 -26L8 -10Z',W),x,-128+y*.8+93*t*t,.63+.42*q,.72+.42*q,a+109*t,.88)
    for d in [-1,1]:
        z+=g(arc(0,0,89+54*p,-86,159,RED,17)+arc(0,0,85+54*p,-82,139,GILT,9)+arc(0,0,81+54*p,-82,104,W,4),d*(16+69*p),-151+(143*t*t if out else 0),d,1,d*(16 if phase else 53)*t)
    if phase:z+=g(sun(W),0,-187,1.85,1.85,74*t)
    return g(z+g(spray(36,742,t,[GILT,W,RED],286,.67,gravity=42,scale=1.77),0,-138),op=q)
old={'Rush':(168,74,16,78),'Hammer':(308,118,9,78),'Wave':(100,82,57,88),'Track':(1008,94,9,56),'Second':(1008,94,9,56),'Quake':(596,148,9,58),
     'Hook':(460,74,12,68),'Cut':(180,112,8,78),'TwinCut':(198,118,9,72),'ZeroCut':(222,127,10,73),'AnchorHook':(532,86,14,68),'AnchorSlam':(417,156,10,63),'TwinWave':(100,76,54,88),'ZeroRing':(512,96,12,70),'ZeroRush':(168,93,19,74),'ZeroReturn':(168,93,19,74),'SurgeRoll':(136,342,56,56),'SurgeFlood':(570,342,12,51),'PrismRow':(1620,92,9,48),'PrismColumn':(270,342,9,59),'PrismPair':(268,108,9,81),'ZeroMute':(1620,130,10,47),'ZeroCrash':(1620,342,10,46)}
dims={'SkipWheel':(782,80,46,24,67),'SkipReturn':(782,80,12,0,67),'FlagPress':(240,342,48,10,65),'HelioRoll':(1560,125,50,44,47),'HelioEclipse':(820,342,68,10,45),'HelioFlare':(1620,342,46,10,43)}
def enemies():
    for k,d in [('WaveCrest',57),('TwinCrest',54)]:
        yield k,[1]*d,wavecrest,74,True,128,None
    for k,(w,h,d,ppu) in old.items():
        yield 'Fire'+k,[1]*d,oldfloor,ppu,True,-58 if k in ('ZeroMute','ZeroCrash') else -60,(w,h,.5,.5)
    for k,d,draw,ppu,o,fixed in [
      ('HookHead',26,rope,85,261,None),('HookLine',26,rope,83,260,(432,24,.5,.5)),('CutBeam',8,downpour,62,140,(160,740,.5,1)),('TwinBeam',9,downpour,62,140,(160,740,.5,1)),('MuteBeam',10,downpour,62,140,(160,740,.5,1)),('PrismBeam',9,downpour,59,142,(268,740,.5,1)),('SurgeSpout',12,downpour,52,142,(525,476,.5,1)),('ZeroCurtain',10,downpour,46,134,(1620,395,.5,1))]:
        yield k,[1]*d,draw,ppu,True,o,fixed
    for k,(w,h,pre,d,ppu) in dims.items():
        yield 'Warn'+k,marks(min(14,pre),pre),newfloor,ppu,True,-60,(w,h,.5,.5)
        if d:
            if k in ('SkipWheel','HelioRoll'):w=115 if k=='SkipWheel' else 246;ppu=70
            yield 'Fire'+k,[1]*d,newfloor,ppu,True,-60,(w,h,.5,.5)
    yield 'HelioSafe',marks(11,68),newfloor,67,True,-56,(248,342,.5,.5)
    for k,n,ppu,order,bounds in [('SkipWheel',24,79,142,None),('SkipTurn',12,80,142,None),('HelioWheel',44,42,142,(620,342,.68,.93)),('FlagDrop',10,61,142,(240,480,.5,1)),('HelioCurtain',10,43,142,(820,480,.5,1)),('HelioGap',18,87,143,None)]:
        yield k,[1]*n,highlights,ppu,True,order,bounds
    for k,n,d,ppu,order in [('FadeLane',9,12,53,127),('FadePillar',9,14,69,127),('FadeWheel',9,12,69,127),('SkipHit',9,12,80,764),('FlagHit',9,13,80,764),('HelioHit',9,14,80,764),('HelioPhase',16,28,48,160),('HelioBreak',13,19,52,160),('HelioOut',19,38,46,160)]:
        yield k,marks(n,d),highlights,ppu,False,order,None

def bake(row,dest):
    key,steps,draw,ppu,controlled,order,fixed=row
    start=[sum(steps[:j]) for j in range(len(steps))]; n=len(steps);ticks=sum(steps)
    def sample(t,k):
        j=round(t*(n-1));age=start[j]
        return draw(age/max(1,start[-1] if controlled else ticks),k)
    # Fixed hazard bounds use the project's exact half-texel pivots. Unbounded art gets an alpha crop.
    if fixed is None:
        svg='<svg xmlns="http://www.w3.org/2000/svg" width="1900" height="1600" viewBox="-950 -1100 1900 1600">'+''.join(sample(i/(n-1),key) for i in range(n))+'</svg>'
        a,b,c,d=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True))).getbbox()
        if min(a,b,1900-c,1600-d)<3:raise ValueError((key,a,b,c,d))
        l,r,up,down=[ceil((ppu/100)*max(i,1))+5 for i in [950-a,c-950,1100-b,d-1100]]
        fixed=((l+r)*100/ppu,(up+down)*100/ppu,l/(l+r),up/(up+down))
    w,h=fixed[:2]
    while (2048//(round(w*ppu/100)+6))*(2048//(round(h*ppu/100)+6))<n:ppu-=1
    assert ppu>=31,key
    return Gates.centered(key,steps,sample,ppu,controlled,order,fixed,dest)
def worker(opts):
    tag,index,dest=opts
    row=list(sets(tag))[index]
    print('press',row[0],flush=True)
    return bake(row,dest)
def sets(tag):
    if tag=='street':return enemies()
    if tag=='fighters':return fighters()
    if tag=='music':return music()
def main():
    from concurrent.futures import ProcessPoolExecutor
    dest=Path(sys.argv[1]);tags=sys.argv[2].split(',');keys=sys.argv[3:]
    for tag in tags:
        fname=home/(tag+'.json');prior={k['key']:k for k in json.loads(fname.read_text())['items']} if fname.exists() else {}
        rows=list(sets(tag))
        with ProcessPoolExecutor(4) as pool:
            items=list(pool.map(worker,[(tag,i,dest) for i,row in enumerate(rows) if not keys or row[0] in keys or row[0] not in prior]))
        prior.update({row['key']:row for row in items})
        data=[prior[k[0]] for k in rows]
        fname.write_text(json.dumps(dict(items=data),indent=1))
        print(tag,len(data),sum(len(k['steps']) for k in data))




import Pressure
# Single-hit impressions. Each stroke is defined in the attacker's own forward direction.
rinPitch={'J':-13,'JJ':-29,'Lift':-56,'U':-7,'Dash':-17,'AirJ':8,'AirJJ':-31,'AirU':45,'LU':-6}
melee={'RinK':6,'RinKJ':-21,'RinBreak':-15,'RinScoop':-37,'RinSlam':57,'RinBounce':76,'DriveAlt':-63}
def slash(t,a=ICE,b=CUT,heavy=False):
    # Separate, travelling blade tip, spine, dry half-tone brush and air pockets.
    p=jet(t*2.35); v=jet((t-.18)*1.28);q=rub(t,.18,.81)
    tip=path('M-155 -19Q-63 9 69 -27L19 -5L74 -18L19 6L44 5Q-18 22 -97 11L-61 6L-132 2L-95 -2Z',K,4)
    tip+=path('M-144 -10Q-44 11 64 -24L19 -6L31 -6Q-41 15 -108 2L-76 1Z',b)
    tip+=path('M-128 -7Q-24 12 53 -17L30 -6L50 -11Q-28 23 -106 6L-64 4Z',a)
    tip+=path('M-106 1Q-34 9 41 -11Q-26 14 -106 1Z M-119 -16L-63 -7L-81 -6Z M-34 14L10 12L-17 20Z',W)
    tip+=g(dots(8,4,K,4),-96,2,.83,.8)
    z=g(tip,59*v,-27*v,.73+.37*p,(.92 if heavy else .69)*q,-14*v,q)
    for j in (-1,1):
        z+=g(path('M-61 1L-4 -4L-11 -1L23 -4L-39 4Z',W if j>0 else b,2),-82+148*v,j*(16+19*p),.77,q,-4-9*v,q)
    if heavy:
        z+=g(orbit_arc(163+93*v,149,168,76,10,b,K)+orbit_arc(170+93*v,104,165,77,4,W,b),-31,57,1,.91,-8,q)
    return z
def tracks(t,boost=False):
    z='';p=jet(t*3);v=smooth(t);q=rub(t,.18,.78)
    for d in [-1,1]:
        z+=g(path('M-158 -3L-71 -8L-89 -5L-23 -8L11 -4L22 0L3 5L-101 6L-69 2Z',ICE if d<0 else CUT,3)+path('M-151 0L-18 -3L14 0L-11 2Z',W),26*p+29*v,d*(10+5*p),1.08 if boost else .72,q,-1.5*d,q)
        for j in range(2):
            z+=g(oval(0,0,11,25,'none',5 if not j else 3,ICE if d<0 else AMBER),-57+94*p-28*j,d*11,.91,q,13,q)
    return z
def melee_hit(t,k):
    idx=list(melee).index(k);isA=k=='DriveAlt';col=P if isA else ICE;sub=C if isA else CUT
    big=k in ('RinBreak','RinBounce','DriveAlt');q=rub(t,.18,.72);p=jet(t*1.86)
    z=g(Pressure.sweep(t,col,sub,.99),sy=-1 if k=='RinSlam' else .71)
    if k in ('RinBounce','RinScoop','DriveAlt'):
        z+=g(orbit_arc(87+174*t,148,104,76,11,col,K)+orbit_arc(94+174*t,108,102,77,5,W,col),-64,-9,1.01,.89,-26,q)
    if k=='RinBreak':
        z+=g(Pressure.drive(t,col,sub),x=27*p,sy=.85)
    if k=='RinKJ':
        z+=g(path('M-49 19L-30 -8L-9 -35L2 -13L16 -24L11 2L32 4L1 26Z',CUT,5),s=q)
    z+=g(blast(t,col,sub,92+idx,big),s=.72 if not big else .87,sy=.57 if not big else .79)
    z+=core(t,col,sub,.74 if not big else 1,big)
    return g(z,a=melee[k])
def armed(t,k):
    blade=k.startswith('Blade') or k in ('ToBlade','RinAlt')
    name=k[5:] if k.startswith('Blade') else k[3:] if k.startswith('Gun') else k
    a=rinPitch.get(name,{'ToBlade':-44,'ToGun':-28,'RinAlt':-16}.get(k,0))
    if not blade:a={'J':-2,'JJ':-7,'Dash':-5,'AirJ':13,'AirJJ':32,'Lift':-44,'AirU':46,'LU':2,'U':0}.get(name,a)
    heavy=name in ('U','AirU','LU','RinAlt')
    j=1+list(rinPitch).index(name) if name in rinPitch else 12
    p=jet(t*2);q=rub(t,.18,.74)
    if blade:
        z=slash(t,ICE,CUT,heavy)
        if name=='JJ' or name=='AirJJ':z=g(z,sy=-1)
        if name in ('Lift','ToBlade'):
            z+=g(cresc(CUT,W),13*p,-22,.84,.85,12+57*p,q)
        if name=='RinAlt':
            z+=g(slash(t,CUT,ICE),x=-7*p,y=11*p,s=-1.31,sy=-.7,a=-8,op=q)
            z+=g(arrow(W),-48-66*p,2,-.8,.79,0,q)
        if name=='LU':
            z+=g(orbit_arc(31+240*t,151,127,41,15,CUT,K),x=-39,s=1.21,sy=1.23,op=q)
    else:
        z=tracks(t,heavy)
        if name=='ToGun' or name=='Lift':
            for d in [-1,1]:z+=g(arrow(ICE),8+d*14,-43-29*p,.66,.77,-67,q)
        if name=='LU':z+=g(tracks(t),a=-22,op=.72*q)
        if heavy:z+=g(ring(27,61,ICE,6)+ring(21,57,W,3),63*p,0,1,q,12,q)
    z+=g(blast(t,ICE if blade else SNOW,CUT if blade else B,31+j,heavy),s=(.85 if heavy else .59),sy=(.68 if heavy else .51))
    if blade:
        z+=g(path('M-70 0L-16 -7L-27 -30L2 -11L34 -37L16 -9L53 -9L12 8L16 32L-6 13L-27 21L-16 5Z',CUT,4)+path('M-45 -1L-6 -4L-16 -19L3 -5L19 -21L11 -4L39 -5L6 5L13 20L0 8L-15 11L-8 2Z',W),s=q,sy=q)
    else:
        z+=g(ring(31,25,ICE,4)+g(flare(W),s=1.12,sy=1.3),s=q,sy=q,a=17*p)
    if heavy:z+=core(t,W,ICE,.94,True)
    return g(z,a=a)
def extra_hit(t,k):
    if k=='LiveHammer':
        p=jet(t*2.67);q=rub(t,.18,.84)
        z=g(Pressure.drive(t,P,AMBER),x=24*p)
        for d in [-1,1]:
            z+=g(path('M-85 -6L-8 -13L-33 -17L4 -26L87 -1L42 -2L64 10L-21 3Z',P,4)+path('M-46 -7L17 -18L49 -6Z',W),37*p,d*(26+14*p),1.08,q,22*d,q)
            z+=g(arc(0,0,59,123+64*t,102,C,7),19*p,0,d,d*.97,17,q)
        return g(z+g(blast(t,GILT,FIRE,75,True),s=1.13,sy=.77)+core(t,Y,P,1.15,True),a=8)
    a={'BatDrop':69,'BatSpin':-43,'BatAlt':-4,'LiveBatCharge':-16,'LiveBatSweet':-13,'LiveBatO1':-53,'LiveBatO2':-21,'LiveBatPerfect':-17}[k]
    sweet=k in ('LiveBatSweet','LiveBatPerfect');major=k in ('LiveBatCharge','LiveBatO2','LiveBatSweet','LiveBatPerfect')
    p=jet(t*2.2);q=rub(t,.28 if major else .13,.79)
    col=Y if sweet else U if k=='BatSpin' else PET
    z=g(Live.brush(t,col,F),s=1.1 if major else .82,sy=-1 if k=='BatSpin' else 1,op=q)
    if k=='BatDrop':
        z+=g(path('M-93 -20L-28 -19L4 -61L8 -19L74 -1L26 7L-3 54L-21 25L-57 52L-41 22Z',F,4)+path('M-38 -6L-12 -8L-1 -37L4 -9L34 -2L-3 26L-29 34Z',Y),s=q)
        z+=g(flare(Y),s=.76+.42*p,sy=.92*q,op=q)
    if k=='BatSpin':
        for d in [-1,1]:
            z+=g(orbit_arc(33+182*t,139,79,64,14,U if d>0 else F,K),-29,9,d*1.13,d*.92,0,q)
        z+=g(arrow(Y),-33-50*p,-46,-q,q,5,q)
    if k=='BatAlt':
        for d in [-1,1]:
            z+=g(shard(F,Y),32+p*77,19*d,1.43,q,-9,q)+g(arrow(W),26+62*p,10*d,.89,q,0,q)
        z+=g(path('M-11 -56L14 -51L4 22L11 4L5 47L-10 55Z',Y,4),74*p,0,q,q)
    if major:
        z+=g(slice_ring(51,83,18,[H,F,col,F],t),x=24*p,s=.83+.41*p,sy=.82+.36*p,a=14+97*t,op=q)
        z+=g(ball(W,F),32+52*p,9,.97*q,None,127*t,q)
    if sweet:
        z+=g(crown(Y),11,-41-44*p,1.08*q,None,17,q)
        z+=g(Live.loose_notes(t,Y,U),s=1.17)
        z+=g(note(W,True),100*p,-63*p,.92*q,None,-17,q)
    if k in ('LiveBatO2','LiveBatPerfect'):
        for d in [-1,1]:
            z+=g(path('M-54 -29L11 -64L77 -29L87 -1L77 -22L13 -45Z',Y,4),44*p,0,1.18,d*q,0,q)
    z+=g(blast(t,col,H,113+round(a),major),s=1.08 if major else .78,sy=.75 if major else .64)
    z+=core(t,col,F,1.19 if major else .9,major)
    if k=='LiveBatPerfect':z+=g(note(Y,True),s=1.04*q,a=12,op=q)
    return g(z,a=a)
def live_hit(t,k):
    n=int(k[-1]);drive=k.startswith('LiveDrive');big=n==(5 if drive else 4)
    c=(P if n%2==0 else C) if drive else ICE
    sub=(B if n%2 else A) if drive else CUT
    p=jet(t*2.55);q=rub(t,.11,.71)
    z=''
    if not big:
        if drive:
            z+=g(shard(c),-16+20*p,0,1.21,q,0,q)
            z+=g(arc(0,0,29+17*p,-76,134,c,6),s=q,sy=q)
            if n>2:z+=g(Pressure.sweep(t,c,sub,.72),sy=.58)
        else:
            z+=g(tracks(t),s=.72,sy=.59)
            z+=g(oval(0,0,22+21*p,31+16*p,'none',4,ICE),op=q)
        z+=g(blast(t,c,sub,18+n),s=.57,sy=.44)
        z+=g(core(t,c,sub,.72),sy=.8)
        return g(z,a=([-15,9,-30,21][n-1] if drive else [-6,7,-2][n-1]))
    if drive:
        for d in [-1,1]:
            z+=g(shard(C if d>0 else P,W),24*d,-81+61*p,.99,q,76+19*d,q)
            z+=g(Pressure.sweep(t,C if d>0 else P,B,.90),0,0,d*1.15,.88,56*d,q)
        z+=g(Pressure.drive(t,P,C),a=87)
    else:
        z+=g(slash(t,ICE,CUT,True),s=1.28,sy=1.11,a=-36)
        z+=g(slash(t,CUT,W),s=-1.09,sy=.6,a=32)
        for j in range(4):
            z+=g(arc(0,0,56+36*p,j*90+11+41*t,46,ICE,5),op=q)
    return z+g(blast(t,c,sub,93,True),s=1.02,sy=.81,a=77 if drive else -24)+core(t,W,c,1.15,True)
def hits(t,k):
    if k in melee:return melee_hit(t,k)
    if k.startswith(('LiveDrive','LiveRin')):return live_hit(t,k)
    if k.startswith(('Live','Bat')):return extra_hit(t,k)
    return armed(t,k)
def flight(t,k):
    p=jet(t*2.1);v=jet(t);q=burn(t)
    if k in ('DrawBlade','DrawGun'):
        gun=k=='DrawGun'
        z=g(orbit_arc(49+156*v,106,95,44,9,CUT if gun else ICE,K),0,1,1,.78,-15,q)
        for j in range(2 if gun else 1):
            z+=g(shard(ICE if gun else CUT),-43+84*v,27-62*v+16*j,.89 if gun else 1.49,.45,-31,q)
        return z+g(flare(W),42*v,-41*v,.55*q,.55*q,31,q)
    if k in ('BladeWind','BladeWide'):
        return g(slash(t,ICE,CUT,k=='BladeWide')+g(spray(13,94,t,[ICE,CUT,W],131,.28,-58,16,gravity=12,scale=1.38),op=1-t),-30+39*p,0,1.1 if k=='BladeWind' else 1.45,1.05,-26+19*p,.84*q)
    wide=k=='GunPierce'
    z=''
    for d in [-1,1]:
        s=1-.78*smooth(t)
        z+=g(path('M-245 -2L-43 -6L-110 -3L189 -6L247 0L91 5L111 2L-231 4Z',ICE if d<0 else CUT,3)+line('M-245 0H236',W,3),246*(1-s),d*(10+11*t),s,(1.18 if wide else .77)*q,0,q)
        z+=g(shard(W,ICE),-175+356*p,11*d,.85,q,0,q)
    if wide:
        for i in range(4):
            u=clamp(t*1.37-i*.07);z+=g(ring(11,32,CUT,3),-164+91*i+102*jet(u),0,.89,1,13,kick(u))
    return z
def fighters():
    for k in (['Blade'+n for n in rinPitch]+['Gun'+n for n in rinPitch]+list(melee)+['RinAlt','ToBlade','ToGun','BatDrop','BatSpin','BatAlt','LiveHammer','LiveBatCharge','LiveBatSweet','LiveBatPerfect']+
              ['LiveDriveO'+str(j) for j in range(1,6)]+['LiveBatO1','LiveBatO2']+['LiveRinO'+str(j) for j in range(1,5)]):
        small=k in ('LiveRinO1','LiveRinO2','LiveRinO3','LiveDriveO1','LiveDriveO2','LiveDriveO3','LiveDriveO4')
        big=k in ('LiveDriveO5','LiveRinO4','LiveBatO2','LiveBatPerfect','LiveHammer','LiveBatCharge','LiveBatSweet')
        med=k.endswith(('U','Lift','Alt','Break','Drop','Spin','Bounce'))
        d=9 if small else 22 if big else 17 if med else 12
        yield k,marks(9 if small else 15 if big else 12 if med else 10,d),hits,74 if big else 80,False,790,None
    for k in ('DrawBlade','DrawGun','BladeWind','BladeWide','GunTrail','GunPierce'):
        yield k,[1]*(10 if not k.startswith('Gun') else 8),flight,78,False,221,(500,85,.5,.5) if k.startswith('Gun') else None




def ready(t,k):
    if k.startswith('BatFinal'):
        prep=k.endswith('Prep');lock=k.endswith('Lock')
        c=U if prep else Y
        z=oval(0,0,32,32,V,4,K)
        if lock:z+=g(crown(Y),0,-32,.82,None,-6)
        z+=g(ball(W if lock else c,F),s=.86+.09*sin(2*pi*t),a=-85+148*t)
        for d in [-1,1]:
            delta=36+(1-t)*41 if prep else 43-11*t if not lock else 31
            z+=g(path('M-11 -19L4 -23L18 0L4 23L-12 17L-2 2Z',F if prep else c,4)+path('M-5 -16L9 0L-6 15L1 1Z',W),-d*delta,0,d,.85)
            z+=g(arc(0,0,34,95,169*(max(.01,t) if prep else 1 if lock else max(.01,1-t)),W if lock else U,5),s=d,sy=d)
        return z
    if k in ('ScarReady','RinMark'):
        scar=k=='ScarReady';r=43-14*t if scar else 36+3*sin(t*5*pi)
        z=''
        for j in range(3 if not scar else 2):
            n=48+360*j/(2 if scar else 3)+49*t
            z+=g(arc(0,0,r,n,66,K,8)+arc(0,0,r,n,63,CUT if scar else ICE,4)+arc(0,0,r,n,16,W,3))
        if scar:
            z+=g(path('M-39 -3L-22 -8L-26 -4L-5 -6L-11 2L19 -4L43 -1L-18 3L-13 -1L-37 5Z',CUT,3),a=-41)
        else:
            for d in [-1,1]:z+=g(path('M-3 1L10 -2L-1 12L-11 0Z',CUT,2),0,-d*r,s=d,sy=d)
        return z
    if k=='SheathReady':
        return g(path('M-27 8L22 -22L32 -9L-14 21L-26 22Z',K,4)+path('M-23 11L15 -14L21 -7L-14 17Z',ICE)+line('M-12 -17L13 18',CUT,7)+line('M-10 -16L14 16',W,3)+g(flare(W),18,-11,.44+.12*cos(6*t)),a=-8+7*sin(5*t))
    second=k.startswith('BeatNext')
    if k.endswith('Close'):
        return g(Live.charge(t,'BeatClose')+g(line('M-15 11L-23 25M-1 11L-8 25',SV,5),y=16*t),op=burn(t))
    if k.endswith('Sweet'):
        return g(Live.charge(t,'BeatSweet')+g(crown(Y),0,-36-32*t,1,None,-4,op=burn(t)),op=burn(t))
    if not second:return Live.charge(t,k)
    prep=k.endswith('Prep');c=PET if prep else Y;u=smooth(t)
    z=path('M-49 0L-20 -32L15 -31L49 -1L21 28L-22 31Z',V if prep else '#472074',5)
    for d in [-1,1]:
        z+=g(path('M-13 0L5 -18L16 0L-2 19Z',PET if prep else U,4),d*(45+29*(1-u) if prep else 53-12*t),0,d,.91)
        if prep:z+=g(note(U if d<0 else F),d*(19+24*(1-u)),-11*(1-u),.66,.75,-12*d)
        else:z+=g(arrow(W),d*(68-12*u),0,-d*.65,.71)
    if not prep:z+=g(note(c,True),-2,-4,1.08+.05*sin(4*pi*t),None,-7)
    else:
        for j in [-1,1]:z+=g(path('M-7 -9H1L4 11H-4Z',W,2),j*6,0,a=22)
    z+=g(rect(-43,31,86,10,K)+rect(-40,34,80*(t if prep else max(.03,1-t)),4,F if prep else U))
    if prep:
        # Keep the previous gold success mark clear. The new pair settles into its own slot at the open edge.
        slide=1-smooth((t-.36)/.64)
        return g(z,-24*slide,-101*slide,.88+.12*u,.87+.13*u)
    return z
discs=['Backbeat','KickDrum','ChainScore','Outfield','RoundDance','StreetSweep','Scar','Tracer','QuickClip','Sheath']
def proc2(t,k):
    p=jet(1.5*t);u=jet(t);q=burn(t);z=''
    if k=='ProcBackbeat':
        for d in (-1,1):
            x=d*(39+147*(1-p))
            z+=g(path('M-69 -2L-8 -9L-27 -32L33 0L-24 31L-7 9L-65 3Z',C if d>0 else P,5)+path('M-41 0L10 -5L16 1L2 6Z',W),x,3,-d,q,0,q)
            z+=g(arc(0,0,50,-67,142,C if d>0 else P,5),x*.64,0,d,q,0,q)
        z+=g(ring(46,18,W,4),s=p,sy=q)
    elif k=='ProcKickDrum':
        # Actual ground pulse, skating downrange from the struck body.
        xx=302*jet(t*.91)
        z+=g(ring(52+62*p,15+20*p,P,5),68*p,0,1,q,0,q)
        z+=g(path('M-251 4L-109 -16L-134 -23L-65 -18L-33 -51L-26 -29L9 -62L33 -29L21 -35L47 1L-120 8Z',P,4)+path('M-174 0L-81 -7L-52 -17L-71 -8L1 -34L19 0Z',Y)+line('M-192 4H32',W,4),xx,-3,.25+.75*p,.77*q,op=q)
        z+=g(ring(23,49,C,6)+ring(22,41,W,3),xx,-21,.87,q,6,q)
    elif k=='ProcChainScore':
        for d in [-1,1]:
            z+=g(note(Y if d>0 else U),d*(17+61*(1-p)),-27-38*u,.96*q,None,19*d,q)
            z+=g(arc(0,0,57,56+83*t,137,F,6),0,-46,d,q,0,q)
        z+=g(path('M-29 -10H-6V-34H6V-10H31V4H6V25H-6V4H-29Z',U,4),0,-21-45*p,.71*p,.71*q,0,q)
    elif k=='ProcOutfield':
        z+=g(ring(41+109*p,39+85*p,F,7)+ring(34+95*p,37+78*p,Y,3),op=q)
        for j in range(8):
            x,y=polar(45*j+51*t,29+119*p)
            z+=g(note([Y,F,PET,U][j%4],j%3==0),x,y*.84,q*.83,q*.86,j*46+32*t,q)
    elif k=='ProcRoundDance':
        for d in [-1,1]:
            r=266-187*u
            z+=g(orbit_arc(36+267*u,156,r,42+33*burn(t),13,ICE if d<0 else CUT,K),0,0,d,d,0,q)
            x,y=polar(186+267*u,r)
            z+=g(arrow(W),d*x,d*y*(42+33*burn(t))/r,d*.93,d*.84,253+267*u,q)
    elif k=='ProcStreetSweep':
        for j in range(3):
            a=clamp(1.28*t-.11*j)
            z+=g(tracks(a),44+237*jet(a),35*(j-1),1.33,.72,(j-1)*10,.86*q)
    elif k=='ProcScar':
        z+=g(slash(t,CUT,W,True),a=-43)
        z+=g(shard(ICE),0,0,1.76,q,-43,q)
        z+=g(core(t,ICE,CUT,.89),sy=.68,a=-43)
    elif k=='ProcTracer':
        for d in (-1,1):
            z+=g(tracks(t),38+51*p,d*(25+48*p),1.05,.73,d*25,q)
            z+=g(flare(ICE),101*p,d*(47+50*p),q*.66,None,19,q)
    elif k=='ProcQuickClip':
        for d in (-1,1):
            z+=g(path('M-13 -18H12V22H-13Z',ICE,4)+rect(-8,-14,15,31,I)+rect(-7,-17,14,7,CUT)+line('M-6 -1H3M-6 9H4',W,3),d*(13+35*(1-p)),-67*p,.91*q,q,12*d,q)
        z+=g(arrow(W),0,-18-81*p,1.05,q,-90,q)
        z+=g(arc(0,0,47,133+133*t,165,ICE,5),0,-59*p,op=q)
    elif k=='ProcSheath':
        for d in [-1,1]:
            z+=g(path('M-1 -43L44 -25L34 8L9 37L14 14L-9 8L12 -7L0 -10Z',ICE,5)+line('M9 -33L34 -21L23 5',W,4),d*(11+49*p),0,d*q,q,33*d*t,q)
        z+=g(shard(W,ICE),0,0,1.82,q,-18,q)
        z+=g(shard(CUT,W),24,8,1.26,q,-18,q)
    else:raise KeyError(k)
    col=(P if 'KickDrum' in k else C if 'Backbeat' in k else PET if k in ('ProcOutfield','ProcChainScore') else ICE)
    return g(z+g(spray(16,49+discs.index(k[4:]),t,[W,col,K],133,.62,gravity=11,scale=1.4),op=1-t),op=rub(t,.58,1))


# Panels surround the performer. A hit is always drawn separately from the victim event.
finals={'DriveFinal':(62,[8,15,22,29,46]),'BatFinal':(80,[10,58]),'RinFinal':(54,[6,12,18,35])}
def fin(t,k):
    length,beats=finals[k]; n=round(t*(length-1))
    a=k=='DriveFinal';b=k=='BatFinal'
    c,sub=(P,C) if a else (F,H) if b else (ICE,CUT)
    strip=path('M-374 6L-229 -43L-318 -45L-203 -82L-164 -66L-25 -71L-52 -59L322 -86L263 -55L382 -43L298 -14L349 -9L234 10L360 26L127 34L164 47L-275 61L-208 41L-368 42L-326 17Z',I,7)
    strip+=path('M-346 4L-192 -36L-235 -18L-118 -23L-237 4L-204 -8Z M135 20L346 -4L237 22L271 11Z',c)
    strip+=path('M-327 36L-131 14L-198 36L-161 29Z M138 -54L307 -77L239 -50L255 -59Z',sub)
    for d in [-1,1]:
        strip+=g(dots(12,5,c if d>0 else sub,8),d*256,-38,d,.95,7*d,.68)
    last=beats[-1]
    beat=min(beats,key=lambda x:abs(x-n))
    strength=jet((n-beat+5)/5) if n<=beat else 1-smooth((n-beat)/(13 if beat==last else 7))
    opacity=(.23+.72*strength)*(.32+.68*smooth(n/5))*(1-.95*smooth((n-last)/(length-last-1)))
    z=g(strip,0,0,.74+.29*strength,.56+.43*strength,-4-3*sin(t*9),opacity)
    if a:
        for d in [-1,1]:
            r=178+41*(1-strength)
            for j in range(7):
                h=7+39*(.51+.48*sin(15*t+.81*j))
                z+=g(rect(-6,-h,12,2*h,c if d>0 else sub)+rect(-6,-h-9,12,5,W),d*(126+j*15),-8,1,.68,13,opacity*.74)
            z+=g(arrow(C),r*d,0,-d*1.37,1.26,0,opacity)
        if n<37:
            for j,at in enumerate(beats[:-1]):
                d=1 if j%2==0 else -1
                if not at-5<=n<=at+6:continue
                u=(n-at+5)/11;v=jet(.83*u)
                x=(396-352*v)*d
                z+=g(shard(C if j%2==0 else P,W),x,(-1)**j*(17+13*cos(pi*u)),-d*1.72,.93,6*d,kick(u))
                z+=g(orbit_arc(107+43*u,105,144,44,10,C,K),x,-23,d,1.01,4*d,kick(u))
        else:
            u=clamp((n-37)/9);p=clamp((n-46)/15)
            for d in [-1,1]:
                z+=g(shard(C if d>0 else P,W),d*(226-129*smooth(u)),-128+167*u*u,1.98,.78,90+d*22,opacity)
                z+=g(orbit_arc(189+43*u,121,123+115*jet(p),87,17,P if d>0 else C,K),d*61,14,d,1,12*d,opacity)
    elif b:
        z+=g(ball(Y,F),205,4,1.38,None,125*t,opacity)
        z+=g(note(U,True),-206,-19,1.44,None,11,opacity)
        if n<22:
            z+=g(orbit_arc(136+87*smooth(n/14),114,229,93,16,H,K),42,24,1,.81,-11,opacity)
        elif n<52:
            for d in [-1,1]:
                u=(n-22)/30
                z+=g(arc(0,0,136,-47+u*45,66,H,9)+arc(0,0,147,-41+u*45,37,W,4),0,-12,d,.49,0,.5)
                z+=g(note(F),d*(305-160*smooth(u)),-68+21*sin(u*9),.74,None,23*d,.81)
        else:
            u=clamp((n-52)/6);v=clamp((n-58)/21)
            z+=g(orbit_arc(131+51*u+97*v,161,316,75,18,H,K)+orbit_arc(137+51*u+97*v,138,314,75,8,W,H),35,-12,1,.91,-6,opacity)
            for d in [-1,1]:
                z+=g(shard(F if d>0 else H,W),74+224*u+89*v,-7+42*d,2.61,1.21,-11,opacity)
    else:
        if n<30:
            for i,at in enumerate(beats[:3]):
                u=clamp((n-at+3)/10)
                for d in [-1,1]:
                    z+=g(shard(CUT if d<0 else ICE,W),-116+475*jet(u),d*13-13*i,2.43,.78,-3,kick(u))
        if n>=20:
            u=clamp((n-20)/15);v=clamp((n-35)/18)
            z+=g(arc(0,0,143,-105+136*u,112,ICE,5),-68,0,.96,.56,-9,opacity)
            for d in [-1,1]:
                z+=g(shard(ICE if d>0 else CUT,W),d*(189+82*v),d*(68-111*u),d*2.59,1.19,-21,opacity)
            z+=g(slash(v,ICE,CUT,True),101,-7,1.75,.82,-31,opacity*.69)
    return z
def music():
    for k,d in [('BeatPrep',14),('BeatOpen',17),('BeatNextPrep',13),('BeatNextOpen',16),('BeatNextClose',12),('BeatNextSweet',15),('BatFinalPrep',24),('BatFinalOpen',18),('BatFinalLock',13),('RinMark',29),('ScarReady',14),('SheathReady',20)]:
        yield k,marks(min(d,18),d),ready,96,k not in ('BeatNextClose','BeatNextSweet'),756,None
    for tag in discs:
        n=22 if tag in ('KickDrum','Outfield','RoundDance') else 16
        yield 'Proc'+tag,marks(13 if n==22 else 11,n),proc2,65 if tag in ('KickDrum','Outfield','RoundDance') else 76,False,720,None
    for k,(length,beats) in finals.items():
        keys=set(range(0,length,3))|set(beats)|{length-1}
        for n in beats:keys.update([n-1,n+1])
        keys=sorted(keys)+[length]
        yield k,[hi-lo for lo,hi in zip(keys,keys[1:])],fin,43,True,-14,None

if __name__=='__main__':main()
