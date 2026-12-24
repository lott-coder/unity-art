"""鸣轨 | 角色分层矢量绘本，右向，鞋底原点，长度单位为稿面像素。"""
from math import *
from contextlib import contextmanager
from pathlib import Path
import io, sys, os
from PIL import Image
import resvg_py
here=Path(__file__).resolve().parent
k='110f20'; paper='fff9dc'; steel='8185a1'; dark='242337'; rim='a9f9ff'; gold='ffb32c'
def xy(p,a=0,off=(0,0)):
    c,s=cos(radians(a)),sin(radians(a))
    x,y=p
    return off[0]+x*c-y*s,off[1]+x*s+y*c
def vec(p,q):return q[0]-p[0],q[1]-p[1]
def polar(p,q):return degrees(atan2(q[1]-p[1],q[0]-p[0]))
def lerp(p,q,t):return tuple(x+(y-x)*t for x,y in zip(p,q))
def pt(p):return '%.3f %.3f'%p
def path(d,f=k,w=0,l=k):
    svg.append(f'<path d="M{d}" fill="{("#"+f) if f else "none"}" stroke="{("#"+l) if w else "none"}" stroke-width="{w}"/>')
def ln(d,w=2,c=k):path(d,None,w,c)
def dot(x,y,r,f,w=0):svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{f}" stroke="#{k}" stroke-width="{w}"/>')
@contextmanager
def g(label='',p=(0,0),a=0,sx=1,sy=1,opacity=1):
    svg.append(f'<g data-part="{label}" opacity="{opacity}" transform="translate({pt(p)}) rotate({a}) scale({sx} {sy})">')
    yield
    svg.append('</g>')
@contextmanager
def bone(label,p,q,n=100,w=1):
    with g(label,p,polar(p,q)-90,w,dist(p,q)/n):yield
def palette(x):
    global xi,A,B,C,D,S,T,H
    xi=x
    A,B,C,D,S,T,H=('16c8dd','2361ad','202761','a4fff5','ffe5cb','e89a83','955273') if x else ('ff4617','c01b22','641534','ffd159','ffb574','df6445','8d3544')
def hatches(p,a,count=4,sz=1,col=k):
    with g('',p,a,sz,sz):
        for i in range(count): path(f'{i*4} 0 l-3 {9-i*.7} 1 0z',col)
