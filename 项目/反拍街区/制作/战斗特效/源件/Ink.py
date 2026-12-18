"""BACKBEAT • original contact, release and warning cels. Local co-ordinates are 100 px/unit."""
from math import sin, cos, radians, pi, sqrt, ceil
from random import Random
from pathlib import Path
import json, sys, io
from PIL import Image
import resvg_py
root=Path(__file__).resolve().parents[1]
sources=root/'源件'/'图版'
review=root/'预览'
K='#0a0b1e'; I='#201938'; C='#13faff'; B='#128eea'; W='#fffee6'; P='#cffb25'; A='#ffb93d'; O='#ff682e'; G='#68bf21'
R='#ff264f'; HOT='#ff6738'; D='#680f39'; SN='#abe0ff'; SV='#758ab4'; M='#8e58fc'; T='#ff7cce'
def clamp(t,lo=0,hi=1): return min(hi,max(lo,t))
def polar(deg,r): return cos(radians(deg))*r,sin(radians(deg))*r
def g(content,x=0,y=0,s=1,sy=None,a=0,op=1):
    if sy==None: sy=s
    if op<=0 or s==0 or sy==0:return ''
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({a:.2f}) scale({s:.4f} {sy:.4f})" opacity="{clamp(op):.3f}">{content}</g>'
def line(d,c,w=1):
    return f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>'
def path(d,c,w=0,edge=K):
    return f'<path fill="{c}" stroke="{edge if w else "none"}" stroke-width="{w}" stroke-linejoin="bevel" d="{d}"/>'
def rect(x,y,w,h,c):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}"/>'
def oval(x,y,w,h,c,sw=0,e=K):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{w:.2f}" ry="{h:.2f}" fill="{c}" stroke="{e if sw else "none"}" stroke-width="{sw}"/>'
def star(c=W,w=2):
    return path('M-20 0Q-4 -2 1 -22Q0 -3 17 -2Q4 1 -2 21Q-1 3 -20 0Z',c,w)
def dots(cols,rows,c,spacing=5):
    return ''.join(oval((i+.5*(j%2))*spacing,j*spacing,spacing*.41*(1-j/rows),spacing*.41*(1-j/rows),c) for j in range(rows) for i in range(cols-j))
def spray(n,seed,t,colors,rr=60,squash=1,start=-180,end=180,gravity=0,scale=1):
    rand=Random(seed)
    z=''
    for i in range(n):
        ang=rand.uniform(start,end); length=rand.uniform(.33,.98)*rr
        r=rand.uniform(.75,3.8)*scale
        x,y=polar(ang,length*(.35+.65*(1-(1-t)**2)))
        rot=ang+rand.uniform(-.15,.15)*100*t
        col=rand.choice(colors)
        if i%5==0: mark=path('M-3 0L1 -1L2 0L0 1Z',col,.5)
        elif i%4==0: mark=path('M-2 0Q1 -1.25 1 0Q1 1 -2 0Z',col)
        else:mark=oval(0,0,1,1,col)
        sc=r*clamp(1.45-1.35*t)
        z+=g(mark,x,y*squash+gravity*t*t,sc*(1.4-t*.6),sc,a=rot)
    return z
def ray(angle,r,thick,c,split,d=0):
    # torn side, pin highlight and a half-tone root on the larger shards
    if split:
        z=path('M0 -3L21 -8L18 -4L100 -9L62 -2L74 0L10 8Z',c,2.4)
        z+=path('M5 0L52 -5L32 -1L64 -2L6 5Z',W)
        z+=path('M14 9L68 2L31 8Z',c)
    else:
        z=path('M0 -4L32 -9L100 -1L31 5L26 3L3 8Z',c,2.5)
        z+=path('M11 -1L41 -6L84 -1L23 2Z',W)
    x,y=polar(angle,d)
    return g(z,x,y,r/100,thick/16,angle)
