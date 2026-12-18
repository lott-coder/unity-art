"""BACKBEAT / CITY LIVE. Offline vector cels. All distances in hundredths of one game unit."""
import sys,io,math,json,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
wd=here.parents[1]
sys.path[:0]=[str(wd/'源件'),str(wd/'二版/源件')]
from Ink import K,I,C,B,W,P,A,O,G,R,HOT,D,SN,SV,M,T,g,line,path,oval,rect,star,dots,spray,ray,polar,clamp,Random,sin,cos,pi,radians,ceil,orbit_arc,Image,resvg_py
from Pressure import ease,rub,blast,core,rim,ring,slice_ring,chip
from PIL import ImageDraw,ImageFont
F='#ff51ab';PET='#ffa0e2';L='#8d63ff';V='#402272';U='#aeffea';J='#13e3c0';Y='#fff154';H='#ff9c27';RED='#ec193a';S='#932452';VLT='#5433c1';FIRE='#ff4528'
# Explicit states on the action clock. Keep UI and hit timing separate.
def arc(x,y,r,fromDeg,length,c,w=4):
    a,b=polar(fromDeg,r);d,e=polar(fromDeg+length,r)
    return line(f'M{x+a} {y+b} A{r} {r} 0 {int(abs(length)>180)} {int(length>0)} {x+d} {y+e}',c,w)
def crown(c=Y):
    return path('M-26 -21L-8 -9L1 -28L9 -9L25 -22L18 3L-19 5Z',c,4)+path('M-18 -12L-7 -6L2 -18L6 -6L17 -11L10 -2L-10 0Z',W)
def note(c=F,double=False,fill=True):
    z=path('M-6 6L-2 -24Q9 -25 20 -13Q12 -12 6 -14L3 14Q0 25 -14 22C-29 18 -21 5 -6 6Z',c,4)
    if not fill:z+=oval(-10,14,6,3,K)
    z+=path('M-1 -21L10 -17L2 -17L0 1Z M-16 12L-10 9L-7 10L-14 14Z',W)
    if double:
        z=path('M-14 5L-12 -21L21 -28L18 10Q14 20 3 17Q-9 11 7 4L10 4L13 -15L-4 -12L-6 16Q-12 26 -24 19Q-32 9 -14 5Z',c,4)
        z+=path('M-10 -19L18 -25L17 -22L-10 -16Z M-22 11L-16 9L-14 10L-20 14Z M3 10L8 7L11 8L5 12Z',W)
    return z
def ball(c=W,sub=F):
    z=oval(0,0,25,25,c,4)+path('M-24 1Q-17 20 12 17Q24 11 24 1Q24 25 1 25Q-20 23 -24 1Z',sub)
    for d in (-1,1):
        z+=g(line('M10 -21Q-2 3 14 20',K,2.4)+line('M5 -13L12 -11 M2 -5L10 -3M1 3L9 2M4 12L12 8',S,2.9),s=d,sy=1)
    return z
def arrow(c=W):
    return path('M-22 -14L1 -11L22 1L0 15L-22 14L-3 0Z',c,3)+path('M-14 -10L-3 -9L13 0L-3 -4Z',W)
def charge(t,k):
    apai=k in ('ChargeApai','ChargeFull')
    c,sub=(P,G) if apai else (U,F)
    a=4*pi*t;v=rub(t,.26,.98)
    if k=='BeatPrep':
        d=24+59*(1-t);z=g(path('M-80 -7L-24 -11L-11 -6L7 -10L15 -8L78 -6L71 4L10 5L-5 11L-68 7Z',I,2)+line('M-68 1L71 -1',VLT,3),op=.79)
        for s in [-1,1]:
            z+=g(path('M-12 -26L-6 -19L-12 -18L-12 14L-6 19L-15 21L-21 -2Z',SN,3),s=-s,sy=1)
            z+=g(note(F if s>0 else U,False,False),s*d,-10*(1-t),.86,.86,-s*12)
        return z+g(star(W,2),s=.39+.16*t)
    if k in ('BeatOpen','ChargePerfect','BeatSweet'):
        gain=1.0 if k=='BeatOpen' else 1.15
        q=1 if k!='BeatSweet' else v
        z=g(path('M-48 -23L-27 -17L-15 -36L4 -28L24 -40L30 -15L49 -20L42 -2L51 10L26 12L13 30L-15 28L-27 13L-52 17L-39 -1Z',V,5)+arc(0,-3,33,-155,302,U,4),op=.96)
        for j in (-1,1):
            z+=g(arrow(U),j*(55-12*t),0,-j*.75,.76,0,q)
            z+=g(star(Y,2),j*(33+sin(a)*4),-22,.48+.14*cos(a))
        z+=g(note(Y,True),s=1.01+.07*sin(a))
        if k=='ChargePerfect':
            # Held unconditionally on the final cel of charge/32. Keep the crown lit.
            z+=g(crown(),-3,-31,.89)
            z+=path('M-39 19L-34 30L-10 37L-1 44L9 37L34 30L39 19L27 23L-2 31L-30 24Z',U,3)
        if k=='BeatSweet':
            z+=g(slice_ring(50,23,9,[U,Y,F],t),s=1.05+t*.6,sy=1+t*.6,a=-21,op=q)
            z+=spray(18,111,t,[F,U,W,Y],105,.54)
        elif k=='BeatOpen':
            z+=g(rect(-39,31,78,8,K)+rect(-37,33,74*(1-.98*t),4,U))
        return g(z,s=gain*(1+.26*t if k=='BeatSweet' else 1),op=q)
    if k=='BeatClose':
        # Open the centre so that a valid last-tick attack still reads above these two scraps.
        z=''.join(g(note(SV,False,False),s*(41+31*t),24*t*t,.69,.69,15*s+39*s*t) for s in (-1,1))
        z+=g(line('M-23 1H-12L-14 7L-8 6M6 -5H13L12 0H25',SN,4),s=.96+t*.24)
        return g(z,op=v)
    if k=='ChargeRelease':
        return g(slice_ring(69,29,10,[Y,W,F],t),s=.8+ease(t),sy=.8+t,a=-24,op=v)+g(spray(22,311,t,[Y,W],121,.76),op=v)
    full=k in ('ChargeFull','ChargeLate')
    p=1 if full else t
    z=oval(0,0,35,35,I,4)+ring(32,32,VLT,3)
    if full:
        c=P if apai else H
        z+=g(path('M-21 -24L-45 -21L-29 5L-51 2L-29 24L-17 13L-41 -3L-25 -2Z M22 -27L52 -19L29 -1L50 -2L29 18L20 5L34 -9L23 -6Z',c,3),s=1+.05*sin(a))
    for j in range(8):
        z+=arc(0,0,32,-92+45*j,37,c if j<=int(p*7.99) else V,6)
    ink=path('M-16 25L-6 4L-18 6L-10 -21L6 -15L18 -24L9 -3L20 -5Z',P,3)+path('M-8 -14L-12 1L3 -4L-1 9L11 -8L-3 -5L0 -12Z',W) if apai else ball(W,F)
    z+=g(ink,s=.71+.15*p,a=-26+360*p)
    z+=g(star(W,2),*polar(-90+360*p,33),.43+.21*p)
    return z