def face(p,a,mood,wind):
    with g('head',p,a,1.02 if xi else 1.08,1.02 if xi else 1.08):
        path('-24 -4 Q-23 -31 5 -30 L29 -20 30 -5 28 0 34 7 30 10 28 21 21 30 3 25 -11 16 -20 16Z',S,3)
        path('-20 -5 L25 -17 29 -6 13 -3 8 5 1 9 13 23 21 28 4 24 -13 14Z',T)
        path('-18 -10 L15 -15 4 -5 2 2 -6 3 -8 12 -18 6Z',H)
        path('30 4 L32 7 27 8Z',paper)
        path('24 10 L29 9 29 10 26 11Z')
        if mood=='hurt':
            path('10 4 L21 0 9 -3 22 -3 25 2Z')
            path('15 18 Q19 12 28 13 L26 19 22 21Z',k,1)
            path('19 16 L27 14 26 16Z',paper)
        else:
            path('9 -3 L26 0 20 7 13 6Z','fffdf1',1.1)
            path('17 0 L24 0 22 5 20 6 17 5Z',C,1.1)
            path('18 3 L22 3 20 6 18 5Z',A)
            dot(21,1,1.25,'ffffff')
            path('4 -6 L23 -2 28 -4 25 1 15 0 10 4 11 0Z')
            path('4 -10 L25 -5 23 -3 10 -7Z')
            if mood=='win':ln('15 15 Q21 19 27 14',1.6)
            else:path('17 16 L27 14 27 16Z')
            path('20 19 L25 19 23 20Z',T)
        if not xi:
            path('6 9 L17 11 16 15 5 13Z',paper,1)
            hatches((3,17),-22,3,.56)
            path('-26 12 L-34 16 -31 7 -43 4 -29 -3 -49 -15 -33 -14 -54 -36 -24 -29 -39 -51 -12 -39 -15 -57 3 -41 12 -48 17 -38 39 -43 29 -32 45 -31 34 -21 37 -7 26 -17 18 -8 18 -16 3 -4 -4 12 -14 5 -19 22Z',B,3.2)
            path('-47 -33 L-13 -24 -31 -46 -3 -32 -10 -51 8 -33 12 -44 15 -34 33 -39 19 -28 40 -30 30 -21 32 -14 23 -21 8 -12 11 -22 -9 -10 -2 -18 -19 -14Z',A)
            path('-36 -27 L-11 -24 -24 -36 5 -27 -7 -44 12 -29 27 -36 17 -26 40 -30 27 -24 21 -25 19 -21 7 -25 -6 -22Z',D)
            path('-37 -48 L-12 -38 -15 -56 2 -41 -10 -48 -7 -36Z',paper)
            path('-37 -10 L-11 -4 4 -11 -6 9 -17 13 -25 11 -20 6Z',C)
            path('-26 -20 L-14 -13 -29 -15 -11 -10 0 -15 -10 -14Z')
            path('-39 -36 L-24 -32 -27 -36 -18 -30Z',paper)
            ln('-17 -3 L-7 -6 -11 4 M-26 -29 L-9 -22 M16 -15 L23 -23',1.4)
        else:
            path('-29 24 Q-44 -6 -29 -26 Q-11 -48 20 -34 Q42 -27 33 -5 L31 4 26 -12 8 0 13 -14 -2 15 -3 28 -9 21 -13 14 -18 31 -20 20 -30 32Z',C,3.3)
            path('-34 -6 Q-38 -28 -13 -36 Q10 -43 27 -27 L34 -17 21 -23 16 -14 16 -21 1 -5 5 -18 -14 -1 -11 -11 -28 7Z',B)
            path('-35 -14 Q-27 -37 4 -36 L-7 -32 8 -32 1 -28 19 -32 29 -24 18 -27 5 -17 9 -26 -10 -13 -4 -23 -22 -12 -18 -18 -30 -11Z',A)
            path('-11 -32 Q-1 -38 12 -35 L1 -31 5 -34Z M-28 -17 L-19 -25 -21 -21 -11 -25 -20 -18Z',paper)
            path('10 -24 Q10 2 -5 27 L-1 6 -7 10Z',A,1.4)
            path('20 -25 L21 -11 33 -2 28 -18Z',D,1.6)
            path('-29 -9 L-8 -17 -11 -12 -27 -5Z',gold,1.6)
            path('-32 -4 L-17 -8 -26 -2Z',D)
            path('-32 0 L-30 22 -26 15 -21 24 -22 8 -18 3Z',B)
            ln('-31 -22 Q-8 -53 22 -38 M22 -25 Q30 -14 43 -13',1.4)
            path('5 8 L10 10 6 12Z',B)
        path('-10 10 Q-19 -1 -10 -2 Q-5 -4 -3 6 L-5 12Z',T,1.8)
        ln('-11 3 L-8 3 -7 8',1.3)
        dot(-8,11,2.7,gold,1.2)
        if xi:path('-9 14 L-6 13 -5 21 -8 24Z',gold,1.4)
