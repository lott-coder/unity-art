"""BACKBEAT · 巡查队的矢量分件。设计单位 y 向下，原点在鞋底。"""
from math import *
from contextlib import contextmanager

K='#100c1b'; S='#251d35'; M='#433752'; V='#786591'; G='#baa9c0'; W='#fff1d7'
R='#f82c43'; D='#991737'; B='#51132e'; H='#ff805b'; L='#ffca97'
Y='#ffae41'; O='#c45627'; T='#ffdc76'; A='#874033'; E='#d47349'
SK,BA,TR,DJ='Skater','Bass','Treble','Drop'
roles=(SK,BA,TR,DJ)
# hip level, width, shoulder level, half width, arm length, shin, trouser width, shoe scale
form={SK:(69,12,40,18,31,32,13,.89),BA:(74,22,55,34,40,38,18,1.14),TR:(103,9,52,16,37,49,9,.86),DJ:(96,15,56,25,42,46,14,1.03)}
def line(p,c=K,w=2.5):
    path(p,'none',w,c)
def path(p,c=K,w=0,stroke=K):
    width=f' stroke="{stroke}" stroke-width="{w}"' if w else ''
    out.append(f'<path d="M{p}" fill="{c}"{width}/>')
def el(x,y,r,c,w=0,ry=None):
    out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r if ry is None else ry:.2f}" fill="{c}" stroke="{K}" stroke-width="{w}"/>')
@contextmanager
def grp(x=0,y=0,a=0,s=1,t=None,n=''):
    label=f' id="{n}"' if n else ''
    out.append(f'<g{label} transform="translate({x:.3f} {y:.3f}) rotate({a:.3f}) scale({s:.4f} {s if t is None else t:.4f})">')
    yield
    out.append('</g>')
def bars(x,y,a=0,c=K):
    with grp(x,y,a):
        path('0 0h3l-3 6h-3z M5 0h3l-3 6h-3z M10 0h2l-3 6h-2z',c)
def dots(x,y,c=K,s=1):
    with grp(x,y,0,s):
        for i in range(3):
            for j in range(4-i):
                el(3.5*j+i*1.8,i*3.6,1.1-i*.21,c)
def record(r,core=R,ring=G):
    with grp(s=r/16):
        el(0,0,16,ring,3);el(0,0,13,K)
        path('-11 1Q-12 -9 -3 -11L-5 -7Q-9 -6 -11 1M4 11L8 5L11 4Q8 10 4 11',V)
        el(0,0,6.8,core);el(0,0,2,K);path('-3 -3l2 -2h3l-3 2Z',W)
def shoe(k,x,y,a,front):
    b=form[k][-1]
    with grp(x,y,a,b,b):
        if k==SK:
            path('-13 -6L-16 -14L-5 -11L8 -13L11 -7L26 -5L30 0L26 6L-11 6Z',W if front else V,3.8)
            path('-13 1L19 2L30 -2L27 7L-12 7Z',K)
            for ix in (-7,6,19):
                el(ix,8,5.3,H if front else R,2.6);el(ix,8,2,K)
            path('-12 -8L0 -12L9 -9L6 -4L20 -6L10 0L-3 -1L-12 1Z',R if front else D)
            path('-6 -8L8 -10L6 -6L-6 -5Z M-2 -4L10 -6L9 -3L0 -1Z')
        else:
            path('-13 -13L5 -16L13 -6L17 -5Q29 -5 32 5L29 11L-13 11L-16 8Z',W if front else G,3.8)
            path('-12 -12L3 -14L14 0L24 -1L19 3L10 4L-3 0L-11 4Z',R if k!=TR else M)
            path('-14 -3L-6 -4L0 1L15 3L25 1L30 3L23 6L-13 6Z M1 -6L12 -9L14 -6L4 -3Z M6 -2L17 -5L19 -3L9 0Z')
            path('-12 7L19 7L12 10H-11Z',V)
            if k==BA: path('-16 7L28 7L31 3L31 11H23L21 9L18 12H-3L-6 10L-9 12H-16Z')
            if k==DJ: path('-14 -12L6 -14L9 -10L-14 -6Z',Y,1.8)
            if k==TR: path('-14 -16L5 -22L9 -9L-12 -4Z',R,2.5)
