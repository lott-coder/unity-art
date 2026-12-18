"""BACKBEAT / MASTER. Original vectors authored in centimetres, baked before Unity import."""
from pathlib import Path
import sys,math,io,json,os
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'上线准备/源件'))
import Sun
from Sun import *
here=Path(__file__).resolve().parent
Gates.base=Live.here=here
FOAM='#a4ffff';AQUA='#19cdd6';LAGOON='#193b85';TEAL='#097189';BONE='#ffe9b5';LILAC='#e6b1ff';ORCHID='#d337c9';ACID='#fff233';BRASS='#ffa730';CARBON='#18223e';CAN='#b95cfa';HI='#f9ffff'
def poly(seq,c,w=3,b=K):return path(points(seq)+'Z',c,w,b)
def jag(x1,y1,x2,y2,w,ink,t,seed=5,h=24,n=8):
    length=math.hypot(x2-x1,y2-y1);a=math.degrees(math.atan2(y2-y1,x2-x1))
    if length<.01:return ''
    v=[(0,0)]
    for i in range(1,n):
        d=i/n; x=length*d; y=h*((-1)**i)*(.53+.34*sin(seed+5*i+23*t))*(.25+.75*sin(pi*d))
        v.extend([(x+length*.035,y),(x-length*.012,y*.28)])
    v.append((length,0))
    p=points(v)
    return g(line(p,K,w+5)+line(p,ink,w)+line(p,HI,w*.32),x1,y1,1,1,a)
def comb(t,c,run=6):
    z=''
    for i in range(run):
        h=9+24*abs(sin(i*.93+4*pi*t))
        z+=rect(-run*5+i*10,-h/2,6,h,c)
    return z
def fluke(c=AQUA):
    z=''
    for d in (-1,1):
        a=path('M-14 102L-1 -3C22 -25 56 -61 109 -65Q158 -66 211 -112Q196 -65 178 -56L196 -58Q159 -13 121 -11L136 -18Q113 14 72 18Q41 22 6 103Z',LAGOON,7)
        a+=path('M-2 50L1 -4Q46 -51 96 -54Q152 -60 198 -96Q161 -51 120 -40L148 -43Q77 -7 62 11L61 1L31 32L20 27Z',c)
        a+=path('M-2 11Q64 -61 118 -54Q169 -69 200 -98Q151 -41 99 -42Q58 -41 29 -10L40 -28Z',HI)
        a+=path('M3 82Q33 14 73 7L101 -2Q45 2 34 22L63 -10L27 17L11 54Z',BONE)
        for j in range(5):a+=g(path('M0 0Q7 8 19 2L7 6Z',HI,1),62+j*18,-6-j*8,.86,.64,-12)
        z+=g(a,s=d,sy=1)
    return z
def feather(c=Y):
    return path('M-49 37L-27 -4L-33 8L15 -35L2 -20L69 -55L28 -8L32 -19L-9 20L0 1Z',c,4)+path('M-32 18L8 -21L0 -7L53 -44L-4 8L4 -5Z',HI)
def sparklet(t,c,d=1):
    return g(arc(0,0,24+8*t,22+110*t,84,c,6)+arc(0,0,26+8*t,26+110*t,57,W,2),s=d,sy=1)
def soundbox(t,c=HOT):
    q=17+4*sin(4*pi*t)
    return path('M-26 -33H26V33H-26Z',DARK,5)+rect(-22,-28,44,6,c)+oval(0,5,q,q,c,4)+oval(0,5,10,10,DARK,2,HI)+oval(0,5,4,4,HI)
def kite(t):
    a=path('M-72 -23L0 -99L72 -23L0 99Z',K,7)+path('M-68 -24L0 -94L65 -24L0 93Z',ORCHID)
    a+=path('M-58 -21L-8 -68L-20 -25L-5 -29L-1 58L-21 -2L-12 -13Z M5 -78L63 -26L23 -16L40 -17L5 64Z',GILT)
    a+=path('M-55 -31L-7 -85L-9 -58Z M7 -85L54 -40L24 -47Z M-4 12L-7 -21L4 -22L0 65Z',HI)
    a+=line('M-69 -25L0 -19L70 -25M0 -99L0 90',K,6)
    a+=g(arrow(RED),0,2,1.28,1.3,90)
    for d in [-1,1]:
        a+=g(path('M-1 1L-49 -40L-30 -15L-71 -22L-48 7L-55 -10Z',V,4)+oval(-42,-19,8,5,W),s=d,sy=1)
    return a
def squeeze(t,c,kind):
    if kind=='KiteDrop':return g(kite(t),s=.29)
    if kind=='BafflePulse':return g(soundbox(t),s=.81)
    if kind=='InkJet':return path('M-17 -19L10 -19L18 -9V20H-15L-23 13Z',CAN,4)+rect(-6,-29,13,9,W)+g(spray(7,64,.31,[W,F,H],36,.55,-30,30),10,-19)
    if kind.startswith('Lyra'):
        if kind=='LyraWell':return ''.join(arc(0,0,25,110*j+t*155,86,c,7)+arc(0,0,19,110*j+t*155,71,W,3) for j in range(3))
        return g(fluke(),y=1,s=.25,sy=.29)
    if kind.startswith('Volt'):return g(feather(c),s=.52)
    return g(ring(22,22,W,4)+ring(14,14,GILT,6)+arc(0,0,16,t*240,62,RED,8),a=13*t)
# True footprint. Bounding dimensions are remapped to the projection by the game.
hazard={
 'InkJet':(433,163,38,18,56),'AxleSlide':(680,84,34,26,63),'BafflePulse':(548,166,45,12,59),'KiteDrop':(238,128,46,10,69),
 'LyraString':(1460,104,48,56,44),'LyraWell':(332,151,62,12,68),'LyraBreach':(1620,342,52,12,38),
 'VoltDive':(1440,101,42,22,46),'VoltRod':(235,342,56,12,55),'VoltWings':(510,342,64,12,49)}
def palette(h):
    if h.startswith('Lyra'):return FOAM,TEAL
    if h.startswith('Volt'):return ACID,VLT
    if h in ['InkJet','KiteDrop']:return PET,ORCHID
    if h=='AxleSlide':return SN,BRASS
    return GILT,FIRE
def axes(code,t,side=1):
    if code=='jump':return jumpcue(W)
    if code=='column':return g(arrow(W),-15,0,-.66,.74)+g(arrow(W),15,0,.66,.74)
    if code=='row':return g(arrow(W),0,-16,.66,.74,-90)+g(arrow(W),0,16,.66,.74,90)
    return g(arrow(W),s=side)