def flash(t,kind='Hit'):
    presets={
      'Hit': (P,G,[(-38,52,12),(11,47,9),(65,25,7),(134,40,8),(190,26,7),(-100,21,5)],0),
      'Elbow': (P,A,[(36,62,15),(-13,52,8),(-67,37,9),(-144,46,11),(161,28,8),(101,19,5)],6),
      'Heavy': (A,O,[(-25,94,26),(-47,64,12),(-78,41,11),(12,80,18),(37,52,9),(114,48,12),(155,63,12),(201,45,9)],13),
      'EchoHit':(C,B,[(-18,75,19),(24,65,15),(-58,51,10),(141,57,12),(182,37,6),(86,32,5),(-105,28,6)],18),
      'TakeHit':(T,M,[(20,70,18),(-34,71,12),(-77,36,8),(145,55,16),(186,40,7),(-142,53,10),(68,33,11)],35),
      'KO':(A,M,[(-28,106,23),(-61,70,14),(12,94,12),(64,45,11),(128,53,13),(172,98,15),(209,76,21),(250,37,11)],28)}
    c,sub,arr,seed=presets[kind]
    big=kind in ('Heavy','KO')
    ext=1.55 if big else 1
    openup=clamp(t*4+.63); d=clamp((t-.19)*1.35)
    z=spray(45 if big else 21,7+seed,t,[sub,c,K,W],96 if big else 48,.75,-180,180,9,1 if big else .74)
    if big or kind=='EchoHit':
        z+=g(oval(0,0,37,34,'none',6*(1-t),sub)+line('M-44 1A44 44 0 0 1 -12 -42 M44 -8A44 44 0 0 1 21 37',c,2.7),s=.45+t*.9,sy=.35+t*1.02,a=-31,op=clamp(1.2-2*t))
        z+=g(dots(7,5,sub),-42,-23,1,.9,135,op=1-t)
    for j,(ang,r,h) in enumerate(arr):
        q=clamp((1-t)*(1.25+.1*(j%3)))
        z+=ray(ang+t*6*(j%2-.5),r*openup*(1-.94*d),h*q,sub if j%3==2 else c,j%2,r*.88*d)
    if t<.54:
        mid=path('M-26 -4L-5 -5L-9 -16L1 -8L14 -21L11 -7L34 -5L10 1L16 10L3 8L-8 21L-6 6L-20 10L-12 2Z',W)
        z+=g(mid,s=(1-1.72*t)*ext,sy=(1-1.72*t)*ext,a=-16+seed)
    return z
def cut(t,k):
    # asymmetric graphic brush, long tip and a reverse curl
    w=(1-t)**.72
    p=clamp(.37+t*2.55)
    d=clamp((t-.26)*1.38)
    conf={'Lift':(-75,1,1),'Sweep':(-3,1.13,.64),'Slam':(63,1,-1)}[k]
    rot,s,sy=conf
    c=P if k!='Slam' else A
    z=spray(24,200,t,[K,c,W],96,.54,-162,55,0,.82)
    brush=path('M-92 -16Q-65 15 -22 14L-34 10Q4 16 31 4L19 0L81 -13L39 12L52 12Q-39 54 -92 -16Z',G if k!='Slam' else O,4)
    brush+=path('M-80 -5Q-47 26 8 13L-11 12Q21 10 52 -1L36 9L58 3Q-34 50 -80 -5Z',c)
    brush+=path('M-54 13Q-8 32 61 -6L29 6L34 0L9 12L16 12Q-19 22 -54 13',W)
    brush+=path('M-68 16Q-20 42 48 21L-2 36L6 32Q-34 35 -68 16M-69 -17Q-50 0 -16 6L-36 5Q-50 3 -69 -17',c)
    if k=='Lift': brush+=path('M39 -9L88 -15L70 8L74 -6L47 -4Z',W,2)
    z+=g(brush,8-20*(1-p)+59*d,-15+16*d,p*(1-.72*d),w)
    z+=g(ray(-51,47*w,12*w,c,1,54*t)+ray(64,34*w,8*w,c,0,42*t),5,0)
    z+=g(star(W,1.5),s=1.07*clamp(1-2*t),a=22)
    return g(z,s=s,sy=sy,a=rot)