# Distinct contact language: seams, double tap, ink crescent, split bat and a pitched baseball.
# axis, size, colour, second colour, imprint
bat={
 'BatJab':(-4,.59,H,F,'tap'),'BatBack':(17,.63,PET,L,'reverse'),'BatLift':(-67,.89,Y,F,'arc'),
 'BatLow':(-3,.81,F,L,'low'),'BatPress':(-11,.71,H,VLT,'tap'),'BatBreak':(-9,.99,H,F,'shove'),
 'BatSweep':(4,.84,PET,L,'arc'),'BatDash':(-7,.70,U,F,'dash'),'BatScoop':(-53,.86,U,L,'arc'),
 'BatAirJ':(31,.73,H,F,'reverse'),'BatAirJJ':(-15,.76,F,L,'arc'),'BatSlam':(83,.87,F,L,'reverse'),
 'BatBounce':(69,.92,Y,F,'reverse'),'BatDive':(76,1.04,Y,H,'heavy'),
 'BatSwing':(-12,.96,H,F,'shove'),'BatCharge':(-10,1.06,H,L,'heavy'),'BatPerfect':(-17,1.11,Y,F,'perfect'),
 'BatBeat':(-70,.98,U,F,'moon'),'DriveCharge':(-6,1.12,P,O,'thump'),'DriveRush':(-10,1.02,P,B,'dash'),
 'BatSlide':(-35,.99,F,H,'low'),'BatReturn':(-45,.95,F,U,'moon'),
 'DriveO1':(-64,.94,P,A,'arc'),'DriveO2':(-9,.83,C,B,'cross'),'DriveO3':(65,1.06,Y,C,'thump'),
 'BatO1':(-50,.95,H,F,'low'),'BatO2':(3,.84,PET,L,'cross'),'BatO3':(-18,1.04,Y,F,'perfect')}
# The 24 and 44 contacts have a reference point at Z + .18 on the floating victim.
# The illustrated centre follows the contact pose in the character sheets. Recheck when that reference changes.
air_ink={'DriveO2':(51,-68),'DriveO3':(5,-25),'BatO2':(52,-96),'BatO3':(52,-31)}
def brush(t,c,sub,thin=False):
    q=rub(t,.15,.7);p=ease(t*1.7)
    z=path('M-180 -46Q-136 6 -58 -9L-85 -14L-51 -13L17 -24L-7 -11L32 -14L-1 7L9 10L-44 22L-36 15Q-115 37 -166 -20L-151 -17Z',sub,4)
    z+=path('M-163 -28Q-115 9 -21 -7L-40 -5L6 -14L-38 5L-27 7Q-127 26 -163 -28Z',c)
    z+=path('M-129 -6Q-94 8 -22 -2L-67 8L-54 9Q-93 16 -129 -6Z M-162 -13Q-106 40 -53 28Q-127 46 -162 -13Z',W)
    z+=g(dots(10,4,K,4),-112,4,.81,.78,2,.62)
    for i in range(5):z+=g(line('M-3 -5L4 5',W,2.5),-96+11*i,-4-i*.15,.88)
    return g(z,28*p,-22*p,.74+.26*q,q*(.43 if thin else 1),-19*p,rub(t,.19,.64))
def loose_notes(t,c,sub,inward=False):
    z='';p=ease(t);q=rub(t,.52,.96)
    for j,(a,r) in enumerate([(-58,86),(-21,134),(32,107)]):
        d=r*(.18+.82*(1-p if inward else p));x,y=polar(a,d)
        z+=g(note(c if j%2 else sub),x,y,.45*q,.48*q,a*.5-37+112*t,q)
    return z