def footprint(t,k):
    h=k[4:];on=k[:4]=='Fire';w,y=hazard[h][0]/2,hazard[h][1]/2;c,b=palette(h)
    if on and h in ['LyraString','VoltDive','AxleSlide']:w={'LyraString':60,'VoltDive':100,'AxleSlide':83}[h]
    circle=h in ['LyraWell','BafflePulse','KiteDrop'];jetcan=h=='InkJet';wing=h=='VoltWings'
    z=''; fade=.39+.61*jet(t*4);alpha=.19+.21*t if not on else .24+.18*kick(t)
    if circle:
        z=g(oval(0,0,w-5,y-4,D,5,K),op=.77)+g(oval(0,0,w-5,y-5,RED),op=alpha)
        z+=ring(w-5,y-5,RED,6)+ring(w-9,y-9,W,2)
        for i in range(4):
            a=90*i+4;phase=1-t if not on else t
            z+=g(arc(0,0,w-13,a,82*max(.012,phase),c,10),sy=(y-10)/(w-9))
    elif jetcan:
        def fan(off,ink,linew=0):
            return poly([(-w+off,0),(w-off,y-off),(w-off,-y+off)],ink,linew)
        z=g(fan(4,D,6),op=.7)+g(fan(4,RED),op=alpha)
        for d in (-1,1):
            z+=g(line(f'M{-w+3} 0 L{w-3} {-y+4}',RED,8)+line(f'M{-w+19} 0 L{w-6} {-y+9}',W,3),sy=d)
        z+=rect(w-7,-y+4,6,2*y-8,RED)
    else:
        z=edge(w,y,t if on else 0,HOT2 if h.startswith('Volt') else RED)
        if not on:z+=g(rect(-w+4,-y+4,2*w-8,2*y-8,D),op=alpha)
    if not on:
        if not circle and not jetcan:
            for d in (-1,1):
                size=2*w-20
                z+=g(rect(-w+10,-y+8,size,7,K)+rect(-w+10,-y+8,max(1,size*(1-t)),5,c),s=d,sy=d)
        if jetcan:
            for side in [-1,1]:
                x2=-w+7+(w*2-14)*(1-t)
                z+=g(line(f'M{-w+6} 0 L{x2} {-(y-16)*(1-t)}',PET,4),sy=side)
            for i in range(7):
                pp=(i*.14+t*.67)%1
                z+=g(arrow(W),-w+26+(2*w-52)*pp,0,.75,.58+.26*pp,0,kick(pp))
            z+=g(squeeze(t,c,h),w*.54,-4)
        elif circle:
            for d in (-1,1):
                z+=g(axes('jump' if h=='BafflePulse' else '',t),d*(w*.68+7*sin(t*9)),0,d*.96,1)
            z+=g(ring(w*(1-.68*t),y*(1-.68*t),c,4),op=.76)
            z+=g(squeeze(t,c,h),0,0,1.01)
        else:
            n=1 if h in ('VoltRod','KiteDrop') else 3 if wing else 5 if h=='AxleSlide' else 7
            axis='jump' if h in ('AxleSlide','LyraBreach') else 'column' if h in ('VoltRod','KiteDrop') else 'row' if h in ('LyraString','VoltDive') else 'in'
            for i in range(n):
                x=(2*i+1-n)*w/n
                for j in ([-1,0,1] if y>109 else [0]):
                    if j==0 and i==n//2:z+=g(squeeze(t,c,h),x,0)
                    else:z+=g(axes(axis,t,-1),x+(-16*t if wing else 0),j*y*.6,1.0+.07*sin(11*t+i))
            if h=='KiteDrop':
                for d in (-1,1):z+=g(arrow(W),d*(72-8*t),0,d,1)
            if wing:z+=rect(-w,-y,7,2*y,HI)
        return z
    p=jet(t*1.6);q=burn(t)
    if h=='InkJet':
        for j in range(8):
            v=(j/8+t*1.8)%1
            x=-w+2*w*v
            z+=g(shard(c if j%2 else HOT),x,(v*.67+.21)*y*sin(j*4.5),.28+1.1*v,.48+v*.31,6*sin(j),kick(v))
    elif h in ['LyraString','VoltDive','AxleSlide']:
        for d in [-1,1]:
            z+=g(path('M-49 -3L-3 -25L22 -21L42 -1L15 8L7 2L22 -3L-4 -12Z',c,4),0,0,w/55,d*y/35,0,.88)
            z+=g(arc(0,0,29,512*t+90*d,99,W,4),0,0,w/35,y/38)
    elif circle:
        for j in range(3):
            a=clamp(1.32*t-.16*j);p=jet(a);ri=.09+.85*p
            z+=g(ring(w*ri,y*ri,c,7-4*a)+ring(w*ri*.91,y*ri*.91,W,3),a=0,op=1-.75*a)
        for j in range(9):
            angle=j*40+19*t
            dx,dy=polar(angle,1)
            z+=g(shard(c),dx*w*.69*p,dy*y*.66*p,.77,.51,angle,glow(t)*q)
    elif h=='VoltRod':
        for side in [-1,1]:
            z+=g(jag(0,0,side*(w-6),-y*.73,p*8+4,c,t,side,17,5),sy=side,op=q)
        z+=g(shock(t,w,y,'Quake'),op=.85)
    elif wing:
        z+=rect(-w+1,-y,11,y*2,W)
        for j in range(4):
            u=clamp(t*1.5-.1*j);yy=-120+80*j
            z+=g(jag(w-2,yy,-w+13,yy,12,c,t,j,26),op=.46+.37*kick(u))
            z+=g(feather(c),w-42-(2*w-73)*jet(u),yy,-1.61,1,32,kick(u))
    else:
        for j in range(5):
            for d in [-1,1]:
                u=clamp(1.38*t-.075*j)
                x=(w-31)*jet(u)
                z+=g(path('M-506 -4Q-327 -32 -171 -18L-231 -39Q-81 -25 -56 -38Q-14 -47 27 0Q-7 -21 -34 11L-17 2Q-99 29 -170 12Q-161 6 -120 5L-241 8L-183 2L-418 11Z',TEAL,5)+path('M-350 -3L-63 -27Q-35 -46 17 -7Q-34 -35 -29 -9L-74 1L-68 -9Z',FOAM)+g(spray(11,89+j,u,[W,c,AQUA],106,.32,166,213),x=-29),d*x,(j-2)*66,d,1,0,.97-.78*smooth(u))
    return z

def surf(p,side=1,col=AQUA):
    curl=path('M-170 -7C-114 -7 -92 -17 -61 -54C-36 -86 -5 -102 37 -86Q72 -66 43 -36Q52 -63 16 -63Q-10 -60 -24 -28L16 -25L3 -15L46 -9L9 2L-67 -3L-48 -13Z',LAGOON,5)
    curl+=path('M-146 -9Q-85 -28 -49 -60Q-6 -113 54 -71Q27 -86 2 -72Q-19 -69 -34 -25L-7 -22L-32 -17L14 -10L-71 -11L-53 -24L-71 -23Z',col)
    curl+=path('M-91 -33Q-61 -51 -23 -83Q8 -103 50 -78Q74 -52 42 -40Q54 -68 23 -70L31 -81L11 -73L14 -65L-8 -70L-20 -57L-24 -62L-35 -47L-36 -52L-59 -27L-57 -37Z',HI)
    curl+=g(spray(11,884,p,[HI,FOAM,AQUA],85,.54,-160,-22,24,1.54),14,-73)
    return g(curl,s=side,sy=1)