def v(a,l):
    return cos(radians(a))*l,sin(radians(a))*l
def add(p,b):
    return p[0]+b[0],p[1]+b[1]
def link(p1,p2):
    x,y=p2[0]-p1[0],p2[1]-p1[1]
    return degrees(atan2(y,x)),hypot(x,y)
def leg(k,p,f,front):
    x,y,a=f
    foot=(x, y-(14.6 if k==SK else 12.8)*form[k][-1])
    ang,d=link(p,foot)
    n=min(form[k][5]*.86,sqrt(max(0,form[k][5]**2-(d/2)**2)))
    knee=add(add(p,v(ang,d/2)),v(ang-90,n))
    w=form[k][6]
    if knee[1] > -w-5 and p[1] < 0: knee=(knee[0],-w-5)
    c,h,shadow=(M,V,S) if front else (S,M,K)
    if k==SK: c,h,shadow=(G,W,V) if front else (V,G,M)
    if k==DJ: c,h,shadow=(S,M,K) if front else (S,M,K)
    with grp(n='lead-leg' if not front else 'near-leg'):
        for upper,(start,end) in enumerate(((knee,foot),(p,knee))):
            a0,l=link(start,end)
            with grp(*start,a0-90,w/12*(1 if upper else .84),l/38):
                if upper:
                    path('-10 -6L10 -8L14 2L12 10L15 18L12 23L16 32L12 42L0 47L-11 43L-14 35L-11 32L-16 17L-13 8Z',c,3.9)
                    path('-10 4L4 5L-7 16L5 10L-7 29L4 27L-9 36L4 41L-10 42L-13 36L-9 31L-13 17Z',shadow)
                    path('3 3L10 0L12 12L9 11L13 18L10 23L8 15L4 25L7 9Z',h)
                    path('-5 37L6 30L12 30L5 33L8 35Z',shadow)
                    if front and k!=TR:
                        path('-13 12L0 14L-2 27L-14 26Z',c,2)
                        path('-13 12L1 13L0 18L-7 19L-13 16Z',R if k!=SK else W,2)
                        path('-10 25L-3 21L-5 26Z',shadow)
                    if k==TR: path('5 -2L9 0L9 25L6 22L7 37L3 25Z',R)
                    if k==BA: bars(1,19,-15,G if front else V)
                else:
                    path('-11 -3L10 -3L14 8L11 13L14 19L9 27L12 35L-11 38L-14 30L-10 26L-15 13Z',c,4.3)
                    path('-11 4L7 8L-6 13L-4 21L8 17L0 26L-6 27L-1 32L-10 34L-11 30L-7 26Z',shadow)
                    path('1 4L11 6L9 13L10 20L4 20L7 9Z',h)
                    if k in (TR,DJ): path('-11 17L9 21L8 28L-9 23Z',W if front else V)
                    if k==SK: path('-11 14L10 13L8 30L-9 30Z',S,2); path('-10 18L9 17V22L-9 23Z',R)
        shoe(k,*foot,a,front)
    return knee
def tails(k,flutter):
    if k==TR:
        with grp(-7,-12,flutter*.7):
            path('4 -14Q-7 30 -42 69L-39 49L-61 71Q-35 24 -27 -17Z',B,4)
            path('-26 -17Q-27 18 -57 65L-37 43L-39 57L-22 31L-26 33L-12 5Z',R)
            path('-25 -5L-36 32L-28 19L-20 2Z',H)
            path('-9 -10L27 59L4 44L6 56L-24 1Z',S,4)
            path('-8 19L20 52L4 40L-8 29Z',D)
    if k==DJ:
        with grp(-5,-5,flutter*.55):
            path('-20 -39Q-43 -6 -48 8L-41 5Q-60 34 -87 54Q-65 54 -53 46L-62 57L-21 42L-26 51L4 38L3 -24Z',B,4.3)
            path('-21 -27L-42 3L-32 -3L-50 22L-43 19L-78 51Q-39 44 -28 26L-39 44L-22 36L-11 13Z',R)
            path('-32 20L-41 35L-34 31L-52 47L-28 36L-19 26Z',D)
            path('-49 28L-61 43L-51 40L-72 49Z',H)
            path('-5 -19L21 -15L33 26L50 44L14 34L17 41L-8 16Z',D,4)
            path('19 1L35 34L24 26Z',R)