def contact(t,k):
    a,s,c,sub,mode=bat[k];big=mode in ('perfect','heavy','thump')
    q=rub(t,.21,.73);p=ease(t*2.1)
    z=''
    if mode not in ('tap','dash','cross','thump'):
        z+=g(brush(t,c,sub),sy=-1 if mode=='reverse' else (.7 if mode=='low' else .95))
    if mode in ('dash','thump','shove'):
        for j in [-1,0,1]:
            z+=g(path('M-150 -3L-62 -9L-86 -4L9 -3L20 5L-120 8L-77 1Z',sub,3)+path('M-99 -3L3 0L-125 4Z',W),28*p,15*j,q*(1.04 if j==0 else .74),q,4*j,q)
        if mode=='thump':
            for j in range(2):
                z+=g(oval(0,0,19,66,'none',5 if j==0 else 3,[P,C][j]),38+54*p-23*j,0,1,1.17*q,12,q)
    if mode=='moon':
        z+=g(path('M-137 -39C-110 91 41 82 78 -21C59 89 -146 106 -137 -39Z',U,4)+path('M-125 12Q-33 122 67 7Q-13 125 -125 12Z',F),28*p,-6*p,1,q,-17*p,q)
    if mode=='cross':
        if k=='BatO2':
            z+=g(brush(t,c,sub),s=.71,sy=.54,a=-3)
            z+=g(brush(t,F,W),s=-.71,sy=.72,a=18)
            z+=g(arc(0,0,59,-93,125,H,5)+arc(0,0,67,-83,95,W,2),s=q,sy=q)
        else:
            z+=g(brush(t,c,sub),s=.81,sy=.69,a=3)
            z+=g(brush(t,P,W),s=-.89,sy=.83,a=-29)
    if big:
        z+=g(slice_ring(51,79,16,[sub,c,sub,c],t),s=.68+.51*p,sy=.6+.43*p,a=22+47*t,op=q)
    if mode in ('moon','perfect','cross'):z+=loose_notes(t,c,sub)
    z+=g(blast(t,c,sub,19+list(bat).index(k),big),s=.97 if big else .79,sy=.52 if mode=='low' else .84)
    if mode!='tap':
        z+=g(core(t,c,sub,1.05 if big else .89,big),sy=.66 if mode=='low' else 1)
    else:
        mark=path('M-54 -4L-20 -10L-23 -29L-1 -18L18 -34L16 -15L49 -3L14 8L16 26L-4 13L-19 23L-19 7Z',F,4)+path('M-48 -2L-12 -6L-17 -22L-1 -11L12 -22L10 -9L42 -3L9 5L12 18L0 7L-15 16L-8 2Z',Y)+path('M-42 -1L-5 -4L4 -12L4 -5L34 -2L4 2L-9 8L-3 2Z',W)
        z+=g(mark,s=q,sy=q,a=12*t)
    if mode=='perfect':
        z+=g(ball(),23*p,-12*p,.86*q,.86*q,-50+145*t)
        z+=g(crown(Y),14*p,-48-36*p,q,q,16,q)
        z+=g(note(U,True),76*p,-5-31*p,.65*q,.65*q,16,q)
    if k=='BatBeat':
        z+=g(note(Y,True),6,-6,.75*q,.75*q,55)
        for d in [-1,1]:
            z+=g(note(U if d<0 else F),8+31*p,d*(18+54*p),.5*q,.5*q,55+17*d,q)
    if k=='BatReturn':
        z+=g(arc(-10,0,64,191+102*t,122,H,7)+arc(-10,0,64,191+102*t,122,W,2),s=q,sy=q)
        z+=g(arrow(U),44,-26,1.12*q,.9*q,-9,q)
    if k=='BatO3':
        for d in [-1,1]:
            z+=g(line('M-31 -24L47 -51L84 -4L34 34',K,9)+line('M-31 -24L47 -51L84 -4L34 34',Y,5),26*p,-24*d,1.18,d*.85,9,q)
    if k=='DriveO3':
        for d in [-1,1]:
            z+=g(ray(-33,149,20,C if d<0 else P,True),-18*d,0,-d*q,q,-46,q)
    x,y=air_ink.get(k,(0,0))
    return g(z,x,y,s=s,a=a)
def swing(t,k):
    p=ease(t); q=rub(t,.2,.94)
    if k=='MioTurn':
        z=''
        for j in [-1,1]:
            z+=g(orbit_arc(200+t*103,127,130,54,14,F if j<0 else H,K),s=j,sy=j,op=.75*q)
            z+=g(arrow(Y),j*(43+92*p),-21*j,j*.7,.67,-16,q)
        return z
    d={'BatWind':(-5,.7),'BatWide':(-15,1.13),'BatDown':(78,.92)}[k]
    return g(brush(t*.65,F,H,True),19*p,-12*p,d[1],.82,d[0]-18*p,.77*q)
def fly(t,k):
    p=ease(1.38*t);q=rub(t,.24,.93);z=''
    if k=='WallEdge':
        # Outer boundary remains exactly on the anchor, interior notch faces the arena.
        z=g(rect(-10,-215,10,430,K)+rect(-7,-215,4,430,SN),op=.75)
        for s in [-1,1]:
            z+=g(path('M-9 205L-43 215L-18 184L-36 183L-11 126L-11 151L-4 135L-4 205Z',VLT,3)+path('M-38 210L-13 188L-21 189L-11 176L-11 203Z',U),sy=s)
            for j in range(3):
                z+=g(arrow(U),-21,96*s-j*18*s,-.45,.48,0,.57+.38*sin(2*pi*t+1.3*j))
        return z
    if k=='FlyWall':
        z+=g(path('M-10 -115L3 -103L5 -35L12 -12L6 8L9 116L-4 96L-7 111L-8 31L-16 18L-8 -14Z',L,4)+path('M-6 -103L2 -69L-1 36L3 75L-6 99L-9 20L-4 2Z',U),sy=.67+.42*p,op=q)
        # A rebounding enemy can land facing either way. Compress vertically, then spring open.
        for j in [-1,1]:
            z+=g(path('M-8 -11L-22 -43L-17 -48L-33 -81L-8 -62L-14 -57L0 -35L11 -65L34 -74L22 -42L26 -32L9 -10Z',U,4),0,-12*j*p,1,j*(.60+p*.67),0,q)
            z+=g(arrow(W),1,-j*(49+72*p),q,.85*q,-90*j,q)
            z+=g(line('M-28 -52Q2 -60 27 -52M-20 -63H21',VLT,5),0,-34*j*p,1,j,0,q)
            z+=g(arc(0,0,44,-54,108,L,6)+arc(0,0,39,-52,104,U,4),0,0,j*(.26+p*1.08),1.15,0,q)
            z+=g(blast(t,U,VLT,58),s=.52*j,sy=.61,op=.82)
    else:
        z+=g(slice_ring(74,42,16,[F,H,U,F],t),s=.65+p*.57,a=-36,op=q)
        for d in [-1,1]:z+=g(arrow(H if d<0 else U),d*(25+87*p),-9,-d*q,.91*q,0,q)
        z+=g(blast(t,H,F,73),s=.83,sy=.74)
    return z+core(t,U if k=='FlyWall' else H,VLT if k=='FlyWall' else F,.89)