def orbit_arc(start,angle,rx,ry,h,c,sub):
    # a circular brush ribbon with angular breakups and a bright cut
    def pts(lo,hi,f):
        arr=[]
        for j in range(41):
            u=lo+(hi-lo)*j/40
            a=radians(start+u*angle)
            thickness=h*(.05+.95*u**.85)*(1 if u<.89 else (1-u)/.11)
            r=thickness*f
            arr.append(f'{(rx+r*.6)*cos(a):.2f} {(ry+r)*sin(a):.2f}')
        return arr
    def band(lo,hi,f1,f2,c,w=0):
        return path('M'+'L'.join(pts(lo,hi,f1)+pts(lo,hi,f2)[::-1])+'Z',c,w)
    return band(0,1,-.67,.73,sub,3)+band(.16,.99,-.4,.6,c)+band(.33,.97,-.22,.19,W)+band(.08,.7,.88,1.07,c)+band(.73,.9,.96,1.2,sub)+band(.67,.95,-.82,-1,c)
def spin(t):
    a=360*1.04*t-202
    s=.58+.42*clamp(t*3); w=clamp((1-t)*3)
    z=spray(48,29,t,[P,K,A,W],212,.32,-180,180,3,.92)
    for j in range(2):
        rear=clamp(-sin(radians(a+j*180+99)))
        z+=g(orbit_arc(a+j*180,144*(1-.7*t**5),173*s,42*s,31*w*(1-.48*rear),[P,A][j],[G,O][j]),op=1-.46*rear)
    for j in range(8):
        b=radians(a+40*j)
        z+=g(path('M-20 0L10 -3L17 2L6 3Z',P if j%2 else W),186*s*cos(b),54*s*sin(b),w,w,a+40*j+84)
    return g(z,a=-11+t*17)
def armor(t,k):
    q=clamp(1.1-1.1*t); x=5+14*t
    z=spray(20,119,t,[W,SV,SN],65,.84,93,256,15,.8)
    z+=ray(195,50*q,9*q,SN,0,t*40)+ray(156,42*q,8*q,SV,1,t*43)
    if k=='Block':
        shield=path('M-16 -45L21 -56L10 -22L10 16L21 51L-12 39L-22 -5Z',I,4)
        shield+=path('M-16 -45L21 -56L-9 -36L-13 -2L-8 29L20 50L-13 39L-21 -2Z',SN)
        shield+=path('M-7 -32L11 -44L2 -16L3 13L10 37L-4 26L-9 -1Z',SV)
        shield+=line('M22 -40L16 -22L16 18L24 37',W,3)+path('M-17 -32L-17 16L-21 0Z',W)
        z+=g(shield,x+8,s=.44+.56*q,sy=.7+.3*q,op=q*1.6)
    else:
        for j in range(3):
            z+=g(path('M-12 -5L-3 -25L10 -21L-1 -3L9 18L-5 24Z',SV if j else W,3),x+12*j,0,q,q,10,1-t*.9)
    return z+g(star(),s=clamp(.9-t*2),a=20)