def tail(p,wind,flow):
    with g('ponytail',p,wind,1,1):
        path('-3 0 Q-34 -42 -77 -12 C-103 5 -110 53 -153 33 Q-143 46 -126 48 L-148 57 Q-105 68 -83 42 L-87 50 Q-63 42 -52 22 Q-37 -6 -8 16Z',C,4)
        path('-6 1 Q-47 -36 -77 -8 Q-90 3 -103 29 L-93 23 Q-110 52 -133 54 Q-86 56 -73 18 L-75 29 Q-49 -12 -6 9Z',B)
        path('-14 -4 Q-63 -35 -89 4 L-75 -6 -81 6 Q-62 -9 -43 -11 L-55 -5 Q-28 -13 -14 -4Z',A)
        path('-76 -10 Q-57 -27 -28 -12 L-45 -16 -43 -14 -57 -16 -63 -11 -62 -15Z',rim)
        path('-97 22 Q-116 47 -149 36 Q-127 51 -106 39Z',A)
        ln('-26 -9 Q-65 -32 -94 3 T-151 25 M-59 24 Q-99 79 -158 59',1.8)
        path('-24 -10 L-15 -13 -8 13 -16 14Z',gold,2)
        ln('-21 -12 L-13 14',2)
        with g('ribbon',(-15,2),flow):
            path('0 0 Q-25 -19 -50 -16 L-90 -24 -74 -14 -83 -12 -44 -9 -7 7Z',D,2)

def leg(h,knee,foot,angle,front):
    # boot cuff follows the shin. Contact surface in shoe coordinates is y=0.
    ankle=xy((0,-26),angle,foot)
    with g('lead leg' if front else 'trail leg'):
        with bone('thigh',h,knee):
            if not xi:
                path('-38 -9 Q-14 -24 27 -14 L34 7 31 17 40 37 31 57 35 60 24 76 30 85 17 106 -19 112 -31 95 -29 87 -44 71 -38 46 -44 35Z',dark,4)
                path('-37 7 L-23 16 -29 35 -13 21 -22 48 -36 62 -34 43 -40 36Z','48445e')
                path('24 9 L10 35 24 30 4 60 -26 65 -17 72 -35 70 -29 86 7 76 -17 92 17 96 28 87 19 77 30 58 26 56 36 37Z')
                path('-39 22 L-35 53 -42 50 -45 31Z',A)
                path('-37 34 L32 24 36 35 -39 47Z',C,2)
                path('-36 36 L6 30 2 34 -35 40Z',B)
                path('-29 33 L-7 30 -6 42 -27 45Z',steel,2)
                path('-23 35 L-12 34 -12 39 -22 40Z')
                path('-40 50 L-34 49 -32 62 -40 67Z',gold,1.6)
                path('-40 70 L-23 77 -32 77 -17 85 -27 84Z','524f6b')
                hatches((-31,7),14)
            else:
                path('-29 -9 Q-5 -24 26 -4 Q32 25 22 54 L18 79 20 99 -17 106 -21 86 -29 35Z',dark,4)
                path('-25 12 L-12 24 -14 37 -3 56 -13 78 -20 52Z','565674')
                path('24 11 L8 46 10 69 -12 81 18 85Z')
                path('-28 33 L25 23 25 36 -26 47Z',B,2.5)
                path('-26 34 L23 26 24 29 -25 39Z',A)
                path('-23 33 L-9 31 -8 43 -22 46Z',paper,2)
                path('-22 55 L-18 51 -13 73 -17 80Z',A)
                path('-21 12 L-8 13 -9 20 -22 27Z',k)
        with bone('shin',knee,ankle):
            if xi:
                path('-20 -3 L12 -12 19 4 Q29 28 19 55 L13 82 18 95 10 101 -14 103 -20 69 -23 32 -18 23Z',dark,4)
                path('-21 25 L-9 23 -2 42 -10 76 -15 62Z',B)
                path('-19 29 L-14 29 -10 47 -14 56Z',D)
                path('12 12 L20 22 15 50 5 66 12 80 1 86 -6 69 4 42Z')
                path('-18 82 L15 75 15 82 -16 89Z',A,1.6)
                path('-23 -3 L-9 -16 11 -10 16 7 -9 24 -23 12Z',B,3)
                path('-20 0 L-9 -11 9 -7 10 -2 -6 -4 -15 12Z',A)
                path('-18 1 L-7 -9 6 -7 -8 -5Z',paper)
                dot(-6,6,5,k);dot(-6,5,2.5,rim)
            else:
                path('-26 -5 L24 -11 31 8 26 17 32 21 20 54 25 61 14 89 19 98 -16 104 -23 78 -20 65 -30 49 -28 36 -36 20Z',dark,4)
                path('-33 20 L-20 -1 6 3 -10 6 -18 20 8 14 -7 26 -26 33Z','494760')
                path('24 2 L6 18 21 16 0 42 -21 45 -5 53 -18 61 3 62 -14 88 11 88 22 61 16 54 27 22 20 22Z')
                path('-25 35 L-17 32 -9 40 -26 48Z',B)
                path('-19 64 L19 55 23 63 -18 79Z',C,2)
                path('-19 66 L9 60 -6 66 -17 70Z',A)
                path('-22 -9 L-3 -15 13 -7 6 7 -18 12 -26 4Z','474459',2.5)
                path('-18 -7 L-4 -12 4 -7 -15 -3Z',steel)
                hatches((-21,16),-14,4,.75)
        with g('boot',foot,angle,1 if front else -1,1):
            path('-22 -48 L12 -43 18 -25 32 -16 Q48 -15 49 -7 L47 -2 14 0 -23 -1 -25 -15 -20 -29Z',dark,4)
            path('-23 -19 L-9 -20 9 -9 38 -10 38 -14 Q46 -13 48 -6 L13 -4 -22 -8Z',B)
            path('-22 -11 L-9 -11 10 -6 46 -8 46 -4 8 -2 -21 -4Z',paper)
            path('19 -11 L33 -17 43 -14 44 -11Z',A)
            path('-21 -41 L12 -37 14 -29 -23 -31Z',A,2)
            path('-23 -41 L-10 -38 -11 -33 -22 -33Z',D)
            path('-19 -28 L-14 -29 3 -15 -11 -18 -22 -16Z',steel)
            ln('6 -25 L18 -29 M10 -20 L21 -24 M15 -17 L26 -20',2.8,paper)
            dot(-6,-26,5,k);dot(-6,-26,2.7,gold)
            ln('-18 -6 L-18 -1 M-12 -6 L-12 -1 M25 -4 L25 0 M32 -4 L32 0')
        if not front:
            pass
