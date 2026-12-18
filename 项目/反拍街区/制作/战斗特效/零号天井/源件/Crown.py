"""BACKBEAT / ZERO COURT • hand-authored vectors on the 60Hz combat clock."""
import sys,math
from pathlib import Path
work=Path(__file__).resolve().parent
sys.path.insert(0,str(work.parents[1]/'第五关双首领/源件'))
import Gates
from Gates import *
Live.here=Gates.base=work
VEL='#ff2674'; VIO='#ba84ff'; ASH='#70669c'; JET='#190e2f'; ICE='#77eaff'; CLOUD='#eceaff'
MINT='#9cffe2'; BRINE='#00485c'; DARKRED='#5a1044'; MUTE='#fd415d'; GLASS='#d1c5ff'; SAGE='#c5ff57'
def arrow_up(c=W):
    return path('M-32 0L1 -26L31 0L15 -2L21 14L3 8L-18 15L-12 -3Z',c,4)+path('M-14 -5L1 -17L13 -7L0 -10Z',W)
def cap(c=W):
    z=path('M-57 18Q-26 -44 4 -36Q39 -31 58 20L42 23Q29 -16 3 -17Q-18 -17 -39 22Z',c,5)
    return z+line('M-54 30L-27 30M29 30L54 30',c,6)+g(arrow_up(W),0,-9,.8,.8)
def speaker(c):
    z=path('M-35 -12H-25L-6 -28V27L-25 13H-35Z',c,4)
    z+=path('M3 -25L18 -11L30 -26L40 -15L27 1L39 17L28 26L15 11L2 23L-7 11L6 -2L-6 -16Z',c,3)
    return z+path('M0 -20L12 -9L7 -9Z M-28 -6H-21L-11 -15L-15 -3H-28Z',W)
def mute(t,active):
    # A narrowed far edge still has two rails and a full blocked-band silhouette.
    c=CLOUD if active else (VEL if t<.7 else PET)
    z=g(rect(-810,-65,1620,130,DARKRED),op=.76 if active else .46+.20*t)
    for j in range(-13,14):
        x=60*j
        z+=g(path('M-24 -66L-3 -66L17 -8L9 -15L31 66L6 66L-10 5L-2 17Z',VEL),x,0,1,1,0,.55 if active else .22)
        if active and j%2:
            z+=g(path('M-19 -65L18 -65L6 0L13 -7L-2 65L-8 5L-17 16Z',MUTE,3),x,0,1.1,(1 if j%2 else -1),op=.88)
            z+=g(path('M-7 -58H9L-1 -17L5 -19L-2 37L-4 -11Z',W),x,0,.55,1 if j%2 else -1,op=.75)
    for j in range(-3,4):
        x=j*236
        for d in (-1,1):
            for u in range(3):
                h=12+23*(.5+.5*sin(j+u*2+t*2*pi))+(16 if active else 0)
                z+=g(rect(52+10*u,-h,6,h*2,K)+rect(53+10*u,-h+2,4,h*2-4,c),x,0,d,1,op=.60)
        z+=g(path('M-54 -2L-29 -39H27L52 1L28 39H-27Z',JET,4,K)+g(speaker(c),0,0,.91),x,0,1.03,1.07 if active else .89+.13*t)
    for d in (-1,1):
        edge=rect(-810,-65,1620,10,K)+rect(-809,-64,1618,5,VEL)
        edge+=rect(-810,-64,810*(1 if active else t),5,W)+rect(810*(0 if active else 1-t),-64,810*(1 if active else t),5,W)
        for i in range(-8,9):
            edge+=g(path('M-31 0H20L37 11H2L-6 7H-18Z',c,3),i*94,-59,.86,.92)
        z+=g(edge,sy=d)
        z+=g(rect(-810,-65,6,130,K)+rect(-809,-64,3,128,c),s=d,sy=1)
    return z
def ribbon(t):
    z=g(rect(-810,-52.5,1620,105,'#063a40'),op=.75)+g(rect(-810,-44,1620,88,'#68ffc7'),op=.23)
    for d in (-1,1):
        edge=rect(-810,-52.5,1620,14,K)+rect(-810,-51,1620,7,SAGE)+rect(-810,-42,1620,3,MINT)
        for j in range(-4,5):
            x=184*j
            edge+=g(path('M-41 0H41L13 26L0 33L-14 26Z',K)+path('M-35 2H35L0 27Z',SAGE)+path('M-21 1H21L0 13Z',W),x,-49,1,.93+.14*sin(t*pi*2))
            edge+=g(path('M-59 1H-35L-26 7H-50Z M59 1H35L26 7H50Z',W),x,-50)
        z+=g(edge,sy=d)
    for j in range(-4,4):
        x=j*184+92
        z+=g(oval(0,0,20,18,'#12443f',3,K)+oval(0,0,14,13,K,4,MINT)+oval(0,0,5,5,SAGE)+arc(0,0,18,115,48,W,3),x,0,.87,.75)
        z+=g(line('M-54 0H-28M28 0H54',MINT,2),x,0,op=.51)
    return z