def shatter(t,k):
    interrupt=k=='Interrupt'; sub=M if interrupt else O; c=T if interrupt else A
    z=spray(40,14,t,[c,sub,K,W,SV],100,.85,-180,180,15)
    if interrupt:
        for j in [-1,1]:
            z+=g(path('M-7 -51L-17 -17L-6 -20L-15 0L17 -31L1 -28L18 -53Z',c,4)+path('M-6 -47L-12 -23L3 -43Z',W),j*24*t,-j*11*t,1-t*.5,1-t*.5,-18 if j==1 else 162,1-t)
        z+=g(path('M-66 8L66 -13L44 0L-30 11Z',W,3),s=1-t,sy=1-t)
    else:
        p=1-(1-t)**3
        for j in [-1,1]:
            shard=path('M-26 -10L-37 -29L-25 -61L17 -49L25 -14L0 -24L-6 -10L-11 -22Z',I,4)
            shard+=path('M-26 -10L-37 -29L-25 -61L17 -49L18 -41L-20 -51L-27 -28Z',A)
            shard+=path('M-18 -46L13 -39L20 -21L-6 -35L-12 -24Z',SV)+path('M-33 -30L-20 -53L-25 -28L-32 -19Z',W)
            z+=g(shard,p*48*j,(-10*p)*j+25*t*t,1-t*.28,j*(1-t*.28),j*72*p,clamp(1.75-1.7*t))
            z+=g(path('M0 -12L19 0L10 16L-10 3Z',A,3)+path('M0 -9L12 -1L0 0Z',W),-j*(p*72+10),j*41*p-32*t*(1-t),1-t,1-t,j*120*t)
        z+=g(path('M-89 2L-8 -8L-16 1L26 -14L22 -6L99 -18L11 9L21 -1L-21 16L-15 7Z',A,4)+path('M-73 1L-12 -5L-17 4L26 -10L17 -2L85 -15L10 5L16 -2L-19 11L-10 4Z',W),s=clamp(1.5-t*2),sy=clamp(1.1-t*1.4))
    return z+g(star(W,0),s=clamp(1.7-t*4),a=31)


def dust(t,k):
    if k=='Shadow':
        shadow=oval(0,0,58,11,K)+oval(-1,-2,51,7,'#17152a')
        shadow+=path('M-65 -2L-36 -8L48 -6L67 1L19 5L49 6L12 9L-49 5L-19 2Z',K)
        shadow+=path('M-65 2L-33 5L-51 5M-26 10L28 10L-12 12M42 -6L61 -4L39 -4',K)
        return g(shadow,op=.72)
    bounce=k=='Bounce'; j=k=='Jump'
    c=P if bounce else SN; p=1-(1-t)**3; w=(1-t)**.67
    z=spray(22,56,t,[K,c,W],94 if bounce else 65,.4,-178,-3,5,.75)
    for s in [-1,1]:
        wing=path('M-2 1L22 -12L13 -21L55 -9L43 -16L87 -1L24 3Z',I,2)
        wing+=path('M-2 1L36 -5L18 -16L59 -3L51 -10L79 -2Z',c)
        wing+=path('M38 4L83 1L47 7Z',c)
        if j: z+=g(wing,14*s,-18*t,.46*s*w,.62*w,-46*s,.94-t*.75)
        else:z+=g(wing,p*44*s,1,s*(.55+.5*int(bounce))*w,w*(1.85 if bounce else .7),s*-3,1-t*.55)
    if bounce:
        z+=g(oval(0,0,56,12,'none',5*w,A)+path('M-52 3Q-4 19 58 1Q-1 24 -52 3Z',W),0,1,.68+.89*p,.6+p*.55,op=w)
        z+=g(path('M-25 0L-41 -62L-14 -38L-18 -93L1 -50L24 -76L12 -24L38 -40L19 -3Z',A,3)+path('M-15 -1L-30 -45L-6 -18L-12 -61L-1 -33L17 -60L6 -6Z',W),0,-37*t,w,.45+.55*sin(t*pi),op=1-t)
    return z