def flags(p,a,wave):
    with g('flight panels',p,a):
        if xi:
            path('-28 -25 Q-54 29 -104 54 L-151 68 -125 72 -143 82 Q-94 104 -42 75 L-47 88 -5 58 14 -7Z',B,4)
            path('-21 -12 Q-83 82 -137 80 L-121 72 Q-58 58 -28 -9Z',A)
            path('-93 88 Q-48 82 -21 43 L-34 70 -10 50 8 4 -6 61 -49 89 -43 75Z',C)
            path('-48 17 L-67 53 -120 75 -105 68 -128 68 -95 55Z',paper)
            with g('coat lining',(-16,4),wave):
                path('0 -9 Q-13 46 -91 115 L-77 111 -89 126 -42 111 Q2 88 16 19Z',C,3)
                path('4 18 Q-16 83 -84 122 L-67 108 -76 109Z',A)
                path('-22 71 L-37 97 -20 84 -9 63Z',D)
        else:
            path('-26 -4 Q-55 24 -95 20 L-145 17 -122 25 -144 31 Q-89 48 -52 34 L1 13Z',B,3)
            path('-29 4 Q-72 40 -133 30 L-113 25 Q-52 31 -38 0Z',A)
            path('-121 22 L-82 27 -90 31 -113 29Z',D)
            with g('stripe',(-26,0),wave):
                path('0 -1 Q-24 55 -101 73 L-91 64 -110 63 Q-52 48 -18 1Z',C,3)
                path('-6 7 Q-31 54 -92 68 L-75 59Z',A)
                ln('-37 33 L-28 43 M-45 39 L-37 48',3,paper)