# Behind the characters. Three angled panels are printed and then pulled away.
def superbed(t,k):
    mio=k=='MioSuper'
    n=round(t*60)
    voice=(F,H) if mio else (C,P)
    seg=0 if n<18 else 1 if n<38 else 2
    a,b,c=[(0,8,18),(18,24,38),(38,44,60)][seg]
    co,sub=voice if seg!=1 else voice[::-1]
    u=clamp((n-a)/(b-a));v=clamp((n-b)/(c-b));amp=.12+.88*(ease(u)*(1-v**2))
    m=.81+.19*ease(u);z=''
    plate=path('M-329 -46L-244 -70L-276 -82L-105 -76L-68 -87L101 -64L171 -87L149 -66L315 -74L251 -28L326 -33L266 -1L306 3L194 28L292 47L73 50L-11 86L3 58L-239 76L-196 54L-335 52L-283 19L-307 5L-260 -23Z',I,8)
    plate+=path('M-310 -40L-215 -69L-98 -67L-142 -57L-82 -60L-237 -40L-206 -48Z M113 38L286 23L230 40L159 45L148 41L74 55Z',co)
    plate+=path('M-254 60L-74 44L-201 68L-171 59Z M-152 -50L84 -65L23 -55Z M154 -58L321 -83L204 -45L231 -62Z',sub)
    for j in [-1,1]:
        plate+=g(dots(12,7,co,9),-255*j,-33*j,j,j,0,.58)
        for i in range(5):
            plate+=g(path('M0 -4L97 -6L58 1L86 4L7 1Z',W if i==3 else sub),j*(133+i*8),j*(20-13*i),j*(.68+.54*sin(i+t*pi)**2),1,-4+i*2,.78)
    if mio:
        plate+=g(ball(sub,VLT),151,-4,1.76,1.76,-45+150*t,.82)+g(note(co,True),-157,-8,2.15,2.15,11,.88)
        plate+=g(orbit_arc(128+91*u,140,223,82,16,sub,K),a=7,op=.97)
    else:
        for s in [-1,1]:
            for j in range(8):
                h=12+64*(.21+.79*sin(t*9+j*.69)**2)
                plate+=g(rect(-5,-h*.5,10,h,sub if s>0 else co)+rect(-5,-h*.5-7,10,4,W),s*(97+j*15),0,1,1,14,.72)
            plate+=g(arrow(co if s>0 else sub),s*154,2,-s*1.73,1.61,0,.96)
    z+=g(plate,36-68*v,0,m*(1-.33*v),.4+.68*amp,[-13,14,-5][seg],amp*.91)
    if seg==1:
        z+=g(brush(v,sub,co),s=-1.51,sy=1,a=-21,op=amp)
        z+=g(brush(v,co,sub),s=1.61,sy=1,a=21,op=amp)
    if seg==2:
        # Final panel bursts past the trim with a trail of torn halftone paper.
        for d in [-1,1]:
            edge=path('M-102 -40L-275 -107L-227 -69L-333 -91L-215 -42L-271 -45L-202 -24L-143 -30Z',sub,6)
            edge+=path('M-165 -41L-253 -70L-224 -51L-299 -79L-202 -38Z',W)+g(dots(10,6,K,8),-241,-62,a=16)
            z+=g(edge,0,-11*u,d*(.89+.22*u),1,-11 if mio else 11,amp)
            z+=g(orbit_arc(145+34*u,114,159,79,13,co,K),6,0,d,1,-19*d,amp)
        z+=g(spray(56,65,u*.47+v*.53,[W,co,sub],405,.39,scale=1.67),op=amp)
    height=(0,-94,-118 if not mio else -73)[seg]
    return g(z,0,height*(.6+.4*u)*(1-.36*v),op=.75 if seg!=2 else .79)
