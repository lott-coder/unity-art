"""BACKBEAT  /  spillway & glass house. Vector cel masters, offline only."""
import sys,math,json
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/'全城开麦/源件'))
import Live
from Live import *
Live.here=base
FROTH='#ffefbc';MIN='#95ffdf';HOT2='#ff4925';DARK='#290d26';PINK='#ff4279';WINE='#781042';GOLD='#ffb24a';PEARL='#fceaff';COOL='#ab9bff'
def inkdot(x,y,r,c):return oval(x,y,r,r,c,2,K)
def bolt(c):return path('M-23 -10L8 -15L-1 -5L29 0L-12 16L-5 6L-33 0Z',c,4)
def pointer(c):
    return path('M-23 -19L5 -13L25 0L1 16L-25 19L-6 0Z',c,4)+path('M-15 -14L7 -9L16 0L-7 -7Z',W)
def drum(c):
    return path('M-28 -8L-23 13Q0 30 26 11L29 -9Z',c,4)+path('M-21 3L-10 15L-2 6L8 13L17 3L9 16H-12Z',K)+oval(0,-9,29,12,I,4)+oval(0,-10,24,7,W)+oval(0,-10,14,4,c)
def jumping(c):
    return path('M-51 19Q-18 -47 27 -23Q37 -18 51 15L36 19C11 -35 -18 -7 -33 19Z',c,4)+line('M-54 27H-29M28 27H54',c,5)+g(pointer(W),-1,-14,.92,.96,-90)
def sheen(x,y,c,op=1):
    return g(path('M-27 -1L-8 -3L1 -15L5 -4L28 2L5 4L1 17L-6 4Z',c,2),x,y,op)
def rails(w,h,t,active=False,prism=False):
    a=PEARL if prism else FROTH; rim=PINK if prism else HOT2
    z=''
    for s in (-1,1):
        edge=rect(-w,-h,w*2,9,K)+rect(-w+1,-h+1,w*2-2,4,a if active else rim)
        if not active:
            for d in (-1,1):
                edge+=g(rect(-w,-h+1,w*t,5,W)+g(path('M-11 -1L3 2L8 15L-3 12Z',a,3),-w+w*t,-h),s=d,sy=1)
        else:edge+=rect(-w,-h+10,w*2,3,rim)
        z+=g(edge,sy=s)+g(rect(-w,-h,6,h*2,K)+rect(-w,-h,3,h*2,a if active or t>.8 else rim),s=s,sy=1)
    return z
def lanes(w,h,t,act,prism=False):
    shade=PINK if prism else HOT2
    z=g(rect(-w,-h,2*w,2*h,RED if act else D),op=.68 if act else .39+.17*t)
    for j in range(ceil(2*(w+h)/49)):
        x=-w+j*49
        z+=g(path(f'M{x} {-h}h14l{-h*1.2} {2*h}h-14Z',shade),op=.41 if act else .20)
    return z
def curl(c,tip=W):
    return path('M-69 15C-39 15 -30 -18 -13 -27Q24 -49 47 -19Q58 -8 50 2Q52 -5 38 -7Q51 16 26 18Q30 13 26 10Q6 14 6 -4Q-4 0 -7 10Q-16 23 -40 23L-33 16L-53 24L-43 15Z',c,3)+path('M-41 12Q-9 -26 6 -26Q32 -34 42 -14Q34 -17 24 -13Q40 2 25 6Q13 4 16 -8Q8 -8 4 0L5 -15Q-10 -14 -25 8Z',tip)+path('M-37 11Q-18 -3 -16 -2L-22 8L-6 1Q-25 17 -38 19Z',RED)