def special(t,k):
    z='';u=jet(t);q=burn(t);shockout=clamp(t/.47);release=jet(shockout)
    if k=='InkSpray':
        for j in range(7):
            p=(t*1.74+.13*j)%1
            length=398*min(1,.15+jet(3*t)+.03*sin(t*5+j))
            bend=-76+36*(j-3)*.65+13*sin(18*t+j*.8);w=7+10*kick(p)
            stream=f'M-210 -91Q-60 {-109+14*sin(16*t+j)} {length-193} {bend}'
            z+=g(line(stream,K,w+6)+line(stream,ORCHID if j%2 else CAN,w)+line(stream,PET if j%3 else Y,3),op=.17+.69*burn(t))
            z+=g(shard(PET if j%2 else ACID),-172+354*p,-88*(1-p)+p*bend,.24+.77*kick(p),.6,12*sin(j),kick(p))
            z+=g(spray(11,19+j,p,[PET,ORCHID,ACID,HI],85,.48,-35,60,gravity=36,scale=1.8),32+112*u,bend,op=glow(p)*burn(t))
        return z+g(flare(ACID),-189,-89,.91+kick(t),.77,-15,.72*q)
    if k in ['AxleWake','VoltWake']:
        wing=k=='VoltWake';a=kick(t);edge=ACID if wing else SN
        if wing:
            for d in [-1,1]:
                z+=g(jag(-317,-74,31,-38,7,ACID,t,d,31),sy=.84+.14*d,op=glow(t))
                for j in range(5):
                    v=(t*2+j*.2)%1
                    z+=g(feather(edge if j%2 else LILAC),-59-249*v,-74-71*d*kick(v),-1.97*(1-v),d*(.56+v),-8*d,kick(v))
        else:
            for j in range(3):
                z+=g(ring(26,26,DARK,7)+ring(25,25,HOT2,5)+arc(0,0,23,t*1130+120*j,112,HI,5)+arc(0,0,19,t*1130+120*j,86,GILT,5),-34+j*39,-21,op=.84)
        for j in range(7):
            p=(t*3.6+j/7)%1
            z+=g(shard(ACID if wing else BRASS),-178*p,-6-32*kick(p)*(.45+.11*j),-2.3*p,.57*(1-p),15*sin(j+t),kick(p))
        z+=g(spray(18,14,t,[HI,BRASS,RED],250,.36,165,204,28,1.42),-43,-9,op=q)
        return g(z,op=.5+.49*a)
    if k=='BaffleBox':
        for d in [-1,1]:
            for j in range(4):
                v=clamp(t*1.5-.14*j)
                z+=g(arc(0,0,43,-81,162,GILT if j%2 else HOT,7)+arc(0,0,39,-74,144,W,3),d*192*jet(v),-28,d*(.71+.57*v),.4+.3*v,0,kick(v))
            for i in range(12):
                v=clamp(t*1.84-.068*i)
                height=64*(.37+.74*cos(i*.86)**2)*kick(v)
                z+=g(rect(-5,-height,10,height,FIRE)+rect(-4,-height,8,6,HI),d*(i*16+24),-8,op=kick(v))
        return z+g(spray(22,34,t,[HOT,W,GILT],205,.39,-163,-13,71,1.9),0,-61)
    if k=='KiteBlade':
        a=clamp(t/.52);yy=-602+556*a*a-108*kick(clamp((t-.52)/.48)); peel=clamp((t-.39)/.61)
        z=path('M-4 -639H10L2 -31L19 -95L-3 -3L-19 -81L-9 -59Z',T,4)+line('M-1 -630L3 -12',W,3)
        z=g(z,op=.86*burn(1.3*t))
        for d in [-1,1]:
            z+=g(line('M-76 -630Q38 -443 -25 -253L61 -29',ORCHID,13)+line('M-77 -632Q38 -443 -25 -253L61 -29',W,3),s=d,sy=1,op=q)
            for j in range(6):
                v=(t+.18*j)%1
                z+=g(path('M0 -19L19 -3L21 -8L24 17L4 12L14 5Z',F if j%2 else GILT,3),d*(59+19*sin(10*v)),-624+596*v,d,1,134*v,kick(v)*q)
            z+=g(shard(PET,W),d*71*jet(peel),-88-92*kick(peel),1.57,.91,74*d+peel*94,kick(peel))
        z+=g(kite(t),sin(9*t)*14,yy,.62+.53*release,.84+.17*release,24*sin(6*t)+peel*67,burn(t))
        return z+g(spray(31,40,t,[PET,ORCHID,GILT],131,1,-165,-15,68,1.67),0,-57,op=.28+.72*kick(t))
    if k=='LyraHarp':
        z=''
        for j in range(4):
            v=(t*4+.25*j)%1
            x=-12-104*v;top=-202+62*v+27*sin(5*pi*t+j)
            z+=g(path(f'M{x} 0Q{x+57} -68 {x} {top}Q{x+88} -111 {x+11} -12Z',TEAL,4)+line(f'M{x+4} -6Q{x+88} -108 {x+6} {top}',FOAM,4),op=.45*kick(v))
        for j in range(5):
            xx=32-j*17; y=-201-24*sin(t*24+j*.81)+abs(2-j)*23
            curve=f'M{xx} -8Q{xx+27*sin(t*45+j)} -88 {xx} {y}'
            z+=line(curve,LAGOON,8)+line(curve,HI if j%2 else BONE,3)
            z+=g(star(HI),xx,y, .44+.32*abs(cos(t*18+j)),a=j*29+t*244)
        z+=g(surf(t*4%1),-24,-145,.84,.76,9*sin(t*24))
        z+=g(surf((t*5)%1),-3,-22,1.06,1,8*cos(t*28))
        z+=g(arc(0,0,116,-63,126,AQUA,13)+arc(0,0,116,-64,128,HI,5),-43,-105,.69+.07*sin(t*26),1)
        return g(z,s=.79+.21*jet(7*t),sy=.55+.45*jet(7*t),op=.84+.16*kick(t))
    if k=='LyraSplash':
        for d in [-1,1]:
            for j in range(5):
                v=clamp(1.29*t-j*.066);x=d*(124-24*j)
                z+=g(surf(v),x,-8-(140-12*j)*kick(v),.59*d,.97,14*d*(1-v),.76*burn(v))
                z+=g(path('M-13 2L-29 -184L-14 -150L-9 -255L11 -98L12 -130L24 -14Z',AQUA,5)+path('M0 -5L-17 -154L-3 -99L-8 -198L11 -16Z',HI),x,-6,d*.81, .11+.89*kick(v),d*(21*v-9),burn(v))
        return z+g(spray(34,324,t,[HI,BONE,FOAM],226,.91,-149,-35,119,1.87),0,-131,op=.33+.65*kick(t))
    if k=='LyraTail':
        a=clamp(1.34*t)
        for d in (-1,1):
            for j in range(3):
                v=clamp(1.34*t-.13*j)
                z+=g(surf(v),d*(63+534*jet(v)),-24-25*j,d*(1.5+.3*j),.8+kick(v),-8*d,kick(v))
        z+=g(fluke(),0,-49-94*kick(a),.48+.67*release,.38+.77*kick(a),-12+22*release,burn(t))
        return z+g(spray(40,20,t,[FOAM,HI,AQUA],511,.5,-153,-22,62,2.2),0,-67,op=glow(t))
    if k=='VoltBolt':
        z=g(rect(-96,-630,192,620,VLT),op=.23*q)
        for d in [-1,1]:
            z+=g(line('M-92 -637L-75 -32',ACID,6)+line('M-91 -637L-74 -32',K,2),s=d,sy=1,op=q)
            for j in range(5):
                v=clamp(t*1.59-.1*j)
                z+=g(feather(Y if j%2 else LILAC),d*(79-26*sin(pi*v)),-596+542*jet(v),d*.71,1.2,d*84,kick(v))
        z+=g(jag(0,-641,0,-6,15+14*kick(t),ACID,t,6,70,10),op=.26+.71*q)
        z+=g(flare(W),0,-590+555*min(1,t*2.16)**1.5,2,.95,48,glow(t))
        return z+g(spray(22,293,t,[Y,W,LILAC],143,.84,-160,-20,16,1.8),0,-52)
    if k=='VoltCurtain':
        z=g(rect(-252,-477,506,476,VLT),op=.09+.26*kick(t))
        for j in range(7):
            v=clamp(1.62*t-.09*j);x=244-466*jet(v);y=-427+j*60
            z+=g(path('M-25 -34Q74 -18 161 -52L120 -24L287 -34L217 3L291 -2L61 34L-37 19Z',VLT,6)+path('M-37 -18L124 -34L84 -22L206 -26L101 7L125 0L21 23Z',LILAC)+line('M-23 3L81 -23L53 -9L232 -29',W,4),x,y,op=.73*burn(v))
            z+=g(feather(Y),x,y,-1.41,.61,32,glow(v)*burn(t))
        z+=g(jag(-205,-468,-211,-4,15,Y,t,2,32,9),op=.47+.5*q)
        return z+rect(-254,-474,7,474,W)
    if k=='VoltSafe':
        z=g(rect(-248,-171,496,342,D),op=.67)+g(rect(-248,-171,496,342,RED),op=.26)
        z+=oval(0,0,245,168,'#123339')+ring(243,167,SEA,10)+ring(237,160,HI,3)
        for j in range(8):
            x,y=polar(45*j,207-30*(2*t%1))
            z+=g(arrow('#96ffdf'),x,y*.67,1.06,.83,180+j*45)
            z+=g(arc(0,0,223,j*45+90*t,27,SEA,5),sy=.665)
        return g(z,op=.78)
    if k=='VoltApron':
        return g(rect(-251,-95,502,190,D),op=.61)+g(rect(-251,-95,502,190,RED),op=.27+.16*t)+g(jag(-242,0,242,0,7,ACID,t,7,34,12),op=.5+.34*t)
    raise KeyError(k)

def exitcue(t,k):
    role=next(x for x in ('Ink','Axle','Baffle','Kite','Lyra','Volt') if k.startswith(x))
    phase=k[len(role):];c,b=palette(role+('Jet' if role=='Ink' else 'Drop' if role=='Kite' else 'Slide'))
    p=jet(t);q=burn(t);z=''
    if phase=='Gap':
        for d in [-1,1]:z+=g(arrow(c),d*(48-18*t),0,-d*.7,.83)
        return z+(g(feather(c),s=.61) if role=='Volt' else jumpcue(c))
    if phase in ('Fade','Hit'):
        hit=phase=='Hit';cx=68 if hit else 119
        for j in range(5):
            a=72*j+13*t;dx,dy=polar(a,cx*(.44+.49*p))
            if role=='Ink':item=path('M-17 0Q-3 -3 2 -12Q18 -6 11 4Q5 12 -17 0Z',c,3)
            if role=='Axle':item=arc(0,0,19,13,124,BRASS,5)+arc(0,0,22,48,51,W,3)
            if role=='Baffle':item=comb(t,GILT,3)
            if role=='Kite':item=poly([(-23,-12),(22,-8),(-7,15)],c,3)
            if role=='Lyra':item=path('M-24 3Q3 -1 6 -13Q24 9 10 10Q-2 2 -24 3Z',FOAM,3)
            if role=='Volt':item=g(feather(ACID),s=.41)
            z+=g(item,dx,dy*(1 if hit else .31)-(.0 if hit else 46*kick(t)),q,.9,a+76*t,.81)
        return g(z+spray(11,181,t,[c,b,W],cx,.88 if hit else .26,gravity=6,scale=1.27),op=.95*q+.02)
    out=phase=='Out';brk=phase=='Break';large=phase=='Phase'
    for d in [-1,1]:
        for i in range(4):
            v=clamp(1.47*t-.105*i)
            x=54+(225 if out else 122)*jet(v);yy=-87-(138 if out else 72)*kick(v)+i*29+v*v*(41 if out else -68)
            if role=='Lyra':
                item=g(surf(v),s=.69) if large else g(note(c,i%2==1),s=1.34)+arc(0,0,42,-41,114,FOAM,4)
            else:item=feather(ACID if i%2 else LILAC)
            z+=g(item,d*x,yy,d*.79,.83,(12-19*i+(140 if out else 57)*v)*d,kick(v))
        z+=g(orbit_arc(133+44*t,118,76+138*p,29+49*p,12,c,K),0,-23,d,d,0,q)
        if brk:z+=g(jag(0,-36,d*(81+49*p),-201,8,c,t),op=q)
    if large:z+=g(fluke(c) if role=='Lyra' else g(feather(ACID),s=1.75),0,-130-126*p,.56,.67,0,kick(t))
    return g(z+g(spray(44 if out else 24,21,t,[c,b,W,K],298 if out else 208,.86,-150,-29,gravity=149,scale=2.39),0,-111),op=burn(.96*t))
