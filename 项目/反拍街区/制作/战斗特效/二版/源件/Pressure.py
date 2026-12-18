"""Original plate-ink contact passes and independent vinyl procs. All local artwork at 100 PPU."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'源件'))
import Ink as source
from Ink import K,I,C,B,W,P,A,O,G,SN,SV,M,T,g,line,path,oval,rect,star,dots,spray,polar,clamp,Random,sin,cos,pi,radians,ceil
import json
source.sources=here/'图版'
Y='#ffed44';V='#6638da';Q='#aaffde';BRO='#902759';Z='#ed56cc'
def ring(r,h,c,sw):return oval(0,0,r,h,'none',sw,c)
def rub(t,start=.35,end=.92):return clamp((end-t)/(end-start))
def ease(t):return 1-(1-clamp(t))**3
def rim(t,r,c,angle=0):
    s=.62+ease(t*1.55)*.68
    ink=line('M-38 -9A39 39 0 0 1 6 -39M21 -34A40 40 0 0 1 25 31M-35 21Q-22 40 2 39',K,8)
    ink+=line('M-38 -9A39 39 0 0 1 6 -39M21 -34A40 40 0 0 1 25 31M-35 21Q-22 40 2 39',c,4.7)
    ink+=line('M-43 -7A44 44 0 0 1 -19 -40M16 41Q39 32 44 1',W,2.2)
    return g(ink,0,0,s*r/44,s*r/44,angle+78*t,rub(t,.16,.79))
def chip(c):
    return path('M-20 0L-6 -4L-10 -8L12 -5L23 -1L7 4L9 1L-1 5Z',c,2)+path('M-9 -2L14 -3L3 0Z',W)
def debris(t,count,seed,r,c,sub):
    rng=Random(seed);out=''
    for i in range(count):
        a=rng.uniform(-60,60);l=r*rng.uniform(.42,.97)
        x,y=polar(a,l*(.18+.82*ease(t)))
        s=clamp(rng.random()+.12,.16,.83)*rub(t,.36,.99)
        out+=g(chip([sub,c,c,W,K][i%5]),x,y*.82+t*t*18,s,s*(1+t*.5),a+t*rng.uniform(-85,85),rub(t,.64,1))
    return out
def blast(t,c,sub,seed=3,hero=False):
    # Driven from the striking side. Ink breaks into chunks, the last frame has no broad strokes.
    p=ease(t*3.4);q=ease((t-.20)*1.35)
    z=g(spray(52 if hero else 28,88+seed,t,[sub,c,K,W],139,.88,-79,74,13,1.1),op=rub(t,.62,1))
    z+=debris(t,13 if hero else 8,seed,147,c,sub)
    rng=Random(seed)
    for j,(a,w,l) in enumerate([(-61,18,75),(-33,26,117),(-15,36,136),(6,13,124),(29,23,99),(63,14,71),(162,9,48),(-143,13,56)]):
        a+=rng.uniform(-7,7)
        x,y=polar(a,l*q*.78)
        mark=path('M-4 -3L36 -9L25 -3L95 -11L71 -5L105 -8L53 4L61 7L16 5L23 9L-5 3Z',sub if j%3==1 else c,3.3)
        mark+=path('M4 -1L59 -6L39 -2L94 -7L49 0L54 2L15 3Z',W)
        mark+=path('M29 10L74 5L50 11Z',c)
        if j==2:mark+=g(dots(9,4,K,4.5),40,-8,.63,.66,-3,.8)
        z+=g(mark,x,y,l/105*(.48+.52*p)*rub(t,.2,.81),w/19*rub(t,.21,.73),a, rub(t,.33,.8))
    z+=g(dots(7,5,sub,6),53+18*p,-44,.98,.97,-24,rub(t,.33,.85))
    return z
def core(t,c,sub,scale=1,heavy=False,skew=0):
    # The ink knockout remains on the true contact, even as the spray leaves it.
    u=rub(t,.27 if heavy else .17,.69 if heavy else .61)
    pop=(1+.18*sin(pi*clamp(t*3.7)))*u*scale
    z=path('M-41 -4L-23 -9L-34 -30L-9 -19L0 -42L9 -24L35 -30L22 -11L48 -3L21 9L23 23L6 15L-5 40L-17 19L-34 26L-26 9Z',sub,5)
    z+=path('M-37 -4L-13 -6L-24 -21L-6 -12L0 -33L8 -14L30 -25L16 -6L40 -3L12 6L18 17L3 9L-4 31L-12 14L-24 18L-18 5Z',c)
    z+=path('M-44 0L-12 -4L-15 -14L-6 -8L0 -24L5 -9L25 -13L13 -4L39 0L13 4L18 10L4 7L-3 25L-7 8L-21 13L-14 3Z',W)
    z+=oval(0,0,10,8,W)
    if heavy:
        z+=path('M-8 -3L-28 -51L-7 -18L-9 -36L3 -10L43 -37L12 -6L59 -12L10 4L27 33L2 8L-19 47L-7 9L-47 21Z',W)
        z+=g(star(W,0),s=1.16,sy=1.16)
    return g(z,0,0,pop,pop,skew+13*t)
def drive(t,c,sub,roll=0):
    # Double-edged vinyl label, a small crater and a side-on pressure rim.
    p=ease(t*2.9);u=rub(t,.27,.82)
    ink=path('M-42 -5L-28 -39L-13 -35L-12 -53L5 -37L38 -47L35 -21L66 -13L46 4L52 31L28 26L22 54L2 40L-17 50L-25 31L-48 20L-34 8Z',K)
    ink+=ring(36,44,sub,7)+ring(30,38,c,3)
    ink+=path('M-34 8Q-29 -43 10 -45L-7 -33Q-28 -24 -34 8M-2 47Q30 34 34 -4L39 3Q35 39 -2 47',W)
    z=g(ink,9,0,(.64+.36*p)*u,(.91+.18*p)*u,-18+t*57,.96)
    z+=rim(t,56,c,roll)
    press=path('M-12 -84Q51 -51 17 18L24 9Q6 59 -28 73Q30 15 -12 -84Z',c,3)+path('M-6 -69Q43 -21 -9 54Q23 -2 -6 -69Z',W)
    press+=line('M6 -72Q45 -22 12 36',sub,3)
    z+=g(press,22+p*65,0,.6+.43*p,.48+.63*p,11, rub(t,.24,.76))
    return z
def sweep(t,c,sub,wide=1):
    # Ribbon converges on the tip of the shoe. Mask-like bites expose the actor inside the turn.
    p=ease(t*3); q=ease((t-.21)*1.4)
    z=path('M-150 -55Q-112 12 -36 0L-57 -4L14 -21L0 -9L43 -23L7 13L14 15Q-49 44 -115 7L-96 10Q-139 -8 -150 -55Z',sub,4)
    z+=path('M-138 -33Q-91 20 -12 0L-28 -2L25 -14L9 -1L27 -6Q-35 40 -103 8L-85 10Q-120 1 -138 -33Z',c)
    z+=path('M-123 -16Q-84 18 -21 7L-6 1L-10 7L24 -7Q-49 37 -123 -16Z',W)
    z+=path('M-121 10Q-60 49 0 23L-23 38L-19 33Q-78 44 -121 10M-108 -25Q-80 -4 -53 -8Q-90 -1 -108 -25Z',c)
    z+=g(dots(7,4,sub,5),-65,11,.92,.68,1,.87)
    return g(z,q*66,-q*17,wide*(.72+.28*p)*rub(t,.23,.8),rub(t,.21,.79),-q*24,rub(t,.31,.78))
# attack angle,-size, palette, line of action, ink pattern
hits={
 'Hit':(-6,.61,P,A,'fist',11),'Elbow':(19,.69,Y,O,'fist',19),'Duck':(-21,.62,P,G,'fist',8),
 'Shoulder':(-9,.79,Y,O,'rush',23),'ChasePunch':(-5,.82,P,G,'rush',7),
 'Heavy':(-11,.90,A,O,'power',37),'Hammer':(6,1.09,Y,O,'power',5),'AirHammer':(78,1.02,A,O,'power',43),
 'KickBreak':(-13,.92,Y,O,'kick',9),'Sweep':(-4,.84,P,G,'low',37),
 'AirLeft':(-28,.77,P,G,'kick',27),'AirRight':(25,.8,Y,O,'reverse',3),
 'Lift':(-64,.89,P,G,'kick',49),'Scoop':(-48,.89,Q,G,'low',62),'SpinHit':(-19,.73,Y,O,'kick',2),
 'Slam':(69,.91,A,O,'reverse',39),'EchoHit':(-12,.78,C,B,'echo',24),
 'TakeHit':(12,.72,T,M,'fist',44),'Interrupt':(-23,.72,T,V,'cut',31),'KO':(-23,.97,A,M,'power',52)}
def hit(t,k):
    a,s,c,sub,mode,seed=hits[k];big=mode=='power';low=mode=='low'
    z=''
    if big:z+=drive(t,c,sub,27)
    if mode in ('kick','reverse','low','echo'):
        z+=g(sweep(t,c,sub,1.19 if low else 1),s=1,sy=(-1 if mode in ('reverse','echo') else 1)*(.86 if low else 1))
    if mode in ('rush','cut'):
        for j in [-1,0,1]:
            l=132 if j==0 else 99
            z+=g(path('M-152 -3L-32 -11L10 1L-91 6L-59 0Z',c,2)+path('M-132 -2L-41 -6L-21 0Z',W),0,j*17,l/135*rub(t,.13,.61),1-t,-j*5)
        if mode=='cut':z+=g(source.shatter(t,k),s=1.2,sy=1.2,a=0)
    z+=g(blast(t,c,sub,seed,big),s=1 if big else .91,sy=1 if big else (.56 if low else .89))
    if not big and mode not in ('cut','rush'):z+=rim(t,39,c,a)
    if mode=='fist' and k!='TakeHit':
        u=rub(t,.12,.54)
        stab=path('M-52 -5L-13 -10L-21 -27L1 -17L23 -33L22 -11L48 0L19 11L15 25L-1 17L-22 33L-17 9Z',sub,5)
        stab+=path('M-41 -4L-9 -6L-14 -19L3 -9L17 -25L14 -4L38 -1L11 7L10 19L-2 10L-14 19L-8 6Z',c)
        stab+=path('M-50 0L-6 -5L-8 -12L7 -7L11 -17L9 -3L48 0L7 4L4 13L-1 5L-10 11L-6 4Z',W)
        z+=g(stab,s=u*1.12,sy=u*(1.1 if k=='Elbow' else .93),a=11*t)
    elif mode=='power':
        z+=core(t,c,sub,1.04,True,-a*.13)
        z+=g(path('M-33 7L-4 -9L-12 -1L15 -6L-4 6L0 1Z',Y),s=rub(t,.23,.48),sy=rub(t,.23,.48))
    else:
        z+=g(core(t,c,sub,.94,False,-a*.13),s=1.11,sy=.88)
    return g(z,s=s,sy=s*(.72 if low else 1),a=a)
def block(t,k):
    broken=k=='Break'
    if broken:
        return g(source.shatter(t,k),s=1.23,sy=1.18)+g(blast(t,Y,O,32),s=.83,sy=.75)+core(t,Y,O,.77)
    z=g(source.armor(t,k),s=1.16,sy=1.15)
    c=SN if k=='Block' else '#aa97e6'
    z+=g(line('M18 -65Q-54 1 30 64 M-6 -53L-21 -30M-21 24L-11 44',c,5),s=.65+t*.59,sy=.69+t*.53,op=rub(t,.23,.73))
    z+=g(spray(20,66,t,[K,W,c],87,.93,105,259,13),op=rub(t,.41,1))
    z+=g(star(W,3.1),s=.9*rub(t),sy=1.78*rub(t),a=5)
    return z
def bounce(t,k):
    z=source.dust(t,'Bounce')
    z+=g(blast(t,Y,O,67),0,-2,.69,.96,-90)
    z+=g(core(t,P,A,.83),s=1.04,sy=.59)
    return z
def pair(t,k):
    z=source.pinch(t)
    return g(z,s=1.11,sy=1.05,a=-9,op=rub(t,.66,1))


def slice_ring(r,ry,width,colors,t,start=0):
    z=''
    for i,c in enumerate(colors):
        step=360/len(colors)
        z+=source.orbit_arc(start+i*step+180*t,step*.81,r,ry,width,c,K)
    return z
def sample(t):
    # Two different radii, deliberately offset in time, leave the impact visible at centre.
    z=''
    for d,c in [(0,C),(.45,Y)]:
        if t<d:continue
        u=(t-d)/(1-d);s=.22+.79*ease(u*1.12)
        z+=g(ring(110,83,K,9)+ring(110,83,c,5)+ring(103,78,c,2),s=s,sy=s,a=-16,op=rub(u,.26,.83))
        z+=g(slice_ring(110,82,11,[c,c,c,c],u),s=s,sy=s,a=-16,op=rub(u,.3,.86))
        if d>0:
            z+=g(core(u,Y,O,.88),a=-15)
            z+=g(spray(36,44,u,[W,Y,C],119,.75,scale=.98),op=rub(u,.57,1))
    return z
def cross(t):
    p=ease(t*1.4);q=rub(t,.57,1)
    z=''
    for j in [-1,1]:
        blade=path('M-94 2L-22 -10L-28 -17L20 -9L10 -15L96 0L3 10L16 4L-30 8L-13 3Z',C,3)
        blade+=path('M-74 2L7 -5L-2 -10L76 0L-10 3L2 1Z',W)
        blade+=g(dots(6,4,B),-51,-2,1,1,-4)
        z+=g(blade,42+p*50+j*12,j*(9+p*30),.63+.30*p,q,-8, q)
        z+=g(path('M-23 -17L0 -6L23 -17L0 5Z',C,2),87+j*9,j*(18+39*p),1,j*q,-9,q)
    z+=g(path('M-56 43L-15 -18L-16 0L19 -46L11 -20L48 -52L3 28L11 -3L-22 31L-18 21Z',B,2)+path('M-49 35L-15 0L-24 20L31 -39L0 9L3 -4Z',W),s=q,sy=p+.35,op=q)
    return z
def reverse(t):
    s=.65+.34*ease(t*3);q=rub(t,.53,1)
    z=g(source.orbit_arc(-125-170*t,208,71,44,12,C,B),s=s,sy=s,a=-20,op=q)
    for j in [1,0]:
        x=22-76*ease(t*.88)+34*j
        arrow=path('M-25 1L18 -22L10 -3L15 -4L5 15Z',C if not j else Q,4)
        arrow+=path('M-15 0L11 -15L0 1L4 7Z',W)
        z+=g(arrow,x,-16-44*t,.94*q,.94*q,10,q)
    z+=g(star(W,3),-66,-57,clamp(1.2-abs(t-.66)*4),clamp(1.2-abs(t-.66)*4),9)
    return g(z,x=-76,y=-72-.54*min(46,t*130),s=.88,sy=.88)
def pitch(t):
    p=ease(t*.91);q=rub(t,.43,1);z=''
    for j in range(3):
        y=21-p*(28+29*j)
        bowl=path('M-68 -21L-41 -14Q5 11 65 -23L37 -1L50 -4Q8 20 -48 -2L-34 0Z',[V,T,W][j],3)
        z+=g(bowl,0,y,(1-.12*j)*q,.9,a=-3,op=q)
        for s in [-1,1]:
            z+=g(path('M-7 10L-3 -25L5 -33L4 -5Z',T,1.6),s*(58-7*j),y-24,s*.72,.74*q,11*s,op=q)
    z+=g(path('M-27 -20L0 -42L27 -20L4 -26L1 1L-6 -26Z',W,3),0,-64*p,s=q,sy=q,op=q)
    return z
def spring(t):
    p=ease(t*.98);q=rub(t,.47,1)
    z=g(oval(0,0,73,13,K,4,M)+ring(52,9,W,3)+oval(0,0,14,5,T),s=.68+p*.38,sy=.88,op=q)
    h=9+76*p
    coil='M-32 0'
    for i in range(1,7):
        coil+=f'L{(1 if i%2 else -1)*(36-i)} {-h*i/6:.1f}'
    z+=g(line(coil,K,11)+line(coil,T,7)+line(coil,W,2.4),op=q)
    z+=g(oval(0,0,59,9,K,4,T)+oval(0,0,49,6,W),0,-h,1,.88,-5,op=q)
    z+=g(path('M-38 4L0 -20L36 4L0 -6Z',T,3)+path('M-30 -12L0 -33L28 -12L0 -21Z',W,2),0,-h-8,.95,q,op=q)
    return z
def floating(t):
    q=rub(t,.49,1);s=ease(t*2)
    z=spray(18,7,t,[T,W,M],105,.41,135,220,6)
    for j in range(3):
        z+=g(path('M-123 -16Q-64 11 5 -2L-18 5L7 6Q-55 30 -123 -16Z',[M,T,W][j],2.5)+path('M-108 -8Q-49 4 -12 3Q-55 13 -108 -8Z',W),
             -48+99*s-j*6,-31+j*22-12*pulse(t),.62+.49*s,.92*q,-8,op=q)
    z+=g(star(W,3),27+s*48,-28,q,1.5*q,20)
    return z
def pulse(t):return sin(clamp(t)*pi)
def distortion(t):
    p=ease(t*.98);q=rub(t,.66,1)
    z=''
    for j in range(3):
        u=clamp(t*1.46-.19*j)
        if u<=0 and j>0:continue
        d=20+359*(1-(1-u)**1.55)
        h=(.49+.53*sin(u*pi))*rub(u,.67,1)
        crack=path('M-46 -70L-4 -42L-16 -45L14 -17L-1 -19L13 1L-14 27L-5 24L-41 66L-31 26L-39 29L-12 -2L-29 -29L-21 -26Z',[A,Y,O][j],4)
        crack+=path('M-33 -54L4 -13L-6 -17L5 -1L-29 43L-17 19L-34 27L-6 0Z',W)
        z+=g(crack,d,0,1,h,0,rub(u,.72,1))
    z+=g(path('M0 0L42 -6L57 5L74 -18L91 16L107 -4L152 1L167 -33L181 19L196 -1L230 8L258 -12L302 0L340 -3L306 6L260 -3L232 14L205 8L179 35L165 -10L156 10L115 6L91 27L74 -3L57 14Z',Y,3),0,0,.08+p,.87*q,op=q)
    return z
def twister(t):
    p=ease(t*.89); q=rub(t,.69,1)
    z=''
    for j,c in enumerate([P,Y,P]):
        u=clamp(t*1.26-.11*j)
        r=119-76*ease(u*.9)
        z+=g(slice_ring(r,24-j*5,12-5*u,[c,c],-1.85*t,72*j),0,-22+28*j+17*p,a=-10+14*t,op=q*(.65 if j==0 else .88))
    for s in (-1,1):
        z+=g(path('M-2 0L31 -18L24 0L36 15Z',P,3)+path('M3 1L21 -9L16 6Z',W),s*(121-92*p),-11,s*q,q,0,q)
    return z
def sync(t):
    p=ease(t);q=rub(t,.73,1);z=''
    for j in [-2,-1,0,1,2]:
        h=(100-abs(j)*24)*p
        z+=g(path('M-10 -64L9 -67L16 -27L9 -30L17 -4L-7 5L-14 -41L-7 -32Z',P if j%2 else Y,3)+path('M-6 -52L3 -61L9 -12Z',W),34*j,19-.35*h,.83*q,h/66,-6+j*15,q)
    z+=g(path('M-29 42L-11 -5L-29 -1L21 -67L10 -24L30 -26Z',Y,5)+path('M-16 26L0 -14L-18 -8L11 -50L3 -14L20 -17Z',W),0,-p*42,q,.9,0,q)
    return g(z,0,-40*p)
def ready(t,k):
    q=rub(t,.6,1);p=ease(t*3.1)
    if k=='SyncopationReady':
        ink=path('M-17 25L-8 -1L-19 1L13 -29L7 -8L18 -9Z',Y,3)+path('M-12 0L6 -19L1 -3L9 -4L-7 14L-1 -1Z',W)
        c=Y
    elif k=='FloatReady':
        ink=path('M-22 -10L18 -18L6 -5L-13 1L15 -4L6 9L-11 14Z',T,2.5)+path('M-15 -8L7 -12L2 -7Z',W)
        c=T
    else:
        ink=path('M-20 -16H-6L7 0L-9 16L-24 16L-8 0Z M0 -16H13L26 0L11 16H-3L11 0Z',P,3)
        c=P
    z=g(source.orbit_arc(-70+97*t,276,30,30,7,c,K),s=.76+p*.31,sy=.76+p*.31,op=q)+g(ink,s=.54+.54*p,sy=.54+.54*p,op=q)
    return g(z,-36,-23-26*p,1,1,0,q)


procs={'DoubleSample':sample,'CrossTrack':cross,'Rewind':reverse,'PitchUp':pitch,'Springboard':spring,'Float':floating,'Distortion':distortion,'VinylTwister':twister,'Syncopation':sync}
def timeline():
    for k in hits:
        steps=[2,2,2,2,2,2,3,3]
        if k in ('Hit','Elbow','Duck'):steps=[2,2,1,2,2,2]
        if k in ('Hammer','AirHammer','KO','Heavy'):steps=[2,2,2,2,2,2,2,3,3,3,3]
        yield k,steps,hit
    for k in ['Block','Armored','Break']:
        yield k,([2]*6+[3,3,3] if k=='Break' else [2]*7),block
    yield 'Bounce',[2]*7+[3,3],bounce
    yield 'Pincer',[2]*7+[3,3],pair
    for k,fn in procs.items():
        yield k,([2]*7+[3]*4 if k in ('DoubleSample','VinylTwister','Springboard','Distortion','Syncopation') else [2]*6+[3]*3),lambda t,k:fn(t)
    for k in ('FloatReady','SyncopationReady','ChaseReady'):yield k,[2,2,3,3,3,3,3,3],ready
def render(k,steps,fn,folder,existing):
    sheets=source.sources; sheets.mkdir(parents=True,exist_ok=True)
    svg=sheets/(k+'.svg')
    n=len(steps)
    def raster(art,zoom=1):
        return source.Image.open(source.io.BytesIO(source.resvg_py.svg_to_bytes(svg_string=art,skip_system_fonts=True,zoom=zoom))).convert('RGBA')
    if not existing:
        drawings=[fn(j/n,k) for j in range(n)]
        # Find the smallest common crop that also encloses the anchor.
        mixed='<svg xmlns="http://www.w3.org/2000/svg" width="720" height="508" viewBox="-265 -254 720 508">'+''.join(drawings)+'</svg>'
        a,b,c,d=raster(mixed).getbbox()
        assert min(a,b,720-c,508-d)>1,(k,a,b,c,d)
        a=min(a,262)-7;b=min(b,251)-7;c=max(c,268)+7;d=max(d,257)+7
        w=2*ceil((c-a)/2);h=2*ceil((d-b)/2)
        cx=265-a;cy=254-b;cw=w+4;ch=h+4
        cols=min([m for m in range(1,n+1) if m*cw<=2048 and ceil(n/m)*ch<=2048],key=lambda m:ceil(n/m)*m+.53*abs(m*cw-ceil(n/m)*ch)/max(cw,ch))
        rows=ceil(n/cols)
        full=f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cw}" height="{rows*ch}" viewBox="0 0 {cols*cw} {rows*ch}">\n'
        for i,art in enumerate(drawings):
            x=2+cw*(i%cols)+cx;y=2+ch*(i//cols)+cy
            full+=f'<g id="cel{i:02}" transform="translate({x} {y})">{art}</g>\n'
        full+='</svg>'
        svg.write_text(full,encoding='utf8')
        row=dict(key=k,w=w,h=h,px=cx/w,py=1-cy/h,cols=cols,steps=steps,controlled=False)
    else:
        row=next(m for m in json.loads((here/'Cels.json').read_text())['items'] if m['key']==k)
        full=svg.read_text(encoding='utf8')
    im=raster(full,2)
    im=im.resize((im.width//2,im.height//2),source.Image.Resampling.LANCZOS)
    im.save(folder/(k+'.png'))
    return row
if __name__=='__main__':
    dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True,parents=True)
    ledger=here/'Cels.json'
    rec={m['key']:m for m in json.loads(ledger.read_text())['items']} if ledger.exists() else {}
    for r in timeline():
        if len(sys.argv)>2 and r[0] not in sys.argv[2:] and '--existing' not in sys.argv:continue
        rec[r[0]]=render(*r,dest,'--existing' in sys.argv)
        print(r[0],rec[r[0]]['w'],rec[r[0]]['h'],flush=True)
    ledger.write_text(json.dumps({'items':list(rec.values())},indent=1))
    print(len(rec),sum(len(r['steps']) for r in rec.values()))