def surge_roll(t,act):
    if not act:
        w,h=48,171
        z=g(rect(-w,-h,w*2,h*2,D),op=.55+.22*t)
        a=FROTH if t>.77 else HOT2
        for d in (-1,1):
            for j in range(6):
                yy=23+j*23
                z+=g(path('M-39 -3L-15 0L-6 8L6 8L15 0L39 -3L34 6L8 15L-8 15L-34 6Z',a if t*6>j else RED),0,d*yy,1,d,op=.75)
            z+=g(oval(0,0,43,31,K,3,a)+g(jumping(a),0,0,.76,.79),0,d*(90+14*t))
            z+=g(curl(a),0,d*143,d*.59,.57)
            for s in (-1,1):
                z+=g(pointer(W),s*(16+9*t),d*43,s*.58,.7)
            z+=g(rect(-w,-h,2*w,6,a)+rect(-w,-h,5,2*h,K)+rect(-w,-h,3,2*h,RED)+rect(-w,-h,4,h*t,W)+rect(-w,h-h*t,4,h*t,W),s=d,sy=d)
        return z+g(drum(a),0,1,1.08+.12*cos(t*5*pi))
    if act:
        w,h=68,171
        z=g(rect(-w,-h,2*w,2*h,RED),op=.69)
        for j in range(5):
            y=-134+68*j
            a=sin(4*pi*t+j*1.53)
            z+=g(path('M-66 19Q-17 -17 -48 -49L28 -19L35 9L43 49Q-7 15 -56 45L-39 18Z',WINE,3),8*a,y)
            z+=g(curl(HOT2),11+4*a,y,.81+.19*(j%3),1.22+.28*a,8*a)
        foam=path('M51 -169L44 -123L40 -134L26 -82L40 -90L28 -54L38 -64L45 -33L28 1L48 -5L37 57L48 43L52 69L34 96L43 94L40 168L57 171L65 -171Z',FROTH,3)
        z+=g(foam,-3+3*sin(3*t*pi),0)
        for j in range(8):z+=inkdot(-46+17*sin(j+t*19),-147+41*j,4+(j%3),FROTH)
        for j in (-1,1):z+=g(oval(0,0,52,33,DARK,4)+g(jumping(W),0,0,.90,.82),-4,j*89,.95,1)
        return z+rails(w,h,1,True)
def flood(t,act):
    w,h=285,171
    z=lanes(w,h,t,act)
    for j in range(5):
        x=-211+j*112
        rise=sin(2*pi*t+j*1.95)
        if act:
            # The central space between columns stays transparent enough to reveal a trapped fighter.
            column=path('M-53 168L-31 7L-48 31L-29 -93L-42 -72L-14 -174L0 -129L17 -152L20 -50L30 -83L48 164L22 149L8 170L-13 151Z',HOT2,4)
            column+=path('M-36 142L-16 36L-17 73L-1 -130L8 -54L13 -85L18 52L7 31L17 150L-4 110L-20 149L-17 103Z',W)
            z+=g(column,x,17*rise,1,1+.11*rise,op=.78)+g(curl(FROTH,RED),x,-123+17*rise,.84,.9)
            for n in range(5):
                z+=g(path('M-5 12L-4 -17L3 -26L8 4L0 22Z',W,2),x-41+21*n,130-((n*39+35*j+412*t)%263),.8,.7,18*rise)
        else:
            z+=g(rect(-14,-154,23,308,WINE),x,0,op=.49)
            for n in range(3):z+=g(line('M-36 -18L-26 -12L-4 -17L5 -11L31 -16',HOT2,5),x,74*(n-1),op=.52)
        for d in (-1,1):
            z+=g(curl(FROTH if t>=.84 else HOT2),x,129*d+6*rise,-.90,.70)
    for i in range(2):
        x=56-i*214
        plank=path('M102 -22L41 -24L44 -36L-12 -33L-9 -50L-96 1L-8 53L-9 34L67 32L50 19L102 26L82 1Z',K,4)
        plank+=path('M77 -13L-31 -18L-25 -32L-81 0L-23 31L-24 15L71 12L41 -1Z',W if t>.80 or act else FROTH)
        plank+=path('M27 -7H-52L-36 0L-51 7H16L0 -1Z',HOT2)
        z+=g(plank,x-23*t,0,.94,.91,op=.86 if act else 1)
    z+=rails(w,h,t,act)
    # Exactly the safe inner edge. No glow leaks into the 5.70-unit opening.
    z+=rect(-w,-h,28,2*h,K)+rect(-w,-h,8,2*h,MIN)+rect(-w+15,-h,6,2*h,W)
    for j in range(6):
        z+=g(path('M-5 0L16 -18H31L13 0L31 19H16Z',MIN,3),-w+7,-139+55*j)
    return z