def curtain(t):
    # Leave the bottom 1.09 m completely transparent, clear of the 1.0528 m projected safe lane.
    z=''
    for j in range(-5,6):
        x=145*j
        drop=188+22*cos(4*pi*t+j*1.56)
        y=-360+14*sin(2*pi*t+1.8*j)
        art=path('M-39 0L-15 23L-3 4L33 -3L9 46L6 23L-7 188L-15 92L-23 128Z',VEL,3)
        art+=path('M-22 23L-9 32L21 5L-6 66L-10 118Z',CLOUD)
        art+=path('M-32 0L-15 -18L-6 1L12 -21L6 4L18 -1L-4 17Z',VIO,3)
        z+=g(path('M-72 5L-24 34L-18 12L21 49L76 4L53 57L32 55L4 179L-7 105L-21 132L-58 59Z',DARKRED,4)+line('M-72 5L-23 40L-22 18L23 54L76 4',VEL,4),x,y,sy=drop/206,op=.55)
        z+=g(art,x,y,.97+.32*(j%2),drop/208,op=.73 if j%2 else .6)
        z+=g(line('M-49 15L-49 207M39 26L39 160',PET,2),x,y,sy=drop/213,op=.51)
        z+=g(path('M-8 0L1 -17L7 0L1 31Z',PET,3),x-23,y+drop*.83,s=.79,sy=.78)
    return z

def ground(t,active):
    # Flat broken record grooves flow towards the centre before three low ridges cut across.
    z=g(rect(-810,-171,1620,342,'#132048'),op=.39+.17*t if not active else .62)
    aqua='#3accf8'
    for d in (-1,1):
        z+=g(rect(-810,-171,1620,9,K)+rect(-810,-169,1620,4,aqua)+rect(-810,-170,810*(1 if active else t),5,W)+rect(810*(0 if active else 1-t),-170,810*(1 if active else t),5,W),sy=d)
        z+=g(rect(-810,-171,8,342,K)+rect(-809,-170,4,340,aqua),s=d,sy=1)
    for j in range(-3,4):
        y=43*j
        z+=g(line('M-804 0H804',aqua,3),0,y,op=.41 if active else .18)
        for d in (-1,1):
            q=(t*1.5+j*.43)%1
            for i in range(4):
                x=196*i+(1-q)*193
                z+=g(path('M-46 0H24L60 -5H81L48 4H-22Z',ICE),d*x,y+8,d,.94,op=.45)
    if not active:
        for i in range(-3,4):
            x=i*236
            for y in (-80,80):
                z+=g(path('M-99 -3L-59 -12L-43 -43H46L60 -12L99 -3L66 3L48 38H-45L-68 2Z',JET,3,BRINE),x,y,.94,.94,op=.89)
                z+=g(cap(W if t>.76 else ICE),x,y+7-9*t,.89,.89)
                for d in (-1,1):
                    z+=g(path('M-14 12L0 -4L14 12L9 20L0 11L-10 20Z',ICE,3),x+d*79,y-13-7*t,.92,.92)
                    z+=g(path('M-11 12L0 0L11 12L8 19L0 12L-8 19Z',VIO,2),x+d*79,y+5-7*t,.8,.85)
        for j in range(-5,6):
            x=j*143
            z+=g(path('M-68 0L-29 -6L-21 3L1 -20L19 1L38 -5L69 0L21 5L0 -7L-18 9L-36 1Z',aqua,3),x,3,sy=.54+.61*t)
        return z
    for j in range(-1,2):
        y=106*j
        for i in range(-4,5):
            x=i*191
            amp=.74+.25*cos(j*.94+i*1.34+2*pi*t)
            q=path('M-106 7L-81 2L-100 -18L-38 -9L-16 -28L-9 -17L3 -62L16 -24L21 -34L37 -17L96 -25L69 -4L102 5L60 19L8 19L-29 32L-23 20L-106 19Z',aqua,5)
            q+=path('M-105 6L-89 3L-23 5L-9 -10L3 -38L14 -5L22 -13L52 0L113 2L89 10L36 6L0 15L-26 11Z',W)
            q+=path('M-53 18L-17 22L-33 31L6 22L45 25L14 27L-24 39Z M27 -31L48 -53L39 -36Z',VIO,2)
            z+=g(q,x,y+7*sin(i+t*4),1,amp)
    for j in range(-3,4):
        z+=g(oval(0,0,58,35,JET,4)+cap(ICE),j*237,1,.78,.78)
    return z