def folded(k):
    if k in (TR,DJ):
        path('-23 -17L23 -24L56 -12L83 2L56 0L64 5L4 4L-32 -2L-78 2L-68 -6L-98 -5L-71 -14Z',B,3.4)
        path('-17 -9L-52 -8L-47 -3L-91 -7L-66 -10L-69 -12L-24 -14L8 -17L57 -9L76 0L47 -2L51 -5L29 -5Z',R)
def sash(k,a):
    if k==SK:
        with grp(-13,-36,a):
            path('4 -9Q-22 -5 -53 -20L-44 -8L-66 -9Q-35 12 2 1Z',D,3.5)
            path('-55 -6Q-25 6 -4 -3L-19 3Q-46 2 -55 -6',R)
            path('-11 -4Q-29 12 -47 9L-38 16L-50 21Q-23 22 0 -1Z',R,3)
    if k==TR:
        with grp(-12,-54,a):
            path('4 8Q-46 8 -54 -26L-46 -20L-48 -35Q-31 -14 4 -6Z',R,3.2)
            path('-39 -18L-11 -5L-25 -6L-35 -8Z',H)
            path('-7 -5L-66 -18L-53 -8L-61 -5L-8 2Z',D,3)
def waist(k):
    b=form[k][1]
    with grp(0,0,0,(b+11)/24,1):
        path('-24 -7L20 -10L24 6L13 12L-4 16L-23 8Z',S if k!=SK else V,3.5)
        path('-23 -3L21 -6L20 1L-21 5Z')
        path('5 -5L15 -6L16 2L5 3Z',Y if k==DJ else G,1.5)
        path('-18 -3L-13 -4L-13 6H-17Z',V)