# Vinyl activations: recognizable contour and independent travelling stroke for each mechanic.
procs=['Overload','Breakwater','SlideBase','Retune','Sustain','LowCut','ReturnTicket','Soundboard','Amplifier','Afterglow','EncoreShow','Barricade']
def proc(t,k):
    tag=k[4:]
    q=rub(t,.47,.98);p=ease(t*1.2);z='';a=pi*t
    if tag=='Overload':
        for d in [-1,1]:
            z+=g(path('M-38 -40L-4 -26L-16 -32L23 -14L-8 -4L34 25L-20 6L-33 -9L-6 -16Z',P,4)+path('M-25 -31L10 -15L-13 -12L0 0L-24 -9L-4 -18Z',W),-16+56*p,28*d,q,d*q,-17*d,q)
        z+=g(slice_ring(51,20,9,[P,W,A],t),0,6,1+p*.51,q,-31)
    elif tag=='Breakwater':
        for d in [-1,1]:
            z+=g(path('M-103 5Q-36 -42 -15 -30L-37 -33Q13 -62 51 -13L34 -21L41 -8Q25 -23 8 -13L10 -5L-6 0Q4 -24 -25 -15L-29 -9L-41 -11L-33 -6Z',C,3)+path('M-64 -10Q-14 -44 28 -26Q-4 -34 -17 -22L-38 -16Z',W),-20+54*p,15*d,1,d*q,-14*d,q)
        z+=spray(18,11,t,[C,P,W],130,.45)
    elif tag=='SlideBase':
        z+=g(path('M-63 3L4 -25L64 -2L-7 30Z',H,4)+path('M-46 4L3 -16L45 0L-6 19Z',W)+path('M-25 5L16 -6L7 9Z',F),-35+61*p,-19*p,1.1,q,-4)
        z+=g(line('M-133 -3L-45 -19M-120 9L-55 1M-115 23L-47 11',F,6),s=1,sy=q)
    elif tag=='Retune':
        z+=g(arc(0,0,44,-200-77*t,249,H,7)+arc(0,0,41,-200-77*t,249,W,2),s=1.1,sy=.88,a=-18)
        z+=g(note(U),-39+65*p,7-33*p,.92*q,.92*q,-28+50*p)
        z+=g(path('M-22 6L-8 -24L11 -24L2 -6L20 -6L-9 28L-4 5Z',Y,3),9+31*p,10-22*p,.82*q)
    elif tag=='Sustain':
        for j in range(3):
            z+=g(arc(0,0,29+j*21,-62,124,F if j%2==0 else Y,7),20+32*p,0,1,q)
        z+=g(note(Y,True),4,-27,.88*q,.88*q,-15)
    elif tag=='LowCut':
        for d in (-1,1):
            z+=g(orbit_arc(142+143*p,168,92,18,13,H if d>0 else F,K),0,51*d*p,1,q,-12)
            z+=g(note(W),d*(24+73*p),38*d*p,.58*q,.58*q,13)
        z+=g(line('M-20 -32L-4 -1L-21 17L10 34',F,5),sy=p)
    elif tag=='ReturnTicket':
        ticket=path('M-46 -24H46V-9Q30 0 46 7V24H-46V10Q-29 1 -46 -8Z',H,4)
        ticket+=rect(-27,-19,42,38,V)+g(star(W,1),-6,1,.84)
        for j in range(5):ticket+=rect(22,j*8-17,4,5,I)
        z+=g(ticket,-37*p,-36*p,.89*q,.88*q,-9-23*p)
        z+=g(arrow(U),-75*p,-15+31*p,-.99,.8,22)
    elif tag=='Soundboard':
        for d in [-1,1]:
            z+=g(path('M-18 26L-21 -13L-13 -25L-14 -35H13L19 -22L17 -11L13 -6L16 31L4 43Z',H,3)+rect(-9,-23,16,29,F)+rect(-9,10,16,7,W),d*(33-25*sin(a)),9-30*p,.82*d,.81,39*d*cos(a))
        z+=g(star(Y),0,-12-45*p,1.1*sin(a))
        z+=g(arc(0,0,58,-144,110,U,5)+arc(0,0,68,-123,61,W,3),0,-5-29*p,1,.45+p*.27)
    elif tag=='Amplifier':
        z+=g(oval(0,0,37,37,K,4,M)+oval(0,0,26,26,I,5,U)+oval(0,0,13,13,L,3,W),0,0,.83+.18*sin(a))
        for s in [-1,1]:
            z+=g(arc(0,0,43+15*p,-49,96,U,6)+arc(0,0,52+26*p,-34,63,L,5),s=s,sy=1)
    elif tag=='Afterglow':
        for j in range(3):
            z+=g(ring(38,18,[L,SN,U][j],5),31-j*34*p,-j*13*p,q,q,-35)
        z+=g(arrow(W),24-64*p,-35*p,-.9,.81,25)
    elif tag=='EncoreShow':
        for j in range(3):
            z+=g(arrow([L,U,W][j]),0,17-(32+21*j)*p,1.42-.25*j,.79*q,-90)
        z+=g(path('M-55 -14L-46 12L-39 -12L-36 9L-38 22L-58 6Z M51 10L53 -19L61 0L43 21L45 -21Z',U,2),sy=q)
    else:
        for d in [-1,1]:
            for j in range(3):
                z+=g(path('M-27 -8L19 -10L31 0L19 9L-24 11L-32 6Z',M if j%2 else U,3)+rect(-22,-6,34,4,W),d*(42+46*p),23*(j-1),d*q,.9,d*(j-1)*24*p,q)
        z+=g(ring(38,31,Y,5),s=.53+1.36*p,sy=q,a=27*t,op=q)
    # Keep the transfer visible outside a layered contact. X flips with actor or flung target.
    if tag=='Amplifier':return g(z,-93-20*p,-26-18*p,.68,.68,-12,q)
    if tag=='Overload':return g(z,-108+24*p,-49-15*p,.87,.9,10,q)
    if tag=='Soundboard':return g(z,-94-13*p,33-14*p,.82,.82,9,q)
    if tag=='ReturnTicket':return g(z,-48-14*p,-17-5*p,.85,.85,-6,q)
    if tag=='Retune':return g(z,-76,-14-19*p,.83,.83,0,q)
    if tag=='Afterglow':return g(z,-58+10*p,0-18*p,.87,.87,0,q)
    return g(z,0,-8*p,op=q)


# Ground masks are clipped to the nominal damage rectangle. Vertical pieces pivot on the foot.
hazards={'Hook':(460,74),'AnchorHook':(532,86),'Cut':(168,122),'TwinCut':(194,132),
         'AnchorSlam':(417,156),'TwinWave':(512,76),'ZeroRing':(512,96),'ZeroCut':(230,142),'ZeroRush':(508,93),'ZeroReturn':(508,93)}