def dash(t,k):
    if k=='ZeroCurtain':return curtain(t)
    if k=='ZeroSafe':return ribbon(t)
    return mute(t,k.startswith('Fire')) if k.endswith('Mute') else ground(t,k.startswith('Fire'))
def shell(r,lo,hi,w,shade,blink):
    # Ink-black record segment, serrated ends and paired highlights on the grooves.
    def pos(a,r):return ' '.join(f'{u:.3f}' for u in polar(a,r))
    z=path(f'M{pos(lo,r)} A{r} {r} 0 0 1 {pos(hi,r)} L{pos(hi-3,r-w*.55)} L{pos(hi+1,r-w)} A{r-w} {r-w} 0 0 0 {pos(lo+2,r-w)} L{pos(lo-2,r-w*.72)}Z',K,2,shade)
    z+=arc(0,0,r-5,lo+4,hi-lo-7,shade,4)+arc(0,0,r-w+6,lo+6,hi-lo-10,VIO,1.8)
    z+=arc(0,0,r-11,lo+8,hi-lo-14,ASH,1.9)+arc(0,0,r-15,lo+2,(hi-lo-7)*.61,GLASS,1.6)
    z+=arc(0,0,r-3,lo+3+blink*.35*(hi-lo),(hi-lo)*.27,CLOUD,5)
    return z
def shift(t):
    age=round(t*21)
    p=clamp((age-4)/8)
    f=ease(p)
    fall=ease(clamp((age-11)/9))
    w=clamp((21-age)/4)
    z=''
    for i in range(8):
        a=-178+45*i+min(age,5)*2
        theta=a+22
        u,v=polar(theta,18+42*(i%3))
        deg=sin(7*i)*17*f
        bx=(18+abs(u))*f*(1 if u>0 else -1)
        by=v*f-116*fall
        seg=shell(140-14*min(1,age/4),a+1,a+42,32,CLOUD if age in (4,5) else VIO,p)
        z+=g(seg,bx,by,1+f*.29,1+f*.29,deg,op=1-fall*.90)
        if age>=5:
            x,y=polar(theta+deg,169+f*98)
            z+=g(path('M-33 -6L-13 -11L47 -4L-2 6L-8 2L-39 10Z',VIO,4)+path('M-20 -5L30 -3L-8 1Z',GLASS),x,y-58*fall,.9,.88,theta+deg,op=.87*(1-fall))
    for side in (-1,1):
        if age>=3:
            for n in range(3):
                r=124+f*162+25*n
                z+=g(arc(0,0,r,-50+3*n+p*120,74-16*n,[GLASS,VIO,ICE][n],6-n),s=side,sy=.68,op=.71*clamp((18-age)/6))
        if age>=8:
            z+=g(orbit_arc(35+fall*121,139,156+80*fall,142+46*fall,19,GLASS,ASH),0,-42*fall,side,1,13*fall,op=.84)
            if age>=12:
                z+=g(orbit_arc(166+fall*55,78,207+66*fall,149+42*fall,13,VIO,K),0,-76*fall,side,1,op=.86)
                for j in range(3):
                    z+=g(line('M-3 99L-8 38L-3 42L3 -82L5 27L14 9Z',GLASS if j==0 else VIO,4),side*(160+32*j),-23-j*26-64*fall,side,.84,-side*19)
            for j in range(10):
                x=135+17*(j%4)+122*sin(j*1.58)*.49+82*f
                y=88-15*j-196*fall
                z+=g(path('M-11 18L-5 -7L14 -32L1 13Z',VIO if j%2 else ICE,3),side*x,y,side*.77,.89,side*(8+8*j*fall),op=.8)
    z+=g(spray(37,724,p,[GLASS,VIO,ICE],258,.88,scale=1.4),op=.94)
    return g(z,0,-192,op=w)