def coast():
    for k,(w,h,warn,active,ppu) in hazard.items():
        yield 'Warn'+k,marks(min(13,warn),warn),footprint,ppu,True,-60,(w,h,.5,.5)
        w={'LyraString':120,'VoltDive':200,'AxleSlide':166}.get(k,w)
        yield 'Fire'+k,[1]*active,footprint,ppu,True,-60,(w,h,.5,.5)
    for k,h,r,m,box in [
        ('InkSpray','InkJet',142,54,(433,235,.5,.89)),('AxleWake','AxleSlide',128,58,None),('BaffleBox','BafflePulse',142,50,None),('KiteBlade','KiteDrop',142,51,(238,640,.5,1)),
        ('LyraHarp','LyraString',142,48,None),('LyraSplash','LyraWell',142,53,(332,320,.5,1)),('LyraTail','LyraBreach',128,38,None),
        ('VoltWake','VoltDive',128,45,None),('VoltBolt','VoltRod',142,52,(235,640,.5,1)),('VoltCurtain','VoltWings',142,42,(510,480,.5,1))]:
        yield k,[1]*hazard[h][3],special,m,True,r,box
    yield 'VoltSafe',marks(12,64),special,57,True,-56,(496,342,.5,.5)
    yield 'VoltApron',marks(9,18),special,45,True,-60,(502,190,.5,.5)
    for k in ('Ink','Axle','Baffle','Kite','Lyra','Volt'):
        yield k+'Fade',marks(9,14),exitcue,54,False,127,None
        yield k+'Hit',marks(8,13),exitcue,65,False,764,None
        if k in ('Lyra','Volt'):
            yield k+'Gap',marks(10,20),exitcue,74,True,770,None
            for ph,n,d in [('Break',12,20),('Phase',14,28),('Out',18,38)]:yield k+ph,marks(n,d),exitcue,42,False,165,None

def plans(tag):return list(globals()[tag]())
def make(opt):
    tag,i,dest=opt;row=plans(tag)[i]
    print(row[0],flush=True)
    try:return Sun.bake(row,dest)
    except Exception as ex:print('error',row[0],ex,flush=True);raise
def run():
    from concurrent.futures import ProcessPoolExecutor
    dest=Path(sys.argv[1]);keys=sys.argv[3:]
    for tag in sys.argv[2].split(','):
        fname=here/(tag+'.json');prior={s['key']:s for s in json.loads(fname.read_text(encoding='utf8'))['items']} if fname.exists() else {}
        rows=plans(tag)
        with ProcessPoolExecutor(4) as pool:
            items=list(pool.map(make,[(tag,i,dest) for i,row in enumerate(rows) if not keys or row[0] in keys or row[0] not in prior]))
        prior.update({row['key']:row for row in items})
        data=[prior[k[0]] for k in rows]
        assert len(data)==len(set(i['key'] for i in data))
        fname.write_text(json.dumps(dict(items=data),indent=1),encoding='utf8')
        print(tag,len(data),sum(len(k['steps']) for k in data))


# Action ink stays on the damage pivot. The release strokes can play on a miss.
impact={
'AFracture':(-37,18),'ABorer':(-6,11),'AQuake':(-69,22),'AMeteor':(69,20),
'MReel':(-49,16),'MSteal':(-8,11),'MArc':(-52,18),'MArcFull':(-44,22),'MArcFullPerfect':(-44,24),'MComet':(62,20),
'RBuoy':(-46,15),'RChaseBlade':(-32,12),'RSiegeBlade':(36,19),'RBridgeBlade':(64,18),'RBladeFull':(-14,23),
'RChaseGun':(-9,12),'RSiegeGun':(-3,18),'RBridgeGun':(53,18),'RGunFull':(0,23)}
def seam(t,c,d,depth=70):
    z=''
    for i in range(3):
        v=jet((t+.075-.081*i)*1.9);q=rub(t,.21+.06*i,.86+.045*i)
        z+=g(orbit_arc(176*i+t*250,196,20+22*v,37+21*v,9,c if i!=1 else d,K)+orbit_arc(176*i+13+t*250,154,19+22*v,37+21*v,3,HI,c),-depth+i*39+64*v,0,1,q,8,q)
    return z
def burstline(t,c,d,n=3):
    z=''
    for i in range(n):
        u=clamp(t*1.3-i*.07);q=burn(u);a=(i-(n-1)/2)*20
        z+=g(shard(d if i%2 else c),*polar(a,126*jet(u)),1.23*q,.83*q,a,q)
    return z
def startrail(t,c,d):
    v=jet(t*1.3)
    return (g(path('M-142 -1L-60 -13L-78 -23L-8 -12L-18 -27L14 -9L23 12L-38 23L-29 14Z',d,4)+path('M-119 0L2 -10L-19 0L10 10L-47 8L-36 5Z',c),s=1-.68*v,sy=burn(t))
        +g(ball(W,d),s=.94-.35*v,a=285*v)+g(flare(c),-6,-18,.48,.61,24))
def hitmove(t,k):
    a,m=impact[k];hero=m>=18;big=m>=21
    c,b=(P,C) if k[0]=='A' else (PET,F) if k[0]=='M' else (ICE,CUT)
    if k=='MArcFullPerfect':c=Y
    p=jet(1.66*t);q=rub(t,.24,.88);z=''
    if k=='ABorer':
        z+=g(seam(t,c,b,88),s=.82,sy=.65)+g(shard(P),28*p,0,1.65,q,0,q)
    elif k=='AFracture':
        for i in (-1,1):
            z+=g(Pressure.sweep(t,c,b,.83),0,i*22,1,.64*i,9*i,q)
            z+=g(jag(-22,0,110*p,i*59,6,b,t,h=10,n=4),op=q)
    elif k=='AQuake':
        z+=g(Pressure.drive(t,c,G),40*p,0,1.28,1.14)
        for i in (-1,1):
            z+=g(path('M-122 -31Q-11 -14 74 -65L49 -42L91 -52L26 -20L37 -28L-12 -15L5 -20Z',P,4)+line('M-72 -29Q-10 -25 56 -50',HI,4),24*p,0,1,q*i,12*i,q)
    elif k=='AMeteor':
        z+=g(slice_ring(51,72,13,[A,P,C],t),70*p,0,.72+p*.33,1,127*t,q)
        z+=g(shard(P),13*p,0,2.1,1.97*q,0,q)+g(burstline(t,P,C,5),s=.86)
    elif k[0]=='M':
        z+=g(Live.brush(t,c,F),s=1.11 if hero else .73,sy=-.66 if k=='MReel' else .44 if k=='MSteal' else .9,op=q)
        if k=='MReel':
            z+=g(orbit_arc(-35+257*t,237,105,61,12,U,K)+orbit_arc(-19+257*t,212,104,62,4,W,L),-33,8,1,q,9,q)
            z+=g(arrow(U),-48*p,-44,.62,.7,177,q)
        elif k=='MSteal':z+=g(arrow(Y),61*p,0,.93,q,0,q)+g(shard(PET),-24,0,.86,.74*q,2,q)
        elif k=='MComet':z+=g(startrail(t,Y,F),-33+106*p,0,1.18,.92,-4,q)
        else:
            for i in range(4 if big else 2):
                z+=g(orbit_arc(224+98*t+i*3,113,119+9*i,84+8*i,9,[PET,F,GILT,U][i],K),-33+36*p,54,1,.93,21,q)
            if big:z+=g(startrail(t,U,F),84*p,0,.81,.81,7,q)
            if c==Y:z+=g(crown(),57*p,-62*p,1.16,1.16,35,q)+Live.loose_notes(t,U,Y)
    elif 'Blade' in k:
        z+=g(slash(t,ICE,CUT,hero),s=1.4 if big else 1.03,sy=-1.09 if 'Chase' in k else 1.04)
        if 'Siege' in k:z+=g(burstline(t,CUT,ICE,4),s=1.07)
        if 'Bridge' in k:z+=g(orbit_arc(150+182*t,197,78,106,10,CUT,K),-32,18,.94,q,-22,q)
        if big:z+=g(slash(t,CUT,W),s=-1.12,sy=.55,a=31,op=q)+g(seam(t,CUT,ICE),sy=.86)
    else:
        cross='Chase' in k or 'Bridge' in k
        for d in (-1,1):
            z+=g(tracks(t,hero),0,0,1.12 if big else .87,.62,(22 if cross else 26 if k=='RBuoy' else 4)*d,q)
            if k=='RBuoy':z+=g(arrow(ICE),68*p,26*d,.83,q,2,q)
        if hero:z+=g(seam(t,c,b,34),s=1.09,sy=1.26 if big else .9)
        if big:z+=g(burstline(t,ICE,CUT,3),s=1.24)
    z+=g(blast(t,c,b,10+list(impact).index(k),hero),s=1.06 if big else .89 if hero else .71,sy=.84 if big else .69 if hero else .56)
    return g(z+core(t,c,b,1.08 if big else .92 if hero else .72,hero),a=a)