def skid(t,k):
    z=''
    if k=='Dodge':
        z+=g(orbit_arc(168+180*t,112,41,36,11*(1-t),W,P),s=.72+.5*t,sy=.72+.5*t,a=-27)
        for x,y,s in [(0,0,1.55),(-31,14,.63),(25,-23,.45)]:
            z+=g(star(P,2)+g(star(W,0),s=.64,sy=.64),x*(1+t*.58),y-34*t,s*(1-t),s*clamp(1.36-t),8*t)
        return z
    if k=='EchoOut':
        for i,(x,y,w) in enumerate([(-36,-82,22),(17,-50,43),(-8,-40,31),(-37,-24,51),(27,0,35),(-2,13,26),(-20,31,52),(4,55,45),(2,75,21)]):
            z+=g(path('M-38 -4L23 -8L34 -1L-11 3L-7 0L-43 2Z',C if i%3 else B)+path('M-24 -2L31 -6L35 -4Z',W),x-56*t*(1 if i%2 else -.4),y+3*t,w/39*(1-t*.78),clamp(1.3-t*1.4),-8,.87-t*.84)
        return z
    swap=k=='Swap';air=k=='AirSlide'
    c=C if swap else (SN if air else P)
    for i,(x,y,w,h) in enumerate([(45,-20,74,5),(6,-7,78,12),(68,11,66,11),(-35,18,73,5),(-71,-9,22,3),(20,1,72,2),(-44,-28,42,2)]):
        d=t**.72
        z+=g(path('M-100 0L-1 -6L-17 -1L80 -8L94 -2L2 4L16 1Z',c,0)+path('M-31 2L71 -6L46 -1Z',W),x*(1-.54*d)+(74 if swap else 55)*d,y*(.3 if not (swap or air) else 1),w/100*(1-d),h/12*clamp(1.2-t),-4,.8-.65*t)
    if swap:
        z+=g(dots(10,4,C),-72+72*t,-17,1.28,1.28,-10,clamp(.6-t))
        z+=g(dots(9,4,P),92-t*5,1,1,1,-6,clamp(.9-t))
        z+=g(path('M-53 1L8 -5L-7 -10L41 -9L19 -4L27 2L5 5L21 9Z',P),85,0,1-t,1-t,-7,1-t)
    if k=='Slide':z+=g(spray(22,77,t,[W,SV,P],50,.31,-180,-22,0,.73),-10,0,op=1-t)
    return z
def pinch(t):
    p=1-(1-t)**3
    z=spray(48,6,t,[C,K,P,W],133,.61,-180,180,14,.82)
    for s,c,c2 in [(-1,C,B),(1,P,G)]:
        arm=path('M-1 0L44 -36L33 -20L114 -47L91 -27L131 -33L60 -2L85 3L25 8L53 34L7 15Z',c2,4)
        arm+=path('M4 -1L34 -24L23 -10L103 -41L68 -19L122 -30L46 -1L60 3L16 5L42 26L9 12Z',c)
        arm+=path('M10 -1L74 -25L52 -13L85 -19L36 0L49 1L10 3Z',W)
        arm+=path('M53 -32L104 -49L79 -36M60 10L115 10L89 16M36 14L67 28L44 22',c)
        z+=g(arm,s*(2+62*t*t),0,s*(1-.59*t),1-.97*t,6+t*13,clamp(1.5-1.55*t))
        z+=g(orbit_arc(111 if s<0 else -69,124,43,43,11*(1-t),c,c2),s=.7+p*.66,sy=.7+p*.66,a=t*49,op=1-t*.9)
        z+=g(dots(6,4,c,6),s*61,-14*s,s,.88,19,1-t)
    core=path('M-22 0L-6 -9L6 -40L10 -11L24 -4L11 7L-6 41L-11 12Z',W,4)
    core+=oval(0,0,9,9,K)+oval(0,0,4,4,W)
    return z+g(core,s=clamp(1.33-1.6*t),sy=clamp(1.75-t*2.15),a=11)