def body(p,lean):
    with g('jacket',p,lean):
        path('-24 -109 L-15 -151 17 -151 20 -111 34 -95 2 -57Z',T,3)
        path('-14 -128 L8 -137 15 -119 2 -112Z',H)
        path('-45 -106 L-7 -118 7 -104 20 -112 40 -98 45 -76 37 -58 29 -24 33 14 7 25 -34 15 -37 -49 -49 -75Z',dark,4)
        path('17 -94 L30 -103 40 -79 27 -69 16 -70 21 -66 11 -43 20 -45 15 -22 30 -16 33 -45 42 -77Z')
        path('11 -84 L15 -73 -12 -76 -25 -85 -20 -73 -7 -69 -23 -60 -14 -45 -3 -52 -10 -55 7 -64Z','49455e')
        path('15 -60 L22 -42 34 -52 29 -36 5 -29 17 -39 10 -46Z','514d67')
        if xi:
            path('-29 -120 L-46 -93 -37 -44 -46 -10 -22 12 -10 -6 -17 -56 1 -111Z','f5eee1',3)
            path('-39 -72 L-19 -55 -31 -14 -21 4 -41 -12 -35 -42Z','8186b1')
            path('-12 -116 L28 -112 48 -87 39 -64 30 -36 44 -9 18 -3 13 -44 23 -76 9 -97 -5 -85Z',paper,3)
            path('44 -83 L36 -69 24 -71 20 -43 32 -61 29 -41 41 -68Z','8d95b3')
            path('-36 -104 L37 -46 35 -36 -42 -93Z',k,1)
            path('-15 -83 L15 -60 12 -57 -18 -79Z',A)
            path('29 -86 L42 -82 39 -72 28 -76Z',B,1.5)
            path('-6 -99 L8 -107 20 -94 9 -82 9 -60 -4 -70 2 -86Z',A,2.3)
        else:
            path('-39 -116 L-61 -95 -47 -67 -53 -53 -46 -20 -67 8 -27 7 -13 -23 -16 -62 3 -105Z',B,4)
            path('-37 -106 L-44 -91 -31 -64 -38 -49 -28 -41 -34 -22 -48 -3 -30 -9 -15 -39 -18 -74 -1 -102Z',A)
            path('-44 -71 L-28 -52 -38 -58 -33 -40 -48 -51Z',C)
            path('-26 -60 L-34 -94 -20 -92 -13 -74Z',D)
            path('17 -113 L39 -108 52 -92 45 -67 37 -50 42 -29 29 -12 29 -42 35 -70 24 -91Z',B,3)
            path('24 -111 L37 -101 44 -79 34 -69 40 -81Z',A)
            path('-23 -107 Q4 -60 20 -85',None,2.7,steel)
            path('11 -77 L18 -78 20 -65 12 -63Z',gold,1.6)
            hatches((-46,-44),-20)
        path('-40 -28 L36 -18 39 -5 -39 -11Z','363349',3)
        path('-26 -24 L31 -17 30 -14 -29 -21Z',steel)
        path('-10 -12 L35 -27 39 -20 -8 -3Z',C,2)
        path('5 -21 L26 -19 24 -4 3 -6Z',gold,2.3)
        path('9 -17 L22 -16 21 -9 8 -10Z')
        path('-35 -26 L-15 -24 -18 0 -37 -2Z',k,2)
        path('-32 -23 L-18 -21 -20 -14 -34 -16Z',A)
        dot(-25,-16,2,paper)
        if xi:
            path('-24 -10 L16 4 49 -11 58 19 23 38 -38 17Z',C,3.5)
            path('-34 4 L14 20 53 5 56 15 22 32 -34 13Z',A)
            path('-14 3 L-3 7 -6 22 -17 20Z',paper,1.8)
        else:
            path('-37 -5 L11 3 -8 17 -31 12Z',B,2)
            path('-22 -5 L-20 10 -14 10 -16 -4Z',paper)