def top(k):
    if k==SK:
        path('-24 -41Q-17 -52 7 -50L20 -46L27 -28L20 -21L22 -12L26 -7L16 -3L-10 0L-28 -7L-23 -17L-29 -26Z',R,4)
        path('-22 -34L-5 -35L8 -30L21 -32L20 -20L9 -11L18 -10L-11 -4L-24 -8L-16 -14L-21 -19Z',D)
        path('-22 -37L-12 -41L-3 -35L5 -34L-7 -28L9 -25L-4 -17L7 -15L-14 -10L-23 -13L-17 -18Z',B)
        path('2 -39L27 -36L24 -29L16 -27L11 -14L5 -26L-9 -30Z',W,2.2)
        path('1 -31L23 -34L9 -28Z')
        path('-19 -6L23 -12L24 -6L-10 1L-24 -2Z',S,2.8)
        path('-14 -3L1 -7L-3 -4Z',W)
        path('-21 -33L-39 -51L-30 -50L-34 -59Q-12 -63 13 -46L21 -40L0 -35Z',D,3.8)
        path('-32 -53L-12 -55L6 -46L-7 -47L-6 -43Z',H)
        line('13 -35L7 -16 M16 -35L18 -22',K,2)
    elif k==BA:
        path('-37 -58L-13 -67L19 -62L38 -55L44 -36L38 -30L41 -18L35 -5L15 0L-24 1L-38 -7L-47 -28Z',D,4.3)
        path('-22 -60L25 -59L37 -51L38 -44L41 -35L30 -30L-35 -33Z',R)
        path('-8 -56L24 -60L37 -45L16 -41Z',H)
        path('1 -59L19 -56L31 -18L26 -5H11Z',K)
        path('3 -49L17 -45L23 -29L16 -20Z',M)
        path('-37 -42L1 -34L7 -26L28 -31L40 -38L38 -26L31 -23L8 -16L-40 -28Z',W,3)
        path('-31 -33L-4 -29L3 -23L-22 -26Z',G)
        path('-39 -25L-6 -18L2 -11L-22 -15L-6 -6L-32 -7Z',B)
        line('9 -30L16 -1',K,3);bars(21,-17,-15,K)
        path('-32 -11L-4 -6L32 -10L31 -2L-14 3L-32 -2Z',S,3)
        path('-28 -45L-37 -72L-17 -69L12 -55L35 -65L33 -48L16 -40Z',K,4)
        path('-31 -67L-16 -65L6 -53L-26 -58Z',V)
    elif k==TR:
        path('-17 -59L1 -65L19 -58L25 -45L15 -19L23 -2L-13 7L-22 2L-15 -16L-23 -41Z',M,3.8)
        path('-12 -55L13 -61L19 -46L10 -20L17 -3L-12 0L-15 -8L-6 -26Z',S)
        path('5 -55L17 -51L8 -12L-8 -55Z',R,2.4)
        path('0 -49L8 -31L13 -53L8 -23Z',W)
        path('-16 -59L-8 -55L9 -16L-12 -35L-6 -37L-20 -43Z',G,2.2)
        path('-21 -8L17 -14L20 -8L-19 -1Z',K)
        bars(-11,-9,-10,H)
        path('-18 -45L-25 -68L-4 -61L13 -62L24 -68L17 -52L7 -44Z',D,3)
        path('-21 -62L-5 -58L17 -58L10 -52L-14 -54Z',R)
    else:
        path('-30 -58L11 -67L30 -54L33 -34L24 -15L32 1L-16 5L-32 -7L-24 -23L-36 -33Z',R,4.5)
        path('-19 -46L9 -30L2 -19L11 -7L-3 -2L-24 -7L-18 -14L-28 -30Z',D)
        path('-3 -56L24 -51L22 -28L25 -6L7 -2L-12 -49Z',K,2.5)
        path('1 -44L20 -49L19 -33L8 -25Z M11 -16L18 -23L21 -10Z',M)
        path('-21 -52L9 -5L-18 -26L-11 -29L-25 -37Z M24 -50L25 -13L35 -38L31 -39L36 -51Z',W,3)
        path('-16 -47L5 -11L-10 -27L-5 -27Z',Y)
        path('-4 -7L30 -12L32 -4L0 1Z',K)
        path('13 -9L24 -11L24 -4L14 -2Z',Y,1.5)
        line('-8 -54Q4 -21 15 -19Q23 -25 21 -54',K,6)
        line('-8 -54Q4 -21 15 -19Q23 -25 21 -54',Y,3.6)
        with grp(15,-20): record(9,Y,T)
        path('-28 -39L-47 -43L-40 -49L-57 -60L-44 -61L-57 -73L-36 -70L-46 -83L-23 -76L-18 -84L6 -65L26 -77L24 -68L42 -71L36 -60L47 -61L36 -50L44 -49L22 -39L22 -54L8 -45L-2 -51L0 -42L-19 -50L-13 -39Z',W,4)
        path('-51 -70L-32 -64L-39 -76L-19 -67L-21 -73L4 -57L-1 -55L-26 -63L-20 -56L-39 -64Z',L)
        path('-48 -57L-29 -55L-31 -60L-11 -50L-16 -58L5 -48L-1 -51L-2 -46L-23 -55L-19 -45L-36 -47L-32 -51Z M22 -57L38 -65L31 -55L41 -56L25 -46Z',G)


def cans(x,y,a):
    with grp(x,y,a):
        path('-17 2Q-23 -31 6 -28Q24 -29 20 -2L15 -10Q11 -28 -7 -19L-9 0Z',Y,3.5)
        el(-13,0,13,R,3.5);el(-13,0,10,K)
        with grp(-13,0): record(8.8,Y,T)
        path('-21 1L-19 10L-10 13L-14 16L-24 11L-26 2Z',H,2)