def victory(t):
    q=clamp((1-t)*3.5); u=clamp(t*3)
    z=spray(73,72,t,[W,A,P,C,T],161,.71,-180,180,39,.9)
    for i in range(14):
        a=360*i/14+t*38
        z+=ray(a,(43+29*(i%2))*(1-t*.69),11*q,[P,C,A][i%3],0,43+44*t)
    rec=oval(0,0,50,50,K,4,P)
    for i in range(4):
        r=45-5*i
        rec+=line(f'M{-r} 0A{r} {r} 0 0 1 {-r*.4} {-r*.91} M{r} 0A{r} {r} 0 0 1 {r*.4} {r*.91}',C,2)
    crown=path('M-38 -13L-16 -4L4 -32L18 -4L42 -20L27 18L-28 23Z',A,5)
    crown+=path('M-31 -9L-14 3L3 -22L15 4L35 -12L25 10L-24 16Z',P)
    crown+=path('M-9 4L3 -10L9 1L-2 11Z',W,3)+path('M-24 28L24 22L22 29L-24 34Z',W,3)
    sc=(.48+.52*u+.25*sin(pi*u))*q
    return z+g(g(rec,a=360*t)+g(crown,a=-8),0,-18*t,sc,sc,op=q)


def warning(t,k,width,height,alternative=False):
    if k=='Double':
        icon=path('M-34 -24L-6 -18L-21 25L-42 32Z M8 -25L39 -33L18 23L-9 30Z',R,5)
        icon+=path('M-31 -21L-12 -17L-19 -6L-27 -13L-37 18Z M12 -22L32 -27L25 -16L16 -16L-2 19Z',W)
        icon+=path('M-40 -4L-55 -16L-49 -21M30 1L54 -10L46 3Z',HOT,1)
        return g(icon,s=.82+.14*t,sy=.82+.14*t,a=-4+8*t)
    active=k.startswith('Fire')
    kind=k[4:]; w=width*.5;h=height*.5
    if k=='FireWave':
        z=g(oval(0,0,w-3,h-3,R,4,D),op=.66)+path('M-50 -38H-31L-47 -32L-47 -21H-50Z M-50 38H-31L-47 32L-47 21H-50Z M50 -38H31L47 -32L47 -21H50Z M50 38H31L47 32L47 21H50Z',HOT)
        for i in [-1,1]:
            z+=g(path('M-44 -10L-23 -27L-31 -13L-6 -17L-22 -4Z',HOT,3),0,0,1,i)
        z+=g(path('M-39 -27L-7 -29L-11 -39Q42 -34 46 -1Q27 30 -3 35L-32 25L-12 17L-21 4Z',R,4),s=1,sy=.84+.09*sin(t*pi*4))
        z+=path('M-12 -28Q19 -25 43 -3Q23 26 -16 30L9 19L-7 16L-29 0L3 -4Z',HOT)
        z+=line('M0 -29Q26 -23 41 -1Q19 19 -3 24',W,5)
        z+=g(oval(0,0,20,19,I,3,D)+oval(0,0,13,12,R,3,W)+oval(0,0,6,6,W),6,0,.82+.19*sin(pi*t*4),.88+.09*sin(pi*t*4))
        z+=path('M-44 -1L-23 -5L-29 -12L-3 -6L-10 3L-32 7L-24 1Z',W)
        return z
    second=kind=='Second' and not alternative
    short=kind in ('Hammer','Quake')

    stroke=5 if active else 3
    z=g(rect(-w,-h,width,height,D if not active else R),op=.38+.20*t if not active else .61)
    if not active:
        for i in range(int(width/31)+2):
            x=-w+i*31
            z+=g(path(f'M{x} {-h}h10l{-h*.98} {2*h}h-10Z',R),op=.24)
    else:
        z+=g(rect(-w,-h+6,width,height-12,HOT),op=.49)
    for s in [-1,1]:
        rim=rect(-w,-h,width,stroke+3,I)+rect(-w,-h+1,width,stroke,R if not active else W)
        rim+=rect(-w,-h+stroke+3,width,1.5,D)
        if second:rim+=rect(-w,-h+stroke+4,width,2.8,HOT if not active else W)
        if not active:
            rim+=rect(-w,-h+1,width*.5*t,stroke,W)+rect(w-width*.5*t,-h+1,width*.5*t,stroke,W)
            for i in range(int(width/27)):
                x=-w+14+i*27
                rim+=rect(x,-h+stroke+3,3,5 if i%4==0 else 3,HOT)
        z+=g(rim,sy=s)
        z+=g(rect(-w,-h+1,5,height-2,K)+rect(-w+1,-h,3,height,W if active else R)+path(f'M{-w+3} {-h+1}h23l-6 9h-17Z M{-w+3} {h-1}h23l-6 -9h-17Z',HOT if not active else W),s=s,sy=1)
    ink=W if active or t>=.85 else HOT
    # The edge denotes the entire footprint. The timing bars close inside it.
    if active and kind in ('Quake','Hammer','Track','Second'):
        for j in range(ceil(width/120)):
            a= -w+60+j*120
            z+=g(path('M-60 6L-28 -2L-43 1L-13 -22L-23 -9L7 -15L-3 -5L32 -7L6 6L36 1L8 20L44 4L60 6Z',D),a,0,1,.6+.33*sin(pi*t),op=.73)
            z+=g(path('M-60 0L-14 -5L-28 5L23 -6L17 0L60 0L8 5L14 -1L-39 11L-25 0Z',W),a,0,1,.65+t*.38)
    count={'Second':7,'Track':7,'Wave':6,'Quake':3,'Hammer':1,'Rush':3}[kind]
    for i in range(count):
        x=width*((i+.5)/count-.5)
        col=W if active or t>=.85 else '#ffb079'
        if kind in ('Rush','Wave'):
            for j in range(2):
                z+=g(path('M-17 -14L-3 -14L14 0L-7 14L-20 14L-3 0Z',ink if j==0 else col,2.6),x+j*19-25+15*t,0,.97,.92)
            if kind=='Wave':
                z+=g(line('M-20 0L-13 0L-9 -8L-3 9L3 -7L10 0L18 0',col,3.5),x-54+14*t,0,.84,.94)
        elif second:
            for j in [-1,1]:
                z+=g(path('M-9 -18L5 -23L-1 17L-14 20Z',W if t>=.85 or active else '#ffb274',3.1),x+5+j*13,0,1.45,.89)
        elif kind=='Track' or alternative:
            # One backlit pulse for the downbeat
            z+=g(path('M-6 -19L9 -21L1 8L-8 7Z M-8 12L1 11L-2 20L-11 20Z',col,2),x,0,1,.85)
            for s in [-1,1]:
                for j in range(0 if active else 7):
                    ht=3+(11 if j==2 else 6)*(.5+.5*sin(t*4*pi+i+j*.98))
                    z+=g(rect(-2,-ht,4,ht*2,ink),x+s*(20+7*j),0,op=.92-j*.08)
        elif kind in ('Hammer','Quake'):
            z+=g(path('M-23 -8L-9 -8L-6 -19L10 -20L7 -8L23 -8L0 13Z',ink,3)+path('M-25 16H24L20 21H-29Z',W),x,t*5-4,1.1,.99)
    if not active:
        for s in [-1,1]:
            for axis in [-1,1]:z+=g(path('M-8 0H8L0 8Z',W,1.5),-s*(w-16)*(1-.97*t),axis*(6-h),1,axis)
    return z