def collar(p,lean):
    with g('storm collar',p,lean):
        path('-34 -91 L-56 -121 -45 -143 -31 -133 -9 -123 9 -117 30 -124 22 -100 9 -90Z',B,3.6)
        path('-48 -134 L-35 -128 -5 -118 21 -115 14 -108 -31 -118 -19 -109 -41 -115Z',A)
        path('-44 -138 L-12 -122 -22 -123 -41 -130Z',D)
        path('-29 -103 L9 -106 21 -111 10 -96Z',C)
        ln('-46 -118 L-32 -115 M-41 -113 L-33 -111',2,paper)
        dot(10,-105,3,gold,1.5)

def arm(sh,e,hand,near,scale=1):
    with bone('sleeve',sh,e,100,1 if near else .91):
        if xi:
            path('-26 -6 Q-22 -25 4 -23 L25 -15 25 13 33 39 25 56 31 67 21 91 6 109 -22 98 -29 78 -24 68 -34 55 -25 29Z',paper,4)
            path('13 -13 L21 16 29 37 11 41 23 51 9 64 25 61 25 70 12 87 -21 94 -24 77 -11 82 0 70 -16 62 9 62 -7 35Z',steel)
            path('-27 11 L27 22 31 39 -29 29Z',B,2.4)
            path('-24 13 L18 22 25 29 -26 20Z',A)
            path('-13 14 L0 18 -3 34 -16 31Z',k,1)
            path('-10 17 L-6 19 -9 28 -13 27Z',paper)
            path('-25 78 L21 88 20 102 -24 100Z',C,2)
            path('-21 82 L-2 86 -12 89 -20 89Z',A)
        else:
            path('-27 6 Q-29 -28 1 -26 Q29 -22 31 15 L26 30 Q31 46 20 65 L18 97 1 112 -19 99 -24 76 Q-35 56 -31 42Z',S,4.2)
            path('-27 26 Q-7 41 16 23 L7 39 21 36 Q23 57 10 76 L16 95 -16 96 -25 72 -15 76 -3 61 -21 68 -27 50Z',T)
            path('-16 4 Q-4 -18 12 -10 L-4 -1 -14 16Z',paper)
            path('-28 36 L-21 32 -24 51 -10 60 -23 58Z',H)
            path('14 28 L27 12 22 32 12 48 4 49Z')
            path('-32 45 L27 50 24 65 -30 57Z',k,1)
            path('-29 46 L12 50 -11 52 -28 51Z',A)
            path('-21 72 L17 78 17 96 -18 98Z',paper,2)
            ln('-19 78 L11 83 M-13 88 L15 89 M-3 77 L-11 94',1.6,steel)
            hatches((-21,20),22,4,.78)
            path('-32 15 L-36 -6 -31 -22 -14 -32 15 -26 30 -9 21 2 -4 -7 -23 16Z',B,3)
            path('-32 -4 L-24 -21 -14 -28 12 -23 21 -15 -8 -19Z',A)
            path('-22 -20 L-9 -26 9 -22 -6 -22Z',D)
    with bone('forearm',e,hand,100,scale):
        path('-15 -6 Q-3 -23 14 -8 L21 14 14 56 12 95 -11 94 -20 32Z',dark if xi else T,3.6)
        if xi:
            path('-18 10 L21 14 13 68 -15 76 -21 40Z',B,2.5)
            path('-19 14 L-10 16 -7 57 -14 63Z',A)
            path('-14 44 L16 28 14 54 -10 71Z',C)
            path('-15 75 L14 65 16 80 -14 88Z',A,2)
            ln('-12 77 L8 71',2,paper)
        else:
            path('-25 16 L-17 7 21 5 29 18 25 38 33 58 22 80 -26 76 -34 48Z',C,4)
            path('-30 28 L-25 15 17 14 24 27 18 40 -18 34 -22 54 -32 43Z',A)
            path('-28 24 L-18 14 13 15 5 19 -12 19 -18 25Z',D)
            path('-32 37 L-20 31 11 35 21 51 -19 63 -31 55Z',k,1)
            for i in range(3):
                path(f'{-26+i*10} {39+i} l6 -1 4 14 -6 1Z',D)
            path('-32 60 L30 46 32 57 -25 74Z',steel,2)
            path('-26 62 L19 51 -6 61 -23 66Z',paper)