def anchor(c):
    return oval(0,-16,7,7,I,4,c)+path('M-3 -10H3V13L12 5L8 1L24 -4L20 13L16 9L0 24L-17 10L-21 14L-24 -5L-8 1L-12 5L-3 13Z',c,2)+rect(-12,-7,24,4,c)
def hook(c):
    return path('M-29 -7L4 -7C33 -8 32 30 8 28Q-8 28 -11 15L-18 21L-16 1L1 10L-5 11Q2 24 14 14Q21 4 4 2L-28 3Z',c,3)+line('M2 -3Q22 -1 20 12',W,3)
def lock(t,k):
    active=k.startswith('Fire')
    kind=k[4:]
    w,h=hazards[kind];w/=2;h/=2
    spot=kind in ('Cut','TwinCut','ZeroCut')
    low=kind in ('TwinWave','ZeroRing')
    reverse=kind=='ZeroReturn'
    ink=W if active or t>=.84 else HOT
    if kind=='TwinWave' and active:
        z=oval(0,0,48,36,RED,4,K)+g(ring(35,30,HOT,6))
        for d in [-1,1]:
            z+=g(path('M-50 -38H-33L-46 -34V-24H-50Z M50 -38H34L46 -33V-24H50Z',HOT),sy=d)
        for i in [-1,1]:z+=g(arc(0,0,21,28+360*t+90*i,132,W,7),s=i,sy=i)
        return z+g(arrow(W),7,0,.8,.77)
    if kind=='ZeroRing':
        # True ellipse, including the four safe corners of the projected bounding box.
        z=g(oval(0,0,w-4,h-4,RED if active else D,6,K),op=.73 if active else .56)
        z+=ring(w-4,h-4,ink if active else RED,5)
        for d in [-1,1]:
            for j in range(10):
                u=(j+1)*.086
                y=(h-4)*math.sqrt(1-u*u)
                z+=g(rect(-1,-y+5,2,2*y-10,HOT),d*u*w,0,op=.26 if not active else .42)
            z+=g(arc(0,0,w-5,180,180*t,W,6),s=d,sy=(h-5)/(w-5)*d)
        if active:
            z+=ring((w-9)*(.46+.54*t),(h-6)*(.46+.54*t),W,4)
        else:
            z+=ring((w-12)*(1-.82*t),(h-8)*(1-.82*t),R,3)
        for j in (-2,-1,0,1,2):
            x=88*j
            glyph=path('M-34 10Q-22 -30 0 -20Q25 -21 32 11L23 15Q8 -18 -1 -9Q-15 -13 -26 14Z',ink,3)
            glyph+=g(arrow(W),0,-16,.73,.67,-90)+ring(36,8,HOT if not active else W,3)
            z+=g(glyph,x,3,1,.93-.18*abs(j))
        return z
    z=g(rect(-w,-h,w*2,h*2,RED if active else D),op=.63 if active else .43+.18*t)
    if not active:
        for j in range(ceil(w*2/28)+3):z+=g(path(f'M{-w+28*j} {-h}h9l{-h*.83} {2*h}h-9Z',R),op=.32)
    if not spot:
        for d in [-1,1]:
            edge=rect(-w,-h,2*w,7,K)+rect(-w,-h+1,2*w,4,RED if not active else W)
            if not active:
                edge+=rect(-w,-h+1,w*t,4,W)+rect(w-w*t,-h+1,w*t,4,W)
                edge+=g(path('M-8 -6H8L0 5Z',W,2),-w*(1-t)+6,-h+8)+g(path('M-8 -6H8L0 5Z',W,2),w*(1-t)-6,-h+8)
            if reverse:edge+=rect(-w,-h+8,2*w,4,HOT)
            z+=g(edge,sy=d)+g(rect(-w,-h+2,4,2*h-4,ink),s=d,sy=1)
    if spot:
        # Crossed reticle with exits to BOTH sides. Arrowheads never leave the rectangle.
        for d in [-1,1]:
            z+=g(path(f'M{-w} {-h}h{w*.70}l-6 9h{-w*.70+16}v{h*.50}h-10Z M{-w} {h}h{w*.70}l-6 -9h{-w*.70+16}v{-h*.50}h-10Z',ink,2),s=d,sy=1)
            z+=g(arrow(W),d*(w-24+4*sin(2*pi*t)),0,d*.78,1)
            z+=g(rect(-w,-h,2*w,3,R)+rect(-w,-h,w*t,4,W)+rect(w-w*t,-h,w*t,4,W),sy=d)
        z+=ring(w*.60,h*.83,RED,6)+ring(w*.46,h*.63,ink,3)
        for j in range(4):z+=g(arc(0,0,43-11*t,90*j+43*t,49,W,4),s=w/76,sy=h/64)
        if kind=='ZeroCut':
            z+=ring(27,26,W,6)+g(line('M-26 21L24 -23',K,13)+line('M-26 21L24 -23',HOT,7))
        elif kind=='TwinCut':
            for j in (-1,1):z+=g(path('M-9 -20L0 -9L8 -22L0 23Z',W,3),j*10,0,a=-8)
        else:z+=g(path('M-23 -18L-4 -13L2 -27L5 -12L24 -19L0 27Z',ink,3))
        if active:z+=g(star(W,3),s=2.08-.77*t,sy=1.95-.39*t)
        return z
    if low:
        for j in [-2,-1,0,1,2]:
            x=j*96
            chain=path('M-33 10Q-27 -20 1 -20Q26 -20 32 7L26 13Q17 -13 0 -11Q-18 -13 -26 13Z',ink,3)
            chain+=g(arrow(W),0,-16,.68,.59,-90)+line('M-25 19L24 19',HOT,4)
            if kind=='ZeroRing':
                chain+=ring(34,9,W if active else HOT,3)
                if active:chain+=ring(43,11+15*t,ink,3)
            z+=g(chain,x,1,.90,.89+.09*sin(t*pi*2))
        return z
    if kind=='AnchorSlam':
        z+=g(ring(170,55,RED,8)+ring(159,48,ink,4),s=.72+.22*t,sy=.72+.27*t)
        for x in [-124,0,124]:z+=g(anchor(ink),x,0,1.56)
        for x in (-63,63):
            z+=g(path('M-28 11Q-19 -17 0 -16Q18 -15 29 12L19 16Q1 -22 -19 15Z',ink,4)+g(arrow(W),0,-16,.77,.62,-90),x,0)
        if active:
            for i in range(7):z+=g(path('M-4 0L16 15L5 12L14 27L-11 42L1 22L-4 23Z',W,2),-171+56*i,0,1,(1 if i%2 else -1)*1.6)
        return z
    if kind in ('Hook','AnchorHook'):
        for j in range(7):
            z+=g(oval(0,0,17,6,'none',4,RED if j%2 else HOT),-w+(j+1)*w/4,0,a=(-17 if j%2 else 17))
        for x in (-w*.68,0,w*.68):
            z+=g(oval(0,0,31,24,I,2,R),x,0)
            z+=g(anchor(ink) if kind=='AnchorHook' else hook(ink),x,-2,.96,.92)
    elif active:
        # Only the body's 1.68-unit footprint remains active. One clear forward or return sign.
        z+=g(arrow(W),16+29*t,0,5.95,1.61)
        z+=g(arrow(HOT if reverse else W),-134+29*t,0,3.62,1.29)
        if reverse:
            z+=g(path('M49 13H-38V-4Q-41 -17 -9 -17H44V-23L104 -10L44 0V-6H4V5H49Z',HOT,2),-20,2,1.23,1)
    else:
        for j in range(-2,3):
            x=95*j
            z+=g(arrow(ink),x+23*t,0,1.43,1.27)
            if reverse:
                z+=g(arrow(W),x-21+23*t,0,1.25,1.09)
                z+=g(path('M-21 -16L-34 -16L-34 14L-19 14L-19 24L1 12L-19 0L-19 8L-27 8L-27 -8L-20 -9Z',HOT,2),x-35,0,.78)
    if not active:
        for d in [-1,1]:
            x=w*d*(.34 if kind in ('Hook','AnchorHook') else .55)
            z+=g(oval(0,0,19,23,I,2,R)+g(arrow(W),0,-10,.42,.73,-90)+g(arrow(W),0,10,.42,.73,90),x,0)
    return z