# Width, height, exposures on the 60 Hz battle clock. Same cell and pivot for the full take.
def keys():
    for k,b in [('Hit',(124,102)),('Elbow',(140,122)),('Heavy',(218,168)),('EchoHit',(174,144)),('TakeHit',(170,154)),('KO',(252,210))]:
        yield k,*b, ([1,2,2,2,3] if k in ('Hit','Elbow') else [2,2,2,2,3,3,3]),flash
    for k,b in [('Sweep',(252,120)),('Lift',(176,250)),('Slam',(202,246))]:
        yield k,*b,[2,2,2,2,2,3,3],cut
    yield 'Windmill',464,202,[2]*10,lambda t,k:spin(t)
    for k in ('Block','Armored'):yield k,160,150,[2,2,2,2,3,3],armor
    for k in ('Interrupt','Break'):yield k,252,236,[2,2,2,2,2,3,3,4],shatter
    for k,b in [('Shadow',(144,32)),('Jump',(162,110)),('Land',(194,88)),('Bounce',(246,230))]:
        yield k,*b,([1] if k=='Shadow' else [2,2,2,2,3,3,3]),dust
    for k,b in [('Slide',(288,64)),('AirSlide',(288,102)),('Swap',(300,108)),('Dodge',(160,170)),('EchoOut',(246,198))]:
        yield k,*b,([1,1,1,2,2,2] if k=='Swap' else [2,2,2,2,3,3]),skid
    yield 'Pincer',314,214,[2,2,2,2,3,3,3,3],lambda t,k:pinch(t)
    yield 'Win',384,330,[2,2,3,3,3,4,4,4,4,4,4,4,5,6],lambda t,k:g(victory(t),y=32*(1-clamp(t*4)))
    for kind,w,h in [('Rush',420,70),('Hammer',310,116),('Wave',840,68),('Track',1008,84),('Quake',564,146),('Second',1008,84)]:
        for mode in ['Warn','Fire']:
            a,b=(100,82) if kind=='Wave' and mode=='Fire' else (w,h)
            yield mode+kind,a,b,([8,8,8,8,8,8,6,6] if mode=='Warn' else [10]*6),lambda t,k:warning(t,k,a,b)
    yield 'Double',128,92,[10]*6,lambda t,k:warning(t,k,128,92)