def facetfan(t,active,edge=W):
    z=''
    angle=13+7*t
    for j in range(-3,4):
        c=(R,PINK,WINE)[(j+3)%3]
        blade=path('M0 0L-10 -51L0 -64L11 -54Z',c,2.5)
        blade+=path('M0 -55L8 -51L0 -20Z',edge)
        blade+=path('M-6 -45L0 -33L-5 -26Z',COOL)
        z+=g(blade,a=angle*j)
    return z+inkdot(0,-3,7,edge)
def double(t,act):
    w,h=134,54
    z=lanes(w,h,t,act,True)
    for d in (-1,1):
        side=path('M-128 -47L-88 -47L-99 -37L-121 -37L-121 -9L-128 -16Z M-128 47L-88 47L-99 37L-121 37L-121 9L-128 16Z',W if t>=.8 else PINK,3)
        side+=g(pointer(W),-91-14*t,0,-.85,.87)
        side+=g(facetfan(t,act),-8,6,.74,.75,-90)
        z+=g(side,s=d,sy=1)
    z+=path('M0 -45L33 -7L20 19L0 44L-25 15L-33 -7Z',I,4)
    z+=path('M0 -38L23 -4L0 30L-23 -4Z',PEARL,2)+path('M-16 -4L-4 -23L-1 16Z M4 -21L18 -4L5 15Z',R)
    if act:
        for d in (-1,1):
            z+=g(path('M0 -52L31 -51L17 -43L57 -38L46 -13L61 -19L37 12L18 26L0 47L-7 5Z',PINK,3)+path('M1 -41L30 -36L12 -17L24 -22L6 19L-4 10Z',W),0,0,d*(.8+t*.35),1)
        z+=g(star(W,1),0,0,1.7,1.5)
    return z+rails(w,h,t,act,True)
def cutters(t,act,row):
    w,h=(810,46) if row else (135,171)
    z=lanes(w,h,t,act,True)
    if row:
        z+=rect(-w,-4,2*w,8,I)+rect(-w,-1,2*w,3,W if act else F)
        for j in range(-5,6):
            x=j*150
            if j%2==0:
                for d in (-1,1):
                    z+=g(path('M-63 -3L-31 -26L-14 -25L-22 -17L14 -15L8 -12L54 -3Z',I,3)+path('M-50 -5L-30 -20L-24 -18L-34 -9L19 -7Z',W if act else PINK),x,0,d,d)
                    z+=g(facetfan(t,act),x,0,d*.73,d*.55)
            else:
                z+=g(oval(0,0,36,37,K,2,RED),x,0)
                for d in (-1,1):
                    z+=g(pointer(W),x,d*(15+2*t),.75,.99,90*d)
        if act:
            for d in (-1,1):
                z+=g(path('M-810 -24L-201 -21L-277 -30L355 -17L166 -14L810 -26L810 -7L43 -10L100 -6L-810 -11Z',W,3,PINK),0,0,d,d*(.75+.38*sin(5*t+d)))
    else:
        for j in (-1,1):
            z+=g(facetfan(t,act),0,j*86,1.36,-j*1.11)
            z+=g(path('M-16 -43L-70 -34L-54 -17L-95 -14L-114 0L-85 13L-45 20L-63 27L-21 32L-21 12L-32 0L-17 -5Z',I,3)+g(pointer(W),-71-12*t,0,-1.18,1.08),0,0,j,1)
            z+=g(line('M-109 86L-67 61L-74 71L-48 51M-100 -97L-70 -73L-86 -77L-47 -44',PINK,6),s=j,sy=1)
        z+=path('M0 -161L25 -69L14 -31L30 -10L17 26L23 68L0 161L-23 71L-19 29L-31 1L-8 -31L-24 -74Z',WINE,5)+path('M0 -131L10 -66L0 131L-10 74Z',PEARL)
        if act:
            z+=g(path('M-14 -171L31 -171L25 -35L13 -46L35 10L23 2L10 144L1 171L-18 171L-22 -43L-10 -31Z',W,6,PINK),s=.63+.67*sin(t*pi),sy=1)
            for d in (-1,1):
                z+=g(path('M57 -161L85 -145L40 -50L56 -62L26 39L42 -11L19 -12L44 -103Z',PEARL,3),s=d,sy=d,op=1-.5*t)
    return z+rails(w,h,t,act,True)