def face(k,z,slip):
    if k==SK:
        path('-20 -10L6 -19L21 -9L19 6L10 16L-1 14L-18 4L-24 9L-22 1L-33 -4L-24 -6L-31 -15Z',K,4)
        path('-4 5L16 2L10 11L5 10Z',W)
        path('0 4L5 9L6 3L9 8L10 2Z')
        path('-11 0L3 -4L-7 6Z',D)
        path('-23 -7Q-25 -25 -7 -27Q10 -31 18 -15L37 -14L30 -9L-1 -6L-21 -1Z',R,4)
        path('-21 -7Q-21 -21 -8 -24L-3 -23L-12 -14L-12 -9L4 -13L17 -12L-4 -7Z',D)
        path('-15 -21Q-7 -27 3 -24L-6 -22L-10 -17Z M0 -12L11 -13L4 -20L10 -17L14 -13L28 -13L17 -11Z',H)
        path('-26 -8L-19 -10L-14 -3L-25 0L-29 -2Z',M,2.7)
        path('-1 -17L4 -19L2 -14L7 -15L-2 -9L0 -13L-5 -13Z',W)
        path('-3 -5L31 -10L22 -7L16 -5Z',W)
        if z: path('4 -3L18 -5L7 1Z',R)
        else: path('2 -4L19 -6L16 -1L9 1Z',Y); path('9 -4L17 -5L12 -2Z',W)
        el(-12,0,6.5,S,2);bars(-16,-2,-8,H)
    elif k==BA:
        path('-20 -12L-12 -26L13 -24L21 -10L20 6L14 18L-6 16L-21 2Z',A,4)
        path('0 -17L17 -16L20 -3L18 8L11 13L3 11L7 5L-2 -5Z',E)
        path('-15 -3L-20 -13L-21 -27L-14 -26L-15 -32L14 -31L21 -34L21 -23L17 -17L-5 -16Z',K,3.3)
        path('-16 -26L-12 -28L16 -27L19 -31L16 -23L-13 -22Z',Y)
        path('-19 -4L-8 -2L-8 4L0 6L3 3L13 7L18 4L19 14L14 21L-5 20L-19 9Z',K,2)
        path('-8 13L11 16L14 14L11 18H-2Z',M)
        path('3 7L14 9L13 11L0 10Z',W)
        path('-17 -13L4 -10L24 -14L20 -3L10 -1L6 -5L3 -1L-9 -3Z',R,3)
        path('-12 -11L-3 -9L-6 -6Z M12 -9L21 -12L17 -8Z',W)
        path('6 -5L13 1L7 2Z',H,1.2)
        el(-16,0,5.7,E,2.4)
        el(-14,5,3,Y,1.7)
    elif k==TR:
        path('-12 16L-12 2L11 -3L9 17L0 24Z',M,3)
        path('-15 -12L-27 -37L-15 -31L-8 -12Z M-11 -17L-13 -43L-4 -36L-3 -14Z',R,3.2)
        path('-25 -9L-10 -14L-4 -12L19 -20L22 16L-3 9L-17 11L-26 7Z',W,3.8)
        path('-25 0L-5 -6L-2 8L-17 9L-25 6Z',D)
        path('-6 -3L21 -13L21 15L-1 8Z',G)
        path('-3 -10L2 -12L5 12L-4 10Z',K)
        bars(-23,-7,0,K)
        el(21,-2,12,R,3.5,21);el(23,-2,8,K,0,17)
        el(24,-2,4.5,D if z else R,0,11)
        if not z: el(25,-2,2.8,W,0,6.5)
        path('16 -18Q19 -21 24 -20L20 -16L17 -10Z',L)
        path('-13 10L4 6L9 10L-6 15Z',S,2.3)
    else:
        path('-18 -20L13 -24L21 -13L19 -3L23 3L19 4L16 16L8 20L-10 13L-23 -3Z',A,4)
        path('1 -18L18 -15L17 -4L21 3L16 3L15 10L7 12L4 8L9 5L-3 3Z',E)
        path('-14 -4L-6 0L-3 9L3 12L9 10L13 14L17 12L15 20L9 23L-8 18L-17 8Z',S,2.7)
        path('13 13L-1 11L-9 8L-3 14L-6 14L7 19L15 18Z',K)
        path('-3 3L17 6L13 11L6 10Z',W,2)
        path('11 6L11 10L14 10L15 7Z',Y)
        if z:
            path('-10 -8L4 1L18 -2L22 -8L4 -4Z')
            line('-1 -3L3 1 M16 -6L12 -1',K,1.8)
        else:
            path('-11 -11L7 -7L28 -16L18 -2L10 0L7 -3L3 1L-5 -2Z',K,2.8)
            path('-10 -10L5 -7L2 -2L-4 -4Z M10 -7L22 -12L16 -5L12 -4Z',Y)
            path('-6 -8L-1 -7L-3 -5Z M13 -7L20 -11L16 -8Z',W)
        path('-19 5L-31 1L-27 -6L-42 -7L-34 -15L-49 -19L-33 -22L-45 -34L-25 -31L-33 -45L-13 -38L-12 -50L3 -39L14 -49L13 -37L32 -42L27 -31L39 -32L25 -18L13 -15L8 -8L-4 -16L-15 -8Z',W,3.9)
        path('-40 -19L-14 -21L-30 -32L-9 -25L-16 -35L3 -28L8 -37L10 -28L27 -35L20 -23L31 -27L17 -17L12 -17L8 -11L-3 -17L-11 -8L-20 0L-31 -3L-24 -11Z',Y)
        path('-33 -16L-16 -18L-12 -15L-3 -22L10 -15L17 -21L30 -25L23 -18L13 -15L8 -11L-3 -17L-13 -10L-19 1L-29 -3L-22 -9Z',O)
        path('-28 -41L-8 -34L-10 -44L1 -36L-2 -31Z M10 -25L26 -38L20 -29Z',T)
        path('-7 -31L3 -23L11 -25L8 -22L1 -21Z',K)
        if slip<.01: cans(-2,0,-6)
        el(-8,12,2,Y,1.5)