def gather(t,k):
    gun='Gun' in k;full=k.endswith('Full')
    p=1 if full else smooth(t);z='';rot=t*180
    x=52 if gun else -44;y=3 if gun else 28
    for d in (-1,1):
        c=CUT if d>0 else ICE
        angle=(d*27 if gun else -18)
        if not gun:
            z+=g(orbit_arc(32+rot,84+68*p,73-19*p,53-16*p,5+3*p,c,K),x,y,d,d,0,.82)
            z+=g(shard(c),x+d*(72-44*p),y-d*(31-26*p),1.1*d,.4+p*.17,angle)
        else:
            z+=g(ring(19+10*p,23+10*p,c,5)+ring(14+9*p,17+9*p,W,2),x+d*(42-26*p),y,1,.97,angle)
            z+=g(shard(c),x+15*p,y-d*22*(1-p),.72+.43*p,.42,angle)
        for i in range(4):
            r=1-((.5*i+.57*t+i*.23)%1);a=i*41+rot+190*d
            u,v=polar(a,31+98*r)
            z+=g(chip(c),x+d*u,y+v*.7,.28+.36*p,.26+.38*p,a,1-r*.82)
    if full:
        z+=g(flare(W)+g(flare(ICE),a=69),x,y,.92+.22*cos(2*pi*t),.93,rot)
        z+=g(arrow(ICE),x+49,y,.64,.54,0)+g(arrow(CUT),x-48,y,-.64,.54,0)
    else:z+=g(arc(0,0,46,-93,8+344*p,W,3)+flare(W),x,y,.41+.42*p)
    return z
def sharpen(t,k):
    q=burn(t);p=jet(t*2)
    if k=='FullBladeWind':
        return g(slash(t,ICE,CUT,True),-30+58*p,0,1.62,.87,-17,.88*q)+g(spray(22,164,t,[W,CUT,ICE],214,.31,-201,3,19,1.66),op=q)
    z=flight(t,'GunPierce')
    for d in (-1,1):z+=g(shard(CUT if d>0 else ICE),-219+442*p,31*d*(1-p),1.5,.67*q,-9*d,q)
    return z
def moves():
    for k,(_,n) in impact.items():yield k,marks(min(13,n),n),hitmove,61,False,751,None
    for wep in ('Blade','Gun'):
        yield 'Charge'+wep,marks(17,32),gather,67,True,671,None
        yield 'Charge'+wep+'Full',marks(10,20),gather,67,True,671,None
        yield 'Full'+wep+('Wind' if wep=='Blade' else 'Trail'),marks(11,14),sharpen,54,False,179,(500,148,.5,.5) if wep=='Gun' else None


# Six storyboards. The only full-screen layer is behind floor warnings and fighters.
finalscore={'ACrush':(58,[12,22,38]),'AMatrix':(76,[10,19,28,37,55]),'MTriple':(66,[10,24,44]),'MStars':(80,[10,42,58]),'RFlash':(57,[7,15,24,39]),'RGrid':(73,[7,14,21,31,51])}
arenas=('AMatrix','MStars','RGrid')
def splitbelt(x,y,length,h,c,b,angle=0):
    belt=path('M-101 -9L-81 -15L-30 -10L-36 -14L64 -13L101 -2L62 -3L77 7L22 9L41 6L-61 14L-35 11L-99 13L-79 3Z',K,1)
    belt+=path('M-88 -9L-27 -7L-42 -11L27 -8L68 -9L92 -2L-40 2L-29 -2Z',c)
    belt+=path('M-84 9L19 1L71 -1L12 6L19 4Z',b)+path('M-44 -4L68 -6L3 -3L38 -2Z',W)
    return g(belt,x,y,length/200,h/27,angle)