def zone(t,k):
    tag=k[4:];act=k.startswith('Fire')
    if tag=='SurgeRoll':return surge_roll(t,act)
    if tag=='SurgeFlood':return flood(t,act)
    if tag=='PrismPair':return double(t,act)
    return cutters(t,act,tag=='PrismRow')
def lift(t,k):
    # Artwork extends above a fixed floor mask. The blade and water never cross the footprint in X.
    q=1-.4*t
    if k=='PrismBeam':
        z=''
        for d in (-1,1):
            z+=g(path('M-126 -721L-51 -732L-103 -487L-72 -505L-123 -297L-51 -350L-98 -47L-12 -1L-93 -18L-88 -5L-125 -8Z',PINK,4),s=d,sy=1,op=.34*q)
            z+=g(path('M-115 -735L-84 -636L-102 -644L-94 -319L-115 -152L-103 -185L-104 -12L-119 -1L-123 -149Z',PEARL,5,WINE),s=d,sy=1,op=.81*q)
            z+=g(path('M-62 -727L10 -720L1 -211L-21 -225L2 -10L-53 -166L-32 -140Z',W),s=d,sy=1,op=.12*q)
            for j in range(5):
                y=-688+((j*128+t*421)%635)
                z+=g(path('M3 -25L17 -4L0 33L-15 -6Z',W if j%2 else PINK,3)+path('M11 -4L0 -16L1 11Z',COOL),d*(91-13*sin(j*2+t*6)),y,d*.93,.87,op=q)
        z+=g(facetfan(.8,True),0,-7,1.88,1.22,0,.73*q)
        z+=g(oval(0,0,103,13,PINK,4)+oval(0,-2,82,6,W),0,-14,1,q)
        return z
    z=''
    for j in range(4):
        offset=-183+121*j
        r=.67+.28*sin(t*pi+j*.9)**2
        cut=path('M-71 -2L-39 -127L-63 -102L-41 -329L-49 -304L-18 -444L-3 -379L11 -400L17 -259L41 -314L56 -149L39 -158L66 -3Z',HOT2,6,WINE)
        cut+=path('M-46 -13L-16 -176L-26 -133L-14 -332L2 -371L9 -135L28 -188L16 -40L2 -62L-9 -1Z',W)
        z+=g(cut,offset,0,.95,r,op=.22*q)
        z+=g(line('M-46 -253L-28 -356L-33 -314L-36 -126M17 -64L31 -201',FROTH,5),offset,0,1,r,op=.87*q)
        z+=g(curl(FROTH,HOT2),offset,-387*r,1.02,.95,-9,op=.90*q)
        z+=g(dots(7,7,W,9),offset-43,-378*r,op=.54*q)
        for m in range(7):
            y=-31-((m*56+348*t+19*j)%406)
            z+=g(path('M-9 17L-5 -17L5 -24L9 -10L1 10L0 -3Z',FROTH if m%2 else RED,2),offset-45+(m*19)%100,y,.74,.94,11*sin(m+t),q)
    z+=path('M-260 -468L-248 -375L-254 -222L-251 -83L-260 0Z',FROTH,3)
    return z