def fist(p,a,s=1):
    with g('impact piston',p,a,s,s):
        path('-36 -27 L-25 -36 10 -39 29 -30 38 -14 36 17 26 28 1 34 -24 26 -37 9Z',C,4)
        path('-28 -29 L9 -35 28 -27 33 -14 29 6 16 18 -19 10 -34 -9Z',B)
        path('-28 -28 L13 -33 25 -24 23 -7 12 6 -23 0 -32 -10Z',A)
        path('-25 -28 L10 -34 21 -27 -10 -26 -33 -12Z',D)
        path('-14 -30 L9 -33 17 -30Z',paper)
        path('14 -33 L28 -29 37 -16 34 13 24 19 21 -16Z',A,2.5)
        path('23 -27 L34 -18 34 -7 28 -12Z',D)
        ln('24 -9 L36 -6 M25 3 L35 5 M-5 -22 L4 -20',2.4)
        path('-20 -20 L5 -24 13 -17 9 -8 -14 -5 -21 -10Z',k,1)
        path('-17 -16 L4 -21 2 -16 -4 -15 -7 -10 -14 -9Z',D)
        path('-10 8 L4 2 24 10 17 20 -3 24 -16 19Z',B,2.5)
        path('-7 9 L4 4 19 10 2 9 -7 14Z',A)
        dot(-26,-3,4,steel,1.7);dot(-26,-4,1.6,paper)
        path('-34 6 L-26 17 -20 19 -22 22 -34 15Z',A)
def grip(p,a,lead):
    with g('grip',p,a,1,1 if lead else -1):
        path('-19 -6 L-13 -16 7 -18 17 -10 18 10 8 17 -12 15 -19 6Z',dark,3)
        path('-13 -13 L9 -15 15 -7 8 3 -12 1Z',B)
        path('-15 -12 L7 -15 12 -11 -10 -8Z',D)
        ln('-5 -10 L-7 -1 M4 -12 L3 -2 M10 -11 L9 0',2)
        path('-16 -3 L-8 -6 6 6 1 12 -14 7Z',steel,2)
        path('-11 0 L-7 -2 1 4Z',paper)
def wrench(p,a,z=1):
    # local 0 is the flat striking end, open jaws at +423
    with g('switch wrench',p,a,z,1):
        path('5 -11 L300 -15 333 -23 360 -18 371 12 315 19 288 12 5 11Z',dark,4.5)
        path('8 -7 L294 -11 324 -17 322 -7 294 -4 28 -1Z',A)
        path('38 -7 L285 -11 252 -8Z',rim)
        path('35 5 L315 2 298 9 32 8Z',steel)
        for start in (30,133):
            path(f'{start} -11 h75 v22 h-75Z',C,2.3)
            for i in range(7):ln(f'{start+1+i*10} 9 l9 -18',3)
            ln(f'{start} -8 h70',2,B)
            for i in (0,72):path(f'{start+i-4} -13 h7 v26 h-7Z',gold,1.6)
        path('-2 -10 L8 -20 26 -19 34 -11 33 11 24 20 6 18 -2 10Z',B,3.6)
        path('1 -9 L9 -17 23 -16 10 -9 10 10 2 7Z',D)
        path('13 -8 L24 -7 25 7 13 7Z',k,1)
        path('227 -14 L276 -14 263 -1 225 1Z',A,2)
        path('227 -10 L259 -11 251 -6 228 -4Z',paper)
        path('274 -12 L294 -19 326 -22 341 -38 371 -44 402 -38 421 -19 381 -22 368 4 381 22 419 18 403 38 366 49 337 39 321 23 292 18 279 11Z',C,5)
        path('286 -10 L309 -17 328 -18 347 -34 369 -39 400 -34 415 -23 380 -26 358 -12 351 14 331 20 290 9Z',B)
        path('280 -12 L324 -20 348 -37 371 -41 401 -35 412 -26 377 -30 355 -23 342 -8 288 -5Z',A)
        path('333 -21 L350 -36 372 -39 399 -35 370 -36 348 -29Z',paper)
        path('419 -20 L379 -21 366 3 379 23 417 20 399 33 369 37 349 18 352 -9 371 -29 402 -28Z',steel,3)
        path('383 -23 L403 -23 411 -21 379 -21 365 3 365 -5 372 -20Z',paper)
        path('365 10 L379 23 411 21 389 29 375 29Z',D)
        path('333 27 L350 23 369 43 350 38Z',A)
        path('299 -4 L322 -10 337 0 330 17 309 15Z',k,2)
        for j in range(4):ln(f'{308+j*6} {0-j} l5 12',3,gold)
        dot(346,-6,10,k);dot(346,-6,6,D);dot(346,-6,3,B)
        ln('292 -12 L318 -16 M342 31 L353 35',2.4,rim)
        hatches((384,30),-16,4,.7)