def deck(t,k):
    m=k[:-5];total,beats=finalscore[m];age=round(t*(total-1));last=beats[-1]
    c,b={'A':(C,P),'M':(F,Y),'R':(ICE,CUT)}[m[0]]
    z='';vis=(.19+.81*jet(age/6))*(1-.94*smooth((age-last-2)/(total-last-4)))
    if m in arenas:
        # An open proscenium with no hit cores. Painted at half-size and projected by the camera.
        for d in [-1,1]:
            side=path('M-451 -255H443L273 -210L331 -210L32 -190L-11 -201L-218 -161L-163 -186L-296 -173L-347 -137L-332 -160L-447 -42Z',I)
            side+=path('M-444 -219L-245 -229L-295 -218L-166 -230L-284 -208L-316 -214L-447 -178Z M-429 -110L-397 -161L-287 -181L-356 -164Z',c)
            side+=path('M51 -232L406 -247L213 -216L271 -231L58 -211Z',b)
            side+=g(dots(14,5,W,8),-422,-224,1,.91,-5,.46)
            z+=g(side,0,-d*41*(1-vis),d,d,0,.81)
        if m=='AMatrix':
            for j,at in enumerate(beats[:-1]):
                v=clamp((age-at+7)/14);u=smooth(v);d=(-1)**j;x=-503+1006*u;y=[67,-56,112,1][j]
                strip=splitbelt(x-154,y,777,57,C,TEAL,-3)
                strip+=g(comb(v,HI,8),x-151,y,1.2,1.45,-7)
                strip+=g(arrow(C),x+60,y-16,1.83,1.51)
                strip+=g(arrow(W),x+21,y-16,1.83,1.51)
                z+=g(strip,s=d,sy=1,op=.95*kick(v)**.53)
            v=clamp((age-39)/16);after=clamp((age-last)/19)
            y0=-270+386*v*v
            z+=g(slice_ring(178,80,25,[C,P,TEAL,W],t)+ring(147,61,HI,6)+ring(47,24,P,9),0,y0,1+after*1.5,1-.66*after,6*(1-v),jet(v)*burn(after))
            for d in (-1,1):
                z+=g(orbit_arc(181+87*after,134,225+163*jet(after),61,18,C,K),0,109,d,1,-7*d,kick(after))
                for j in range(7):
                    z+=g(shard(P if j%2 else C),d*(85+j*55),112-111*kick(after)*(.37+.55*abs(sin(j))),1.4,.53,(-76+15*j)*d,kick(after))
        if m=='MStars':
            # Stadium lights, ball flight and strike. No white-screen flash.
            for d in [-1,1]:
                for j in range(5):
                    z+=g(star(W,4),d*(430-37*j),-187+13*j,.55+.47*abs(cos(t*19+j)),.91,3)
                z+=g(orbit_arc(201+40*t,109,399,114,10,F,K),0,23,d,1,-8*d,.56)
            z+=g(arc(0,0,187,212,121,HI,5),0,83,2,1,0,.46*kick(clamp((age-6)/39)))
            z+=g(splitbelt(0,14,941,95,Y,F,-13),op=kick(clamp((age-37)/13)))
            for j in range(10):
                v=clamp((age-44-j%4*1.5)/17);p=clamp((age-58-j%3)/17)
                dx=-394+88*j+112*(1-v);dy=-246+(317+51*sin(j*4))*v*v
                comet=path('M-173 1L-95 -7L-110 -19L-66 -16L-88 -28L-5 -27L20 -16L30 7L8 28L-54 17L-43 12L-89 13Z',I,4)+startrail(v*.53,U if j%2 else Y,F)
                z+=g(comet,dx,dy,1.12,.95,108+4*sin(j),jet(v)*burn(p))
                z+=g(flare(Y)+g(note(U,j%2==1),28,-12,.64),dx-16*p,dy-89*jet(p),.76+.66*kick(p),.72,-14,kick(p))
        if m=='RGrid':
            after=clamp((age-last)/20)
            for j,at in enumerate(beats[:-1]):
                d=(-1)**j;v=clamp((age-at+6)/8);u=jet(v)
                for i in [-1,1]:
                    angle=(16+5*j)*d; y=(j-1.5)*68+i*12
                    a=ICE if i<0 else CUT
                    if after==0:
                        z+=g(splitbelt(-515+515*u,y,1070*u,13+9*kick(v),a,HI,angle),s=(-1)**(j//2),sy=1,op=.60+.35*kick(v))
                    else:
                        for h in (-1,1):
                            z+=g(splitbelt(h*(232+161*after),y+121*h*after,569*(1-after),16,a,W,angle+21*after),op=burn(after))
            v=clamp((age-42)/9)
            z+=g(slash(after,ICE,CUT,True),-422+529*jet(v),42,5.21,2.4,-9,jet(v)*burn(after))
            for j in range(20):
                x=-395+(j%7)*123;y=-123+(j//7)*112
                z+=g(poly([(-8,-41),(17,22),(-11,8)],ICE if j%2 else CUT)+path('M-6 -33L8 8L-9 4Z',W),x*(1+.33*after),y*(1+.64*after)+66*after**2,.96,1.2,84*j+167*after,kick(after))
        return g(z,op=vis*.92)


    # Local finishers follow the body. The rails stay in the rear plane.
    z=g(splitbelt(9,5,536,91,I,c,-4),op=.44)
    if m=='ACrush':
        for d in (-1,1):
            v=clamp((age-3)/9);cross=clamp((age-12)/12);rebound=clamp((age-24)/14)
            x=318-247*smooth(v)-165*smooth(cross)+157*rebound
            z+=g(splitbelt(d*(x+67),18-104*rebound**2,363,48,C,B,d*(9+44*rebound)),s=1,sy=1,op=.91)
            z+=g(arrow(C)+g(arrow(W),-37,0,.91),d*x,-108*rebound**2,-1.31*d,1.5,(7+48*rebound)*d)
            z+=g(orbit_arc(154+137*t,139,179,108,15,P if d>0 else C,K),0,11,d,.7+rebound*.4,11*d,.86)
    if m=='MTriple':
        for i,at in enumerate(beats):
            v=clamp((age-at+9)/(18 if i!=2 else 28));u=jet(v)
            z+=g(orbit_arc(87+184*u,145,239,90,24,[F,Y,U][i],K)+orbit_arc(97+184*u,110,236,87,7,W,F),46,12,1,(-1)**i*.83,-18+i*13,kick(v)**.65)
            z+=g(startrail(v,Y,F),-133+412*u,-83+63*i-77*kick(v),1.14,.83,17*i-16,kick(v))
            z+=g(note([U,Y,F][i]),-156+155*i,-94+24*sin(t*11+i),.94,1.22,-12+11*i,.31+.69*kick(v))
    if m=='RFlash':
        for i,at in enumerate(beats):
            v=clamp((age-at+6)/(13 if i!=3 else 23));u=smooth(v)
            x=-191+474*u
            z+=g(tracks(v,True) if i%2==0 else slash(v,ICE,CUT,True),x,12*(-1)**i,2.25,1.4,[4,-34,-4,28][i],kick(v)**.6)
            z+=g(orbit_arc(i*120+180*u,69,140,106,8,CUT if i%2 else ICE,K),74,0,1,.92,-12,.4+.48*kick(v))
    return g(z,op=vis)
def endstrike(t,k):
    perfect=k.endswith('Perfect');name=k.removeprefix('Live').removesuffix('Perfect')
    m=name[:-1];j=int(name[-1])-1;last=j==len(finalscore[m][1])-1
    p=jet(1.94*t);q=rub(t,.19,.84);z=''
    ang={'ACrush':[7,159,-66],'AMatrix':[-12,181,7,187,81],'MTriple':[-31,27,-17],'MStars':[-56,-10,108],'RFlash':[1,-36,4,-23],'RGrid':[16,-21,26,-31,-12]}[m][j]
    if m[0]=='A':
        c,b=(P,C) if last else (C,B)
        if m=='ACrush':
            for d in (-1,1):z+=g(shard(C if d>0 else P),d*(53-38*p),20*d,-1.22*d,q,6*d,q)
        else:z+=g(shard(c),81*p,0,1.7,q,2,q)
        if last:z+=g(Pressure.drive(t,P,C),x=23*p)+g(slice_ring(47,71,11,[C,P,TEAL],t),51*p,0,.96,q,18,q)
    elif m[0]=='M':
        c,b=(Y if perfect else PET),F
        z+=g(Live.brush(t,c,b),s=1.12 if last else .84,sy=.69*(-1)**j,op=q)
        z+=g(startrail(t,c,b),51*p,0,.89 if last else .67,.71,3,q)
        if perfect:
            z+=g(Live.loose_notes(t,Y,U),a=-ang)+g(crown(Y),0,-68*p,.93,.95,-ang,q)
            z+=g(slice_ring(68,60,11,[Y,U,PET],t),s=.7+p*.71,a=65*p,op=q)
    else:
        c,b=ICE,CUT
        if last or m=='RFlash' and j==1:
            z+=g(slash(t,ICE,CUT,True),s=1.11,sy=.89)
            if last:
                z+=g(slash(t,CUT,HI),s=-.98,sy=.84,a=59,op=q)
                z+=g(burstline(t,ICE,CUT,4),s=.97,sy=1.32)
        else:
            z+=g(tracks(t),s=.72,sy=.65)
            z+=g(arc(0,0,29+24*p,7+t*220,222,ICE,6)+arc(0,0,29+24*p,242+t*220,105,CUT,5),op=q)
    z+=g(blast(t,c,b,j*5+14,last),s=1.09 if last else .63,sy=.85 if last else .52)
    return g(z+core(t,c,b,1.06 if last else .71,last),a=ang)
def pitch(t,k):
    # Local ball follows Mio, not the camera. The note indicator stays behind her.
    f=round(t*49);u=clamp((f-10)/32);a=clamp((f-42)/7)
    x=76+81*u+293*jet(a);y=-9-248*kick(u)-78*jet(a)
    z=g(startrail(u*.66,Y,F),x,y,.54+.76*jet(u),.58+.69*jet(u),-75+144*u-79*a,.13+.87*jet((f-4)/6))
    z+=g(ring(47,47,K,7)+arc(0,0,46,t*770,242,U,5)+arc(0,0,52,t*770+24,102,Y,4),x,y,op=.91*kick(u))
    return g(z,op=1-.91*a)
def stage():
    yield 'MStarsPitch',[2]*24+[1,1],pitch,52,True,200,None
    for m,(length,beats) in finalscore.items():
        # Every attack and the last frame start on an authored change.
        starts=sorted(set(range(0,length,2))|set(beats)|{length-1,length})
        steps=[b-a for a,b in zip(starts,starts[1:])]
        full=m in arenas
        yield m+'Final',steps,deck,39 if full else 46,True,-82 if full else -14,(889,500,.5,.5) if full else None
        for i,hit in enumerate(beats):
            n=min(13,beats[i+1]-hit+2) if i+1<len(beats) else min(22,length-hit+1)
            for extra in (['','Perfect'] if m=='MTriple' and i==2 or m=='MStars' and i>=1 else ['']):
                yield 'Live'+m+str(i+1)+extra,marks(min(14,n),n),endstrike,61,False,751,None


# Ink signature passes are separate from their ordinary proc. No persistent badge or Roman numeral.
vinyls='KeenEdge ReturnBlade SplitPath ReverseSpin LowAccent TearDown Fireworks Spotlight EchoWall Turntable Coda Endurance'.split()
def record(t,c,d):
    return oval(0,0,51,51,K,4,c)+arc(0,0,42,-75+231*t,99,d,4)+arc(0,0,36,106+231*t,86,W,3)+oval(0,0,21,21,c,4,d)+oval(0,0,6,6,K)
def prism(c):
    return path('M-16 -12L19 -22L5 31Z',c,4)+path('M-9 -11L12 -18L1 -1Z',W)+line('M-13 -11L2 3L17 -20M3 3L4 29',K,2)
def bouquet(v,c,d,rays=9,r=66):
    z=''
    for j in range(rays):
        a=j*360/rays;u=jet(v);x,y=polar(a,r*(.16+.84*u))
        z+=g(chip(c if j%2 else d),x,y+21*v*v,1.09*burn(v),.82,a,burn(v))
        z+=g(star(W),x*1.12,y*1.12+23*v*v,.33*burn(v),.49,a,glow(v))
    return z
def heart(c):
    return path('M0 27L-26 2Q-39 -28 -13 -27Q-7 -27 0 -17Q7 -28 18 -27Q41 -22 26 3Z',c,4)+line('M-20 1L-12 1L-6 -10L1 11L8 -5L12 1H21',HI,5)
def fader(t,c,d):
    return g(ring(44+98*jet(t),21+46*jet(t),K,9)+ring(44+98*jet(t),21+46*jet(t),c,5)+ring(32+93*jet(t),15+41*jet(t),d,3),op=burn(t))
def recordink(t,k):
    j=vinyls.index(k[4:])+32
    c,d=(ICE,CUT) if j<35 else (P,C) if j<38 else (Y,F) if j<41 else (U,VIO)
    p=jet(t*1.64);q=burn(t);u=jet(t);z=''
    if j==32:
        z=g(slash(t,ICE,CUT),s=.91,sy=.56,a=-33)+g(tracks(t),s=.64,sy=.6,a=23)
    if j==33:
        z=g(orbit_arc(49+250*u,164,103,67,17,CUT,K)+orbit_arc(76+250*u,138,106,66,8,ICE,CUT),s=1.18,sy=.94,a=32)
        z+=g(arrow(W),*polar(222+248*u,86),.89,.91,312+248*u)
    if j==34:
        for i in range(6):
            z+=g(prism(CUT if i%2 else ICE),*polar(-69+27*i,29+96*u),.55+.31*q,.89,107+28*i+t*201)
    if j==35:
        for i in range(3):z+=g(orbit_arc(14+i*43+370*t,183,112-i*18,42,14-i*2,c if i!=1 else d,K),7,-5-i*32*u,1,.77,i*14-19)
    if j==36:
        z+=fader(t,c,d)
        for i in (-1,1):z+=g(comb(t,d,5),i*88*p,-23,.97,1.56)
    if j==37:
        for i in (-1,1):z+=g(jag(0,0,162*p,4,7,P,t,h=19,n=6)+jag(53*p,-4,93*p,32,5,C,t,h=8,n=3),s=i,sy=1)
    if j==38:z=g(bouquet(t,Y,F,11,92),a=22*t)+g(note(PET,True),36*p,-53*p,.86,.92,14)
    if j==39:z=g(ring(42+69*p,16+26*p,U,6)+ring(48+71*p,23+27*p,F,4),a=-18)+g(note(Y),-91+67*t,-28,.85,.84,-14)
    if j==40:
        for i in (-1,1):z+=g(note(PET if i>0 else Y),i*109*p,-91*kick(t),.97,.98,19*i+t*84)
        z+=g(ring(62+39*p,23,F,5),sy=q)
    if j==41:
        z=g(orbit_arc(133+271*u,208,108,37,11,U,K)+orbit_arc(162+271*u,155,108,37,5,W,L),-38,1,1.1,1.06,-9)+g(star(Y),78*p,-36,.94,1.31)
    if j==42:
        for i in (-1,1):z+=g(orbit_arc(11+151*t,137,60+82*p,44+51*p,14,Y if i==1 else U,K),s=i,sy=i)
        z+=g(comb(t,W,9),s=1.23,sy=1.34)
    if j==43:
        z=g(heart('#38f7a5'),14,-48*u,.91,.91,0)
        for i in (-1,1):z+=g(rect(-15,-5,30,10,U)+rect(-5,-15,10,30,U),i*50,-37*u-15*i,.74,.78,0)
    return g(z,op=q)+g(spray(13,j,t,[c,d,HI],128,.58,gravity=9,scale=1.31),op=.66*q)
def signature(t,k):
    j=int(k[3:]);p=jet(1.53*t);u=jet(t);q=burn(t);v=kick(t);z=''
    for side in [-1,1]:
        s=side;i=(s+1)//2
        if j==1:
            a=clamp(t*1.28-.22*i)
            z+=g(ring(51+82*jet(a),53+66*jet(a),K,10)+ring(51+82*jet(a),53+66*jet(a),[C,P][i],6)+arc(0,0,65+59*jet(a),-152+126*a,95,HI,4),s*32,0,.87,.89,-17*s,glow(a))
        elif j==2:z+=g(jag(-126,7,127,-9,7,C,t,i,24,7)+g(arrow(P),125,-8,.88),4,41+52*p,s,s,0) if s==1 else g(jag(-126,7,127,-9,7,C,t,i,24,7)+g(arrow(P),125,-8,.88),0,-41-52*p,s,s)
        elif j==3:
            z+=g(arc(0,0,76+48*t,26-201*u,99,C,8)+arc(0,0,66+48*t,30-201*u,69,HI,3),s=s,sy=s*.65,a=-12)
            z+=g(arrow(Y),14-90*u+i*34,-52,-.91,.86,-8)
        elif j==4:
            for n in range(3):
                a=jet((t-.11*n)*1.4)
                z+=g(path('M-26 7L-10 -6L29 -7L17 5Z',P if s>0 else C,3),s*(58+13*n),6-29*n-74*a,s*.86,.88,0,.41+.59*a)
            z+=g(note(Y),s*91,-52-78*u,.75,.87,14*s)
        elif j==5:
            a=clamp(1.44*t-i*.31)
            z+=g(fader(a,P if i else C,W),0,-i*35*jet(a),1.22,.76,0,.28+.72*kick(a))
            z+=g(arrow(P),s*62,-22-54*p,.72,.77,-90)
        elif j==6:
            for n in range(3):z+=g(feather([C,W,P][n]),-58-107*p+n*29,s*(14+21*n+31*p),-.78,s*.7,22*s)
        elif j==7:
            z+=g(path('M-23 -9L-8 -11L24 -32L17 33L-10 12H-23Z',P,4)+oval(22,0,9,33,K,4,Y)+oval(21,0,6,17,C),62*p,s*46,1,1,29*s)
            z+=g(arc(0,0,33+57*p,-22,48,Y,7),68*p,s*45,1,1,31*s)
        elif j==8:z+=g(record(t,P if s>0 else C,W),s*(73+81*p)*cos(t*5),s*83*sin(t*5)-9,.67,.47,310*t*s)
        elif j==9:z+=g(jag(-63,34,20,-125*p,10,Y,t,i,22,5)+g(flare(W),20,-125*p,.77),s*58,-11,s,1)
        elif j==10:z+=g(path('M-114 -12L-63 -23L-88 -38Q-21 -38 -7 -27L-28 -49Q66 -43 108 -6Q34 3 -114 -12Z',FIRE,5)+path('M-51 -20L-17 -12L-3 -29L67 -19L97 -7Z',Y),37*p,s*35,1,s*(.71+.28*v),17*s)
        elif j==11:z+=g(surf(t,1,SEA),98*p,-s*24,.82,s*.7,-9*s,.87)
        elif j==12:
            z+=g(ring(43,43,F,7)+ring(34,34,Y,5)+''.join(g(chip(H),*polar(b,41),.61,.94,b+61) for b in range(0,360,36)),s*89*p,-21,.87,.89,411*t)
            z+=g(spray(13,111+i,t,[H,Y,W],88,.56,-168,-18,32,1.5),s*93*p,0)
        elif j==13:
            for n in range(3):z+=g(arc(0,0,116+13*n,194+57*u,94,[PET,U,Y][n],8),0,32,s,1,4*s)
            z+=g(flare(W),s*100,-75*u,.75,.88,17)
        elif j==14:
            z+=g(ring(48+49*p,59,F if i else U,7)+ring(55+47*p,65,Y,3),s*47,0,.91,1,41*s)
            z+=g(note(PET,i),s*108,-49*v,.71,.76,16*s)
        elif j==15:
            for n in range(3):
                wave=f'M-162 0Q-64 {35*sin(t*13+n)} 0 0T162 0'
                z+=g(line(wave,K,8)+line(wave,[U,F,Y][n],4),0,s*(47+26*p+11*n),1,.8,-6)
        elif j==16:
            ticket=path('M-36 -22H36V-6L29 0L36 6V22H-36V6L-29 0L-36 -6Z',Y,5)+line('M17 -19V18',K,3)+g(note(F),-8,0,.66)
            z+=g(ticket,s*(48+63*u),-92*u+23*s,.81,.82,s*(18+68*t))
        elif j==17:
            for n in range(3):z+=g(oval(0,0,42,10,GILT,3)+oval(0,-6,12,8,PET,2),-22-26*n,s*(24+38*u+n*20),1,.98,s*(22+49*t)-n*22)
        elif j==18:
            for n in range(3):z+=g(arc(0,0,38+33*u+16*n,-33,66,[U,Y,PET][n],6-n),s=s,sy=.81)
        elif j==19:
            z+=g(orbit_arc(281+123*t,118,95,118,11,SEA if i else Y,K),0,-41,s,.72,-57*s)
            z+=g(star(W),s*(60+25*v),-125*u,.67,.82,18)
        elif j==20:
            z+=g(star(Y,4),s*77,-31*p,.98+v,1.19+v,s*23)
            z+=g(feather(U),s*123,-54*u,s*.78,.68)


        elif j==21:
            for n in range(5):
                slab=poly([(-21,-11),(15,-12),(24,5),(14,11),(-24,10)],P if n%2 else U)+line('M-14 -6H8',HI,3)
                z+=g(slab,s*(32+n*12+65*p),-12+(n-2)*29-58*v+39*t*t,.97,.73,s*(n-2)*(16+88*t))
        elif j==22:
            z+=g(line('M-142 0H136',K,12)+line('M-143 0H134',C,6)+line('M-135 0H127',HI,2)+g(arrow(P),116-85*p,0,-1,1),0,0,1,1,s*(28-14*p))
        elif j==23:
            z+=g(fader(t,P,C),0,s*12,1.12,.79,0)
            z+=g(path('M-8 -81L5 2L1 6L-16 -80Z',A,4)+oval(-11,-81,14,19,P,4),49*s,8,1,1,s*(54-61*p))
        elif j==24:
            z+=g(line('M-93 -12Q-28 -49 96 -27M-96 -2Q-28 -39 99 -17M-99 10Q-28 -26 102 -5',U,4),0,43*s,1,-s,0)
            if i:
                for n in range(3):z+=g(note([U,Y,F][n]),-97+79*n+36*u,-44-19*v-16*n,.79,.88,n*15-19)
        elif j==25:
            for n in range(5):
                z+=g(comb(t+n*.07,[F,Y,U][n%3],3),s*(63+n*21),-42-(n%2)*23*v,.67,.92+1.22*v,s*12)
                z+=g(star(W),s*(63+n*21),-76-37*v-14*sin(n*4),.49,.59,27*s)
        elif j==26:
            for n in range(2):
                z+=g(orbit_arc(21+290*t*(-1)**n,143,208-66*n,98-22*n,17,ICE if n else CUT,K)+orbit_arc(28+290*t*(-1)**n,91,210-65*n,99-22*n,6,HI,ICE),0,8,s,s,11-37*n)
        elif j==27:
            for n in range(4):
                a=(1.27*t+.21*n)%1
                z+=g(shard(CUT if n%2 else ICE),-143+287*a,(-79+158*a)*s+17*(n-2),1.42,.58,28*s,glow(a))
            z+=g(line('M-140 -76L140 76',HI,3),s=1,sy=s,op=.48)
        elif j==28:z+=g(slash(t,ICE if i else CUT,W),s*(28+66*u),-7,1.24,.89,-57,1-.34*i)
        elif j==29:
            for n in range(4):
                a=s*(9+16*n);z+=g(shard(CUT if n%2 else ICE),*polar(a,36+126*jet(t*(1+.17*n))),1.33,.58,a)
        elif j==30:
            z+=g(path('M-14 -30H15V25L21 27V34H-15Z',CUT,5)+rect(-8,-25,17,42,K)+''.join(rect(-6,-21+n*9,13,6,GILT) for n in range(4)),66*s,-88*v+14*s,1,1,s*(16+140*t))
        elif j==31:
            z+=g(path('M-126 -5L-68 -13L-72 -5L-23 -13L-2 6L-81 2L-70 7Z',ICE,4)+line('M-109 -4L-26 -6',W,4),0,0,s,1,19)
            z+=g(jag(0,19,1,109,7,CUT,t,i,17,5),0,0,1,s,19)
        elif j==32:
            for n in range(4):
                angle=n*45+13+24*t
                z+=g(path('M40 0L75 -16L66 -8L152 0L66 7L74 17Z',ICE if n%2 else CUT,4)+line('M52 0H135',HI,4),0,0,s,s,angle)
        elif j==33:z+=g(orbit_arc(91+354*u,135,130,95,17,ICE,K)+orbit_arc(95+354*u,119,116,88,6,CUT,K)+g(feather(W),72,-73,.74,.83),0,2,s,s*.8,-24+108*u)
        elif j==34:
            for n in range(4):
                z+=g(prism([LILAC,CUT,ICE,W][n]),(44+80*u)*s,-94+59*n+58*t*t,.97,1.41,14+87*n+192*t*s)
        elif j==35:
            z+=g(record(t,P,C),0,-67,.94,.43,12*s) if i else ''
            z+=g(orbit_arc(27+390*t,126,151,77,12,C if i else P,K),0,-34,s,s,-16)
        elif j==36:
            for n in range(6):
                z+=g(comb(t+n*.06,C if n%2 else P,3),s*(36+21*n),-19-20*v,.93,1+2.31*abs(sin(n+9*t)),-22*s)
            z+=g(orbit_arc(185+67*t,95,172,92,11,Y,K),s=s,sy=.84)
        elif j==37:
            for n in range(3):
                z+=g(poly([(-11,2),(-4,-25),(9,-42),(21,7),(11,15)],K,4,P)+line('M14 -6L9 -27L2 -18',HI,4),s*(43+41*n),-41*v+17*sin(n),s,1.37,s*(24+110*t))
            z+=g(jag(17,1,163,27,5,C,t,i,h=21),s=s,sy=1)
        elif j==38:
            z+=g(bouquet(t,F,Y,9,64),s*78,-82*u,1,1,s*17*t)
            z+=g(bouquet(clamp(1.29*t-.25),U,Y,7,51),s*123,-31*u,.82,.81,s*13*t)
        elif j==39:
            z+=g(orbit_arc(15+245*u,155,146,60,11,Y,K),0,0,s,s,-18)
            for n in range(4):
                x,y=polar(n*40+224*u,121)
                z+=g(star(F if n%2 else U,4),x*s,y*.56*s,.82,.84,t*83)
        elif j==40:
            z+=g(comb(t,F,8),s*122,-61,1.23,1.34,90)
            z+=g(note(U,i),s*(118-73*abs(2*t-1)),-37-69*abs(2*t-1),.97,.92,47*s*(t-.5))
            z+=g(arrow(Y),s*(108-44*abs(2*t-1)),-16,-s*.71,.68,11)
        elif j==41:z+=g(orbit_arc(42+226*u,149,128,54,13,U,K)+orbit_arc(56+226*u,71,133,55,5,Y,K),-21,-14,s,s,-13)
        elif j==42:
            for n in range(3):z+=g(orbit_arc(12+56*n+116*t,79+18*n,93+36*n,74+18*n,11,[Y,U,F][n],K),s=s*(.47+.6*p),sy=s*(.52+.53*p))
            z+=g(comb(t,Y,6),148*p*s,0,1.1,1.65,11)
        elif j==43:
            z+=g(line('M-94 0H-57L-39 -22L-19 18L-8 0H56',K,12)+line('M-94 0H-57L-39 -22L-19 18L-8 0H56','#37ff93',7),s*95,-23-47*p,s*.76,.84,0)
            z+=g(heart(U),s*(69+26*p),-89*u,.54,.54,12*s)
    return g(z,op=q)+g(spray(8,j,t,[U,W],144,.49,gravity=14,scale=1.17),op=.51*q)
def bonus():
    for i,name in enumerate(vinyls):
        n=[16,18,16,17,19,17,19,16,20,16,22,22][i]
        yield 'Proc'+name,marks(min(12,n),n),recordink,52,False,689,None
    for i in range(1,44):
        n=12 if i in (4,14,18,27,29) else 21 if i in (13,16,19,24,25,38,42,43) else 16
        yield f'Max{i:02}',marks(10 if n==12 else 12,n),signature,49,False,698,None
# ENTRY
if __name__=='__main__':run()