def scene(t,k):
    surge=k.startswith('Surge')
    tag=k[5:]; c=GOLD if surge else COOL
    z='';p=ease(t*1.45);q=rub(t,.36,.99);dist=1-.28*t
    if tag=='Gap':
        # The second attack does not select its ground point until this badge expires.
        shape=path('M-77 -3L-52 -10L-57 -21L-24 -28L-6 -43L19 -31L31 -34L51 -14L71 -14L64 6L78 19L34 20L13 36L-14 31L-29 37L-45 20L-75 15L-60 9Z',K,3,WINE)
        for d in (-1,1):
            shape+=g(pointer(FROTH if surge else PEARL),d*(55-6*t),-3,-d*.63,.68)
        if surge:
            shape+=g(drum(HOT2),0,2,.89,.93)
            for d in (-1,1):
                shape+=g(line('M-18 -32L5 -4',GOLD,5)+inkdot(-18,-32,6,FROTH),0,4,d,1,d*13*cos(4*pi*t))
        else:
            shape+=g(facetfan(t,True),0,20,.66,.72,0)
            shape+=g(path('M-10 -2L0 -32L11 -3L-1 18Z',PEARL,3),0,-4)
        return g(shape+g(arc(0,0,47,-90,359*(1-t),c,4),s=.91,sy=.85),0,-62,1+.07*sin(4*pi*t))
    if tag=='Hit':
        if surge:
            for d in [-1,1]:
                z+=g(curl(HOT2),d*(31+47*p),4-54*p,d*.61,.76,-24*d*p)
            z+=g(ring(48,14,FROTH,6),0,12*p,s=.51+.82*p,a=7*t)
            z+=spray(15,393,t,[R,HOT2,W],105,.86,gravity=44)
        else:
            for j in range(7):
                x,y=polar(-119+j*53,37+58*p)
                z+=g(path('M0 -12L22 -7L41 1L0 8L-7 3Z',PINK if j%2 else PEARL,3)+path('M-1 -7L31 2L2 5Z',COOL),x,y,s=.85-abs(j-3)*.11,a=-112+j*53+20*p)
        return g(z,op=q)
    if tag=='Break':
        for d in (-1,1):
            if surge:
                z+=g(drum(HOT2),d*(76+85*p),-90-71*p+87*t*t,d*1.19,1.08,44*t*d)
                z+=g(line('M0 -74L-81 -95L-63 -114L-116 -154',K,13)+line('M0 -74L-81 -95L-63 -114L-116 -154',FROTH,6),s=d*(.7+.63*p),sy=1)
            else:
                z+=g(facetfan(1-t,False),d*(85+46*p),-125-78*p+136*t*t,d*1.17,1.28,d*(17+132*t))
                z+=g(path('M-13 -41L17 -18L-3 12L-24 21Z',W,3),d*(80+107*p),-98+83*t*t,s=.72,a=162*t)
        z+=g(spray(22,978,t,[c,W,PINK if not surge else HOT2],190,.70,gravity=89),0,-107)
        return g(z,op=q)
    if tag=='Phase':
        for d in (-1,1):
            if surge:
                for n in range(3):
                    z+=g(curl(HOT2,FROTH),d*(76+47*n+35*p),-54-56*n-29*p,d*1.18,1.49,-d*(31+17*n))
                z+=g(path('M-65 -239L-107 -268L-88 -288L-148 -282L-113 -297L-181 -353L-137 -307L-217 -338L-139 -259Z',HOT2,4),0,30*(1-p),d,.86)
            else:
                z+=g(facetfan(p,False),d*(25+55*p),-70,d*2.7,2.89,d*(7+29*p))
                z+=g(path('M-45 -43L-168 -137L-151 -110L-210 -154L-177 -126L-212 -120L-130 -95Z',COOL,5),s=d,sy=1)
            z+=g(orbit_arc(195+81*t,117,184,37,11,c,K),0,-8,d*(.55+.68*p),1)
        emblem=drum(HOT2) if surge else facetfan(1,True)
        z+=g(emblem,0,-294-25*p if surge else -272-12*p,1.07,1.11)
    else:
        for d in (-1,1):
            for i in range(7):
                v=i/6
                a=math.radians(-58+v*92)
                xx=d*(24+(82+83*(i%3)/2)*p)*math.cos(a);yy=-147+156*p*math.sin(a)+88*t*t
                if surge:
                    art=curl(FROTH,HOT2) if i%2==0 else path('M-19 9L-7 -17L8 1L32 -6L14 20L-6 27Z',GOLD,4)+line('M-11 10L-3 16L13 9',W,3)
                else:
                    art=path('M-9 -27L21 -2L6 28L-9 7L-21 12Z',COOL if i%2 else PEARL,4)+path('M-8 -21L12 0L6 10L1 -2Z',PINK)
                z+=g(art,xx,yy,d*(.56+.29*v),.66+.32*v,d*(i*33+183*t))
            z+=g(orbit_arc(175+113*t,127,174,31,11,GOLD if surge else PEARL,K),0,-8,d*(.45+.86*p),.58+.65*p)
        z+=g(spray(33,664,t,[W,c,HOT2 if surge else PINK],241,.87,gravity=108),0,-140)
    if tag=='Out':
        for d in (-1,1):
            z+=g(path('M-26 -98Q-186 -126 -216 -193L-176 -179L-192 -202L-127 -184Q-122 -116 -26 -98Z',HOT2 if surge else PINK,4),0,68*t*t,d*(.68+.47*p),.83+.24*p,0,.84*q)
            z+=g(sheen(0,0,W),d*(79+102*p),-183+78*t*t,a=17*d)
    z+=g(spray(29,268,t,[c,W],206,.87,gravity=16,scale=1.81),0,-99)
    return g(z,0,0,.8+.20*ease(t*6),.8+.20*ease(t*6),0,.84*q)