def glove(kind,near):
    c=G if near else V
    if kind in ('cue','two','reach'):
        if kind=='reach':
            path('-6 -5L3 -10L7 -19L12 -18L10 -9L23 -13L25 -10L15 -4L29 -5L30 -1L16 2L27 5L25 9L14 7L19 11L17 14L6 9L0 9L-5 6Z',c,3.4)
            path('0 -7L7 -10L13 -4L9 2L15 8L0 6Z',S)
        else:
            path('-6 -7L0 -7L10 -16L15 -15L12 -9L31 -10L32 -5L15 -1L17 5L12 12L1 10L-5 6Z',W if near else G,3.3)
            if kind=='two':
                path('8 -3L30 4L28 9L15 6L10 12L4 6Z',W,3)
            path('-4 -5L5 -11L10 -7L6 0L15 4L11 10L1 8L-4 6Z',S)
            line('10 1L8 6 M14 3L12 8',K,1.8)
        return
    path('-5 -7L1 -11L13 -11L18 -7L18 5L14 10L3 11L-5 7Z',S,3.5)
    path('1 -9L12 -9L16 -6L7 -5L0 0L-4 -2Z',V)
    path('9 -4L16 -6L17 -1L12 1L17 1L15 6L8 7L11 2Z',c)
    path('-2 3L5 -2L11 -1L7 4L0 7Z',M,1.8)