def pieces(t,k):
    f=ease(t);q=clamp((1-t)*2);z=''
    if k=='ZeroShift':return shift(t)
    if k=='ZeroCrashGap':
        for d in (-1,1):
            z+=g(oval(0,0,54,41,JET,4,ICE)+g(cap(ICE if t<.6 else W),s=.84),d*(189+13*t),-54-24*t,1,1,-d*(12-11*t))
            z+=g(path('M-23 0L-99 -20L-35 -14L-53 -29L-6 -16Z',ICE,3),d*149,-37-15*t,d,1)
        return z
    if k=='ZeroEvade':
        for d in (-1,1):
            z+=g(arc(0,0,51+36*f,-51+41*f,84,MINT,5)+arc(0,0,59+36*f,-41+38*f,57,W,3),s=d,sy=.81)
            z+=g(path('M-9 10L-28 1L-15 -5L-30 -20L1 -7L20 -25L15 2Z',MINT,3),d*(55+42*f),-20-41*f,d*.59,.59)
        return g(z,op=q)
    if k.endswith('Hit'):
        high=k=='ZeroMuteHit'
        c=VEL if high else ICE
        for d in (-1,1):
            z+=g(arc(0,0,50+24*f,-39+47*t,69,c,4)+arc(0,0,43+24*f,-32-14*t,52,W,3),s=d,sy=.81)
            if high:
                for i in range(3):
                    z+=g(path('M-12 -51L10 -26L4 51L-3 23L-13 34Z',c,4)+path('M-6 -32L2 -12L0 22Z',W),d*(26+i*16+43*f),-18+61*f-i*9,d*.84,1.1-.18*i,-9*d)
            else:
                z+=g(path('M-4 25L15 -19L14 -1L67 -46L51 -3L81 -2L41 21L16 19Z',ICE,4)+path('M8 22L49 -22L33 7L56 5L32 12Z',W),d*(18+43*f),19+12*t,d,1,-d*16*f)
        z+=spray(21,632,t,[c,CLOUD,VIO],109,.67,gravity=26,scale=1.44)
        return g(z,op=q)
    release=k=='ZeroCrown';broken=k=='ZeroBreak'
    for d in (-1,1):
        if release:
            z+=g(orbit_arc(69+93*f,104,233+42*f,183+41*f,18,VIO,ASH),0,-178,d,1)
            for i in range(4):
                z+=g(path('M-13 -61L2 -71L28 -109L16 -56L42 -76L6 -16L-9 12Z',ICE if i==0 else GLASS,5),d*(111+i*34+45*f),-261-53*f+31*i,d*.7,.74,d*17)
        elif broken:
            z+=g(path('M-34 -123L5 -94L-13 -55L30 -33L22 -18L71 19L25 7L1 -19L6 -23L-45 -48L-23 -81Z',W,6),d*(78+51*f),-128+46*t,d,1,-d*13*t)
            z+=g(shell(102,-77,18,38,ICE,t),d*(69+65*f),-131+54*t,d,1,69*d*t)
        else:
            for i in range(4):
                z+=g(path('M-48 -9L-8 -16L-14 -5L61 -3L23 6L28 16L-21 12Z',VIO,4)+path('M-31 -8L41 -3L-20 1Z',W),d*(90+123*f),-103-50*i+103*t*t,d*.94,.92,-d*(i*16+8))
            for i in range(3 if broken else 6):
                xx=55+(97+19*i)*f
                yy=(-130+34*i)-114*f+123*t*t
                z+=g(shell(98,-50,-7,31,ICE if i%2 else VIO,t),d*xx*.85,yy,d*.8,.8,d*(20+i*45+127*t))
            z+=g(orbit_arc(35+87*t,120,192+55*f,43+24*f,9,GLASS,K),0,-8,d,1)
        z+=g(spray(22,909,t,[ICE,VIO,CLOUD],215,.78,gravity=42,scale=1.46),0,-135,d,1)
    return g(z,op=.91*q)
def streams(test=False):
    def holds(n,ticks):return [round((i+1)*ticks/n)-round(i*ticks/n) for i in range(n)]
    for k,h,n,d,ppu in [('ZeroMute',130,9,72,54),('ZeroCrash',342,8,48,54)]:
        for active in (False,True):
            yield ('Fire' if active else 'Warn')+k,holds(6 if active else n,10 if active else d),dash,ppu,True,-58,(1620,h,.5,.5)
    yield 'ZeroSafe',holds(8,72),dash,58,True,-56,(1620,105,.5,.5)
    yield 'ZeroCurtain',holds(6,10),dash,45,True,134,(1620,395,.5,1)
    for k,n,ticks,ppu,order in [('ZeroShift',21,78,46,140),('ZeroCrown',8,20,50,140),('ZeroCrashGap',6,18,72,140),
            ('ZeroMuteHit',7,14,84,764),('ZeroCrashHit',7,14,84,764),('ZeroEvade',7,14,84,744),('ZeroBreak',9,22,58,170),('ZeroOut',12,40,56,170)]:
        yield k,holds(n,ticks),pieces,ppu,k=='ZeroCrashGap',order,None
if __name__=='__main__':
    Live.streams=streams
    Live.render=Gates.centered
    Live.build(sys.argv[2] if len(sys.argv)>2 else 'all')