dims={'SurgeRoll':(96,342,54,56,90),'SurgeFlood':(570,342,62,12,63),'PrismPair':(268,108,55,9,98),'PrismRow':(1620,92,52,9,59),'PrismColumn':(270,342,50,9,82)}
def streams(test=False):
    for tag,(w,h,warn,act,ppu) in dims.items():
        for active in (False,True):
            key=('Fire' if active else 'Warn')+tag
            ticks=act if active else warn;n=8 if not active or act>12 else 6
            holds=[round((j+1)*ticks/n)-round(j*ticks/n) for j in range(n)]
            sw=136 if active and tag=='SurgeRoll' else w
            yield key,holds,zone,80 if sw==136 else ppu,True,-60,(sw,h,.5,.5)
    for boss in ('Surge','Prism'):
        for tag,holds in [('Hit',[2]*7),('Break',[2]*8+[3]*2),('Phase',[3]*10),('Out',[3]*8+[4]*3)]:
            yield boss+tag,holds,scene,84 if tag=='Hit' else 56,False,764 if tag=='Hit' else 190,None
    yield 'SurgeSpout',[2]*6,lift,62,True,142,(525,476,.5,1)
    yield 'PrismBeam',[1,2,1,2,1,2],lift,64,True,142,(268,740,.5,1)
    for k in ('SurgeGap','PrismGap'):yield k,[3]*6,scene,92,True,770,None
def centered(k,steps,fn,ppu,ctrl,order,fixed,folder):
    if not fixed:
        return render(k,steps,fn,ppu,ctrl,order,fixed,folder)
    # Full-rect strips stretch to collision bounds, so use the exact half texel on odd-sized sheets.
    aw,ah,px,py=fixed
    w,h=round(aw*ppu/100),round(ah*ppu/100)
    cw,ch=w+6,h+6
    n=len(steps)
    cols=min((m for m in range(1,n+1) if m*cw<=2048 and ceil(n/m)*ch<=2048),key=lambda m:ceil(n/m)*m+.61*abs(m*cw-ceil(n/m)*ch)/max(cw,ch))
    rows=ceil(n/cols)
    full=f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cw}" height="{rows*ch}" viewBox="0 0 {cols*cw} {rows*ch}">\n'
    for i in range(n):
        x,y=3+cw*(i%cols),3+ch*(i//cols)
        ink=fn(i/(n-1),k)
        full+=f'<svg id="cel{i:02}" x="{x}" y="{y}" width="{w}" height="{h}" overflow="hidden"><g transform="translate({w*px} {h*py}) scale({w/aw:.9f} {h/ah:.9f})">{ink}</g></svg>\n'
    full+='</svg>'
    (base/'图版').mkdir(exist_ok=True)
    (base/'图版'/(k+'.svg')).write_text(full,encoding='utf8')
    im=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=full,skip_system_fonts=True,zoom=2))).convert('RGBA')
    im=im.resize((cols*cw,rows*ch),Image.Resampling.LANCZOS)
    for i in range(n):
        x,y=3+cw*(i%cols),3+ch*(i//cols)
        assert im.crop((x,y,x+w,y+h)).getbbox(),(k,i)
    im.save(folder/(k+'.png'))
    return dict(key=k,w=w,h=h,px=px,py=1-py,cols=cols,steps=steps,controlled=ctrl,order=order,ppu=ppu)
if __name__=='__main__':
    Live.streams=streams
    Live.render=centered
    Live.build(sys.argv[2] if len(sys.argv)>2 else 'all')