def arm(k,shoulder,pose,near):
    angle,bend,handa,kind=pose
    l=form[k][4]
    fore=l*(1.03 if k!=BA else .94)
    elbow=add(shoulder,v(angle,l))
    hand=add(elbow,v(bend,fore))
    c,h,d=(R,H,D) if near else (D,R,B)
    with grp(n='near-arm' if near else 'lead-arm'):
        with grp(*shoulder,angle, {BA:1.26,SK:.91,TR:1,DJ:1.24}[k],{BA:1.36,SK:.93,TR:.71,DJ:1.12}[k]):
            if k==TR:c,h,d=S,M,K
            path('-11 -4L-5 -13L3 -16L14 -15L24 -11L26 -14L36 -10L42 3L37 11L25 10L22 13L4 14L-8 8Z',c,4)
            path('-9 0L2 5L12 3L18 -4L16 3L25 -1L23 5L32 1L39 3L36 9L24 8L21 11L3 12L-6 7Z',d)
            path('-6 -7L3 -14L14 -13L21 -10L11 -10L8 -6L7 -10L-3 -4Z',h)
            path('21 9L28 -5L26 6L33 4L27 9Z')
            if near:
                if k==TR: path('-10 0L5 -14L12 -13L-4 8L-8 6Z',R)
                elif k==BA:
                    path('-5 4L-1 -9L8 -11L14 -4L11 6L3 9Z',S,2)
                    path('2 -6H5L3 4H0Z M7 -7L10 -6L8 3L5 4Z',W)
                else:
                    path('-4 4L4 -9L12 -8L6 -2L14 -2L1 7L5 1Z',W,1.6)
                dots(15,-9,d,.72)
        with grp(*elbow,bend,fore/36,1):
            if k==BA:
                path('-11 -20L-2 -26L39 -26L48 -17L48 15L40 24L-4 24L-11 14Z',S,4.5)
                path('-7 -18L0 -23H38L44 -17V11L35 21H-5L-8 13Z',D if near else B)
                path('-7 -18L0 -23H36L41 -19H1L-7 -11Z',H)
                path('35 -24H42L48 -19V15L42 23H35L38 15V-18Z',W if near else V,2.4)
                path('-8 -11H-3V15H-8Z',K)
                with grp(16,-1):
                    record(19.8,R if near else D,G if near else V)
                bars(22,15,0,W if near else V)
            else:
                path('-7 -8L0 -11L13 -9L18 -11L31 -8L36 -5L36 7L22 10L15 7L1 11L-7 6Z',M if near else S,3.7)
                path('-4 4L6 1L15 4L25 -4L20 3L34 2L30 8L15 5L2 9Z',K)
                path('0 -8L17 -7L10 -5L9 -1L-5 -4Z',V if near else M)
                if k==TR: path('8 -11L30 -10L36 -8L33 10L14 11L11 6Z',W if near else G,2.6); bars(17,-3,0,D)
                if k==DJ: path('1 -12L14 -12L10 -6L23 -9L26 10L11 8L-2 12L5 3L-3 0Z',c,2); path('5 -9H10L9 -6L4 -4Z',h)
                path('24 -9L34 -11L37 10L27 12Z',Y if k==DJ else R,2.4)
                line('27 -7L31 8',K,1.5)
        with grp(*hand,handa,1.08 if k==DJ else .86,1 if k==DJ else .86):
            if k!=BA: glove(kind,near)
    return hand
def neutral(k):
    # X, hip level, lean, head, far foot, near foot, far arm, near arm, cloth, headphone slip, flinch
    if k==SK:return (0,65,18,0,(23,-1,0),(-32,0,0),(64,-26,-15,'fist'),(137,35,8,'fist'),0,0,0)
    if k==BA:return (0,74,6,0,(32,-2,0),(-39,0,0),(66,-22,-22,'fist'),(109,35,35,'fist'),0,0,0)
    if k==TR:return (0,103,1,-5,(22,-1,0),(-26,0,0),(72,19,15,'reach'),(104,78,86,'fist'),0,0,0)
    return (0,96,-5,-8,(32,-1,0),(-35,0,0),(51,-35,-22,'cue'),(127,58,62,'fist'),0,0,0)