def render(name,w,h,steps,fn,out,alt=False,existing=False):
    n=len(steps); controlled=name.startswith(('Warn','Fire','Double'))
    cols=min(n,max(1,min(2048//(w+4),ceil(sqrt(n*h/w)))))
    rows=ceil(n/cols);cw=w+4;ch=h+4
    outer=f'<svg xmlns="http://www.w3.org/2000/svg" width="{cw*cols}" height="{ch*rows}" viewBox="0 0 {cw*cols} {ch*rows}">\n'
    for i in range(n):
        t=i/(n-1) if controlled else i/n
        art=fn(t,name) if not alt else warning(t,name,w,h,True)
        cx=(i%cols)*cw+cw//2;cy=(i//cols)*ch+ch//2
        outer+=f'<svg id="cel{i:02}" x="{cx-w//2}" y="{cy-h//2}" width="{w}" height="{h}" overflow="hidden"><g transform="translate({w//2} {h//2})">{art}</g></svg>\n'
    outer+='</svg>'
    svg=sources/(name+'.svg')
    if not alt:
        if existing:outer=svg.read_text(encoding='utf8')
        else:svg.write_text(outer,encoding='utf8')
    png=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=outer,skip_system_fonts=True,zoom=2.0))).convert('RGBA')
    png=png.resize((cols*cw,rows*ch),Image.Resampling.LANCZOS)
    png.save(out/(name+'.png'))
    return dict(key=name,w=w,h=h,cols=cols,steps=steps,controlled=controlled)
if __name__=='__main__':
    out=Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True);sources.mkdir(exist_ok=True,parents=True)
    pack=[]
    for row in keys():
        m=render(*row,out,existing='--existing' in sys.argv);pack.append(m)
        if row[0]=='WarnSecond':render(*row,review,alt=True)
    (root/'源件'/'Cels.json').write_text(json.dumps({'items':pack},indent=1),encoding='utf8')
    print(len(pack),sum(len(m['steps']) for m in pack),'cels')