def props(t,k):
    if k=='HookLine':
        z=rect(-216,-3,432,6,K)
        for i in range(16):
            z+=g(ring(17,6,K,8)+ring(17,6,SV if i%2 else HOT,4)+line('M-9 -6H9',W,2),-202.5+i*27,0,1,.87,8*(-1)**i)
        return z+g(star(W,2),-176+351*t,0,.91,.49)
    if k=='HookHead':
        z=path('M-40 -16L-18 -11L-18 -18L11 -9Q32 -4 22 28Q5 54 -34 31L-39 40L-42 9L-13 22L-23 26Q9 40 13 11L6 17L-14 1L-41 3Z',RED,4)
        z+=path('M-15 -11L13 -4L22 11L11 4L8 11L-6 -1L-18 0Z M-36 18L-24 25L-31 26L-36 30Z',W)
        return z+g(oval(0,0,7,8,I,4,HOT),-30,-5)+g(star(W,2),5+12*t,-3+38*t,.45+.18*sin(t*pi))
    if k=='ZeroGap':
        return g(oval(0,0,33,29,I,6,K)+line('M-56 10H-31L-27 -8L-23 21L-14 -3H-4M17 1L27 1L34 -15L37 10H56',R,5)+ring(34,29,RED,4)+line('M-9 23L12 -24',W,7),0,-66,s=1+.08*t)
    z='';mute=k=='MuteBeam';dual=k=='TwinBeam'
    sub=F if mute else HOT
    q=1-.4*t
    for d in [-1,1]:
        part=path('M-84 -733L-13 -726L3 -11L-66 -1L-59 -172L-79 -131L-56 -406L-70 -370Z',RED,3)
        z+=g(part,s=d,sy=1,op=.11 if mute else .17)
        z+=g(path('M-69 -732L-50 -687L-58 -422L-62 -437L-52 -132L-62 -48L-61 -24L-76 0L-68 -410L-72 -354Z',sub,3),s=d,sy=1,op=.94*q)
        z+=g(line('M-62 -693L-63 -394M-64 -261L-67 -9',W,4),s=d,sy=1,op=q)
        for j in range(6):
            y=-705+((112*j+215*t)%588)
            z+=g(path('M-14 -21L9 -5L13 -19L8 13L-4 38L-4 14Z',W if j%2 else RED,2),-52*d,y,d*.83,1,op=q)
    if mute:
        for j in range(4):z+=g(ring(69,13,RED,5)+ring(62,11,W,2),0,-615+((j*151+178*t)%599),op=q)
        z+=g(ring(37,35,sub,8)+line('M-31 25L33 -26',W,7),0,-284+54*t,op=q)
    else:
        for x in ([-23,23] if dual else [0]):
            z+=g(path('M-18 -723L12 -726L2 -452L11 -471L-1 -220L9 -240L0 -1L-12 -133L-6 -288L-18 -279Z',W,3,RED),x,0,.86,1,op=.53*q)
    z+=g(oval(0,0,70,12,RED,3,K)+oval(0,0,45,7,W),0,-12,1,q)
    return z