def ink(k,p,scale=1,rim=True):
    global out
    out=[]
    x,y,lean,tilt,lead,near,far,close,fl,slip,hurt=p[:11]
    twist,scaleY,nod,hunch,rag=(p[11:] or (0,1,0,0,0))
    level,b,torso,half,*_=form[k]
    pelvis=x,-y
    chest=add(pelvis,v(lean-90,torso*scaleY))
    neck=add(pelvis,v(lean-90,torso*scaleY+{SK:18,BA:22,TR:24,DJ:26}[k]+nod))
    head=add(neck,v(lean,7))
    s1=add(chest,v(lean*.34-hunch,half*(.79-.52*twist)))
    s2=add(chest,v(180+lean*.36+hunch,half*(1-.78*twist)))
    with grp(0,0,0,scale):
        with grp(x,-y-min(6,max(0,(50-y)*.75)) if k==DJ else -y,lean*.7,n='coat'):
            if not (y<59 and lean<5):
                with grp(0,0,0,1,min(1,(y-5)/69) if k==DJ and y<66 else 1):
                    tails(k,fl)
        if y<59 and lean<5:
            with grp(x,-7):folded(k)
        arm(k,s1,far,False)
        leg(k,(x+b,-y),lead,False)
        with grp(x,-y,0,n='belt'):waist(k)
        leg(k,(x-b,-y),near,True)
        with grp(x,-y,lean,1-.28*twist,scaleY,n='jacket'):
            if not (y<59 and lean<5):sash(k,fl)
            with grp(0,0,0,.80 if lean<-65 and y<60 else 1,1):
                top(k)
            if rag>.3:
                path('-16 -17L-1 -19L10 -14L-6 -16L-16 -12Z M-10 -9L-3 -14L10 -11L1 -11Z',K)
        with grp(*head,tilt,1-.19*twist,1,n='head'):
            face(k,hurt,slip)
            if rag>.45:
                if k==SK:
                    path('-4 6L7 9L16 1L12 11L2 11Z',K)
                    line('0 5L6 9L12 6',W,1.8)
                    path('-23 -7L-28 -15L-17 -11Z',H)
                if k==BA:
                    path('-3 5L15 7L14 13L0 12Z',K)
                    path('-2 9L5 6L13 9L11 12L5 10Z',W)
                if k==TR:
                    el(25,-2,3,R,0,8)
                    path('22 -6L28 0L24 0L26 5L21 -1L24 -1Z',W)
                if k==DJ:
                    path('-2 4L15 4L11 12L5 10Z',K)
                    path('1 5L10 5L14 8L9 7L6 9Z',W)
        hand=arm(k,s2,close,True)
        if k==DJ and slip>.001:
            if slip<=1:
                p=add(head,(-4-12*slip,min(32*slip,-head[1]-29)))
                a=-6-70*slip
            else:
                t=slip-1
                p=(head[0]-16+(150-head[0])*t,head[1]+32+(-56-head[1])*t)
                a=-76+155*t
            cans(*p,a)
    layer=''.join(out)
    if not rim: return layer
    import re
    under=re.sub(' id="[^"]+"','',layer)
    under=re.sub('stroke="#[0-9a-f]+"','stroke="#ec7867"',under)
    under=re.sub('stroke-width="([0-9.]+)"',lambda m: 'stroke-width="'+str(float(m[1])+2.7)+'"',under)
    return '<g id="edge">'+under+'</g>'+layer
def svg(layers,width=400,height=320,x=200,y=278):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="{-x} {-y} {width} {height}" stroke-linecap="round" stroke-linejoin="round">{layers}</svg>'
if __name__=='__main__':
    import resvg_py
    from pathlib import Path
    dst=Path(__file__).resolve().parents[1]/'预览'
    def row(scale=1):
        return ''.join(f'<g transform="translate({x} 270)">{ink(k,neutral(k),scale)}</g>' for x,k in zip([110,348,602,858],roles))
    src=svg('<rect width="1000" height="320" fill="#231e35"/>'+row(),1000,320,0,0)
    (dst/'试装.png').write_bytes(resvg_py.svg_to_bytes(svg_string=src,zoom=1.6,skip_system_fonts=True))