def base(x):
    if x:return dict(h=(-9,-202),lean=5,nod=1,r=(-85,0,0),f=(78,0,0),kr=(-56,-111),kf=(72,-126),w=(144,-183,201,.87,65,163),e=(-72,-222),u=(43,-225),wind=0,flow=0)
    return dict(h=(-10,-178),lean=16,nod=5,r=(-106,0,0),f=(94,0,0),kr=(-69,-112),kf=(98,-137),w=(32,-254,-57,1.03,128,-265,-65,.89),e=(-58,-192),u=(97,-197),wind=1,flow=0)
def paint(x,state,**args):
    global svg
    palette(x)
    d=base(x);d.update(args)
    h,lean,nod,r,f,kr,kf,w,e,u,wind,flow=[d[i] for i in base(x)]
    head=xy((9,-143),lean,h)
    sh=xy((-33+d.get('twist',0),-93),lean,h)
    sh2=xy((32-d.get('twist',0)*.4,-94),lean,h)
    if xi:
        p=w[:2];a,z,g1,g2=w[2:]
        hand=xy((g2*z,0),a,p);far=xy((g1*z,0),a,p)
    else:hand=w[:2];far=w[4:6]
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="896" height="576" viewBox="-352 -512 896 576" stroke-linejoin="round" stroke-linecap="round">']
    with g(state,d.get('move',(0,0)),d.get('tilt',0)):
        if xi:tail(xy((-25,-22),nod,head),wind+6,flow)
        flags(h,wind+(-5 if xi else 0),flow)
        leg((h[0]-19,h[1]),kr,r[:2],r[2],False)
        leg((h[0]+17,h[1]+3),kf,f[:2],f[2],True)
        arm(sh2,u,far,False,.9)
        if not xi and not d.get('over'):fist(far,w[6],w[7])
        body(h,lean)
        face(head,nod,d.get('mood',''),wind)
        collar(h,lean)
        if not xi and d.get('over'):fist(far,w[6],w[7])
        arm(sh,e,hand,True)
        if xi:
            wrench(p,a,z)
            grip(far,a,False);grip(hand,a,True)
        else:fist(hand,w[2],w[3])
    return ''.join(svg)+'</svg>'
def render(doc):
    return Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=doc))).convert('RGBA')
def compare(frames,name,s=1,bg='#6d6685'):
    out=Image.new('RGB',(896,520*((len(frames)+1)//2)),bg)
    for i,(x,d) in enumerate(frames):
        im=render(paint(x,'pose',**d))
        if i%2:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        out.paste(im,(i%2*448-125,520*(i//2)-24),im)
    out.resize((round(out.width*s),round(out.height*s)),Image.Resampling.LANCZOS).save(here.parent/'预览'/name)
if __name__=='__main__':compare([(0,{}),(1,{})],'初稿.png')