def extra():
    for tag in procs:yield 'Proc'+tag,[2]*7+[3]*2,proc,80,False,720,None
    for kind,(w,h) in hazards.items():
        for stem in ('Warn','Fire'):
            size=(100,76) if kind=='TwinWave' and stem=='Fire' else (w,h)
            yield stem+kind,[10]*6,lock,78,True,-60,(*size,.5,.5)
    for key in ('HookLine','HookHead','CutBeam','TwinBeam','MuteBeam','ZeroGap'):
        bounds=(432,22,.5,.5) if key=='HookLine' else ((160,740,.5,1) if key.endswith('Beam') else None)
        yield key,[10]*6,props,70 if key.endswith('Beam') else 90,True,702 if not key.endswith('Beam') else -25,bounds

# Physically crop a single common pivot for every cel of an ink pass.
def streams(test=False):
    for k in ('BeatPrep','BeatOpen','BeatClose','BeatSweet','ChargeApai','ChargeMio','ChargeFull','ChargePerfect','ChargeLate','ChargeRelease'):
        steps={'BeatPrep':[2]*8,'BeatOpen':[2]*6+[1],'BeatClose':[2]*6,'BeatSweet':[2]*8,'ChargePerfect':[2]*6+[1],
               'ChargeApai':[4]*8,'ChargeMio':[4]*8,'ChargeRelease':[2]*6}.get(k,[4]*6)
        yield k,steps,charge,100,k not in ('BeatClose','BeatSweet','ChargeRelease'),749,None
    for k,vals in bat.items():
        mode=vals[-1]
        steps=[2]*5+[1] if mode in ('tap','reverse') and k in ('BatJab','BatPress','BatPull') else [2]*7+[3]
        if mode in ('heavy','thump','perfect'):steps=[2]*8+[3]*2
        if 'O1' in k:steps=[2]*7
        if 'O2' in k:steps=[2]*8
        if 'O3' in k:steps=[2]*8
        yield k,steps,contact,82,False,790,None
    for k in ('MioTurn','BatWind','BatWide','BatDown'):yield k,[2]*6,swing,82,False,712,None
    for k in ('BeatSuper','MioSuper'):yield k,[3,3,2,3,3,4,3,3,3,3,4,4,3,3,3,3,4,3,3],superbed,46,True,-14,None
    for k in ('FlyBody','FlyWall','WallEdge'):yield k,([2]*8+[3]*2 if k!='WallEdge' else [10]*6),fly,82,k=='WallEdge',-54 if k=='WallEdge' else 790,None
    if not test:
        yield from extra()
def render(k,steps,fn,ppu,ctrl,order,fixed,folder):
    ticks=sum(steps);n=len(steps);ratio=ppu/100
    drawings=[fn(sum(steps[:j])/ticks if k.endswith('Super') else (j/(n-1) if ctrl else j/n),k) for j in range(n)]
    def raster(art,zoom=1):
        return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=art,skip_system_fonts=True,zoom=zoom))).convert('RGBA')
    if fixed:
        # Planar danger bounds and ropes have invariant nominal dimensions.
        width,height,px,py=fixed
        w=round(width*ratio);h=round(height*ratio);cx=round(px*w);cy=round(py*h)
    else:
        full='<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="1400" viewBox="-520 -1010 1040 1400">'+''.join(drawings)+'</svg>'
        a,b,c,d=raster(full).getbbox()
        assert min(a,b,1040-c,1400-d)>3,(k,a,b,c,d)
        cx=ceil(max(520-a,1)*ratio)+5;cy=ceil(max(1010-b,1)*ratio)+5
        w=cx+ceil(max(c-520,1)*ratio)+5;h=cy+ceil(max(d-1010,1)*ratio)+5
    cw=w+6;ch=h+6
    cols=min((m for m in range(1,n+1) if m*cw<=2048 and ceil(n/m)*ch<=2048),key=lambda m:ceil(n/m)*m+.61*abs(m*cw-ceil(n/m)*ch)/max(cw,ch))
    rows=ceil(n/cols)
    full=f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cw}" height="{rows*ch}" viewBox="0 0 {cols*cw} {rows*ch}">\n'
    for i,art in enumerate(drawings):
        x=3+cw*(i%cols);y=3+ch*(i//cols)
        full+=f'<svg id="cel{i:02}" x="{x}" y="{y}" width="{w}" height="{h}" overflow="hidden">{g(art,cx,cy,ratio)}</svg>\n'
    full+='</svg>'
    (here/'图版').mkdir(exist_ok=True)
    (here/'图版'/(k+'.svg')).write_text(full,encoding='utf8')
    im=raster(full,2);im=im.resize((im.width//2,im.height//2),Image.Resampling.LANCZOS)
    for i in range(n):
        x=3+cw*(i%cols);y=3+ch*(i//cols)
        box=im.crop((x,y,x+w,y+h)).getbbox()
        if not box:raise ValueError((k,i))
    im.save(folder/(k+'.png'))
    return dict(key=k,w=w,h=h,px=cx/w,py=1-cy/h,cols=cols,steps=steps,controlled=ctrl,order=order,ppu=ppu)
def build(mode='all'):
    folder=Path(sys.argv[1])
    items=[]
    ledger=here/'Cels.json'
    old={r['key']:r for r in json.loads(ledger.read_text())['items']} if ledger.exists() else {}
    for row in streams(mode=='test'):
        if mode in ('all','test') or row[0] in sys.argv[2:] or row[0] not in old:
            data=render(*row,folder)
        else:data=old[row[0]]
        items.append(data)
    ledger.write_text(json.dumps(dict(items=items),indent=1))
    print(len(items),sum(len(x['steps']) for x in items),sum(Image.open(folder/(r['key']+'.png')).width*Image.open(folder/(r['key']+'.png')).height*4 for r in items)/1048576)
if __name__=='__main__':build(sys.argv[2] if len(sys.argv)>2 else 'all')



