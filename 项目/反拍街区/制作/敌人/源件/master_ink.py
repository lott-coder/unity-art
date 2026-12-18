"""母带进阶。六位新角色的分层原画。角色相对地面的实际原点始终为 0,0。"""
from city_clothes import *
from city_motion import animate,setp
from pathlib import Path
IK,AX,BF,KT,LY,VT=crew=('Ink','Axle','Baffle','Kite','Lyra','Volt')
leads=(LY,VT)
form.update({IK:(77,13,42,20,35,38,14,.96),AX:(68,14,42,19,35,36,13,.93),BF:(73,23,58,34,41,39,19,1.15),KT:(103,10,49,15,37,49,10,.82),LY:(108,15,55,19,41,52,11,.94),VT:(95,19,59,29,44,45,16,1.04)})
pixel={IK:93,AX:90,BF:93,KT:102,LY:92,VT:93}
cream='#fff7de'; gold='#ffc132';glint='#fff383';lava='#ff5328';red='#fc2549';coral='#ff7870'
orchid='#f72f96';wine='#821446';acai='#441437';jean='#163358';pea='#88deab';pond='#1b8879';foam='#aff7db'
aqua='#48c7dc';ocean='#167398';depth='#122d4e';pool='#5580d7';moon='#b7c8ec';iris='#7d56d2';haze='#d3adff'
rose='#ffc9a5';blush='#ef8466';brown='#633334';ochre='#bc5943';brass='#f79242'
style={IK:(orchid,wine,pea),AX:(gold,lava,cream),BF:(ocean,depth,gold),KT:(cream,red,lava),LY:(aqua,depth,gold),VT:(iris,'#302651',glint)}
def start(k):
    return {
    IK:(-1,76,18,3,(34,-1,0),(-31,-1,0),F(65,-16,5),hand(113,22,13),0,0,0),
    AX:(-4,65,32,10,(43,-2,0),(-42,-2,0),F(72,18,27),hand(144,110,100),2,0,0),
    BF:(0,75,12,4,(44,-1,0),(-40,-1,0),F(62,5,-18),F(113,59,40),3,0,0),
    KT:(0,100,-10,-5,(26,-2,0),(-29,-1,0),two(39,-48,-68),F(125,44,-8),-6,0,0),
    LY:(-2,105,-8,-1,(41,-1,0),(-25,-1,0),F(58,14,18),hand(59,-9,-32),-3,0,0),
    VT:(0,94,8,-7,(42,-1,0),(-38,-1,0),F(69,10,-12),F(124,46,39),-6,0,0)}[k]
# Device pitch, open fraction, secondary pitch, tension, equipment travel
def rig(k):
    return {IK:(-12,1,0,0,0), AX:(0,1,0,0,0), BF:(-9,1,0,0,0), KT:(-9,1,0,0,0), LY:(-8,1,0,0,0), VT:(-65,.55,-156,0,0)}[k]
def faces(k,h,loss,fl,flat):
    main,dark,spot=style[k]
    if k==IK:
        path('-24 23Q-42 20 -31 5L-35 -6Q-35 -27 -20 -34L-25 -44L-7 -39Q18 -38 26 -16L32 -7L22 -5L7 16Z',wine,4)
        path('-29 -1Q-35 -22 -16 -31L-16 -37L8 -28L23 -14L-4 -12L-9 6L-24 20L-23 8Z',orchid)
        path('-19 -26L-7 -19L-19 -8L-11 -7L-22 2L-23 -6L-27 -7Z M-3 -27L4 -25L10 -18Z',pea)
        path('-9 -16L8 -25L17 -21L33 -10L14 -11L-6 -4Z',K,3)
        path('0 -14L28 -18L22 6L8 16L-9 6Z',K,3)
        if not h:path('-4 -11L11 -6L24 -12L22 -5L12 0L2 -2Z',foam)
        else:line('0 -5L8 -10L15 -5',cream,2)
        path('4 5L18 -1L27 9L20 18L7 16Z',pond,3)
        for x in (-4,25):
            el(x,10,9,pea,3);el(x+1,10,5,depth);line(f'{x-1} 8l4 3',cream,2)
        path('-16 3L-21 11L-17 16L-12 12Z',foam,2)
    elif k==AX:
        with grp(-9,-13,64 if flat else fl*.22,.70 if flat else 1):
            with grp(9,13):
                path('-3 -27L-23 -44L-18 -32L-53 -40L-40 -27L-65 -23L-51 -17L-72 -11L-29 1L-6 -6Z',wine,3.9)
                path('-11 -20L-43 -35L-32 -23L-54 -22L-32 -15L-45 -12L-19 -10Z',lava)
        path('-21 -21L18 -19L22 -2L28 2L22 9L17 20L1 15L-20 9Z',ochre,3.5)
        path('-16 -14L18 -18L20 0L25 2L17 7L16 16L7 13L-4 1Z',L)
        path('-29 -18L-15 -34L12 -31L27 -15L6 -12L-5 -3L-29 -4Z',gold,3.8)
        path('-16 -30L-1 -28L-8 -23L14 -23L-5 -19L-4 -15L-21 -14Z',cream)
        path('-19 -10L30 -20L27 -7L16 2L4 3L-9 -2L-18 4Z',K,3)
        if not h:path('-6 -8L21 -14L9 -4L3 -5L2 -2Z M19 -8L25 -14L22 -8Z',lava)
        else:line('0 -6L7 -9L14 -6',cream,2)
        path('3 5L22 4L15 12L9 11Z',K,1.7)
        line('9 6L17 6',cream,2)
        with grp(-16,0):record(12,red,gold)
    elif k==BF:
        for j,(x,y,a) in enumerate([(-27,-18,34),(-33,-6,14),(-22,0,24),(-8,-23,52),(3,-24,59)]):
            with grp(x,y,a+fl*.2):
                path('-9 -16Q-4 -32 9 -16L6 17L12 34L-4 31L-11 17Z',jean,4)
                path('-3 -17L5 -19L3 14L-1 4L-5 10Z',pool)
                line('-7 16L6 14',gold,4)
        path('-22 -20L-2 -32L23 -25L25 -6L33 0L25 6L21 19L-3 22L-21 7Z',brown,4)
        path('-10 -20L19 -21L23 -3L29 0L20 3L19 13L8 14L-9 2Z',ochre)
        path('-31 -22Q-12 -43 15 -34L29 -27L27 -17L-5 -18L-17 -8L-28 -11Z',lava,3)
        line('-22 -22L-9 -28L22 -25',gold,3)
        path('-12 -13L30 -19L26 -5L16 0L11 -3L6 1L-7 -4Z',K,2)
        if not h:path('-5 -10L10 -9L5 -5Z M15 -10L26 -15L22 -9Z',cream)
        path('-18 -1L-8 1L1 7L20 4L28 9L22 23L8 22L2 29L-12 17Z',K,2.6)
        path('1 9L21 7L18 13L6 14Z',cream);line('-5 12L2 17L4 22',jean,3)
        el(-19,-1,12,red,4);el(-19,-1,7,K);bars(-23,-3,0,gold)
    elif k==KT:
        with grp(-18,-14,fl*.39+(-14 if not flat else 90),.68 if flat else .96):
            path('7 0L-42 -14L-34 -6L-64 -9L-39 8L-46 15L-9 10Z',red,3.5)
            line('-40 -3L-9 6',gold,2.4)
        path('-27 -5L-35 -39L-12 -29L8 -30L22 -43L27 -20L19 5L10 22L-9 14L-26 12Z',red,3.8)
        path('-24 -31L-8 -21L19 -30L20 -10L27 0L20 3L10 20L-2 14L-20 1Z',cream,3.6)
        path('-17 -15L-3 -11L-9 -4L-15 -3Z M1 -18L10 -23L8 -7Z M14 -10L20 -17L18 -7Z M-9 4L4 7L7 12Z',lava)
        path('-10 -9L10 -4L21 -11L18 -3L11 1L-2 -1Z',K)
        if not h:line('1 -4L6 -3 M15 -5L18 -7',red,1.8)
        path('9 7L21 3L14 12Z',K)
        el(-19,2,7,gold,2);path('-23 7L-15 8L-11 28L-17 20L-20 25Z',red,2)
    elif k==LY:
        path('-25 -11L-14 -30L10 -26L21 -17L22 -4L28 1L21 4L18 13L11 18L-9 10L-20 1Z',blush,3.3)
        path('-4 -21L17 -18L19 -7L24 1L18 2L16 11L10 15L-2 7L-8 -2Z',rose)
        path('-22 6L-37 -8Q-40 -28 -18 -36L-5 -31Q11 -43 31 -31L21 -29L33 -24L18 -18L6 -19L-6 -8L-11 10Z',depth,3.7)
        path('-31 -12Q-30 -28 -13 -30L-3 -25L16 -34L25 -26L10 -27L3 -21L-7 -19L-15 -3Z',aqua)
        path('-18 -30L-34 -39L-27 -43L-34 -57Q-14 -54 -11 -45Q-6 -58 13 -59L9 -50L13 -45L-7 -37L-8 -30Z',gold,3)
        path('-26 -51L-15 -41L-22 -43Z M4 -54L-1 -46L-7 -44Z',cream)
        path('-2 -11L13 -7L22 -12L17 -5L5 -2Z',K,1.5)
        if not h:line('6 -7L13 -6',foam,2.3)
        path('9 6L20 5L14 10Z',wine);el(-9,4,6,cream,2)
        path('-9 7L-3 18L-8 25L-13 19Z',gold,2)
        line('-3 -15L11 -12',depth,2.2)
    else:
        path('-20 -20L3 -33L23 -21L24 -6L31 1L24 6L19 21L1 23L-20 5Z',brown,3.8)
        path('2 -24L20 -18L23 -3L27 0L22 2L17 16L10 15L-1 4Z',ochre)
        path('-24 7L-36 -18L-25 -16L-42 -38L-23 -31L-34 -54L-5 -43L-8 -59L8 -47L21 -48L32 -32L13 -20L1 -16L-9 -3Z',glint,4)
        path('-13 -37L-24 -47L-1 -38L0 -50L18 -37L23 -40L20 -32L0 -27L-9 -22L-22 -27Z',gold)
        path('-15 -18L27 -26L26 -15L13 -13L11 -5L3 -5L-6 -10Z',iris,3)
        path('-8 -12L31 -18L22 -3L10 1L2 1Z',K,2)
        if not h:path('-1 -9L16 -9L11 -4L6 -5Z M20 -12L27 -14L22 -8Z',glint)
        path('4 6L24 3L17 12L12 11L9 17Z',K);line('8 7L19 6',cream,2)
        with grp(-18,0):record(13,gold,haze)
        path('-14 13L-5 16L2 23L-9 25Z',lava,2)
def gun(d):
    a,w,tilt,hot,b=d
    with grp(a=a,n='paint-pump'):
        path('-21 -26L21 -27L25 -18L43 -16L43 3L12 5L5 18L-8 18L-4 2L-23 0Z',K,3.7)
        path('-20 -22L19 -24L25 -9L15 -2L-20 -3Z',orchid,3)
        path('-15 -18L14 -20L0 -14L7 -14L-3 -9L-16 -9Z',cream)
        path('-12 -24L-9 -42L7 -43L10 -25Z',pea,3.4)
        line('-11 -36L8 -36',K,3)
        path('21 -19L32 -20L29 1L19 1Z',pond,2.6)
        with grp(42,-7,0,w,1):
            path('-11 -9L9 -13L12 9L-12 9Z',gold if hot>.55 else pea,3.2)
            path('2 -8L8 -9L9 6L3 6Z',cream if hot>.55 else K)
def cabinet(x,y,d,loss):
    a,b,r,h,u=d
    # Enclosure drops vertically off the harness, spike and rubber feet meet pavement.
    cx=max(-49,x-26-4*u);cy=-max(y-48*u,(60+abs(a)*.49)*b)
    with grp(cx,cy,a,b,1.04*b,n='subwoofer'):
        path('-41 -49L-27 -59L32 -54L39 48L27 58L-42 53Z',jean,5)
        path('-40 -48L9 -53L18 54L-39 53Z',K,3.5)
        path('14 -52L32 -54L38 47L22 53Z',ocean,3)
        path('-41 -49L9 -53L6 -43L-31 -40L-33 46L10 44L14 53L-39 53Z',gold,2)
        for j in (-23,22):
            with grp(-12,j):
                el(0,0,22,red if h>.6 else pool,3);el(0,0,17,K,2)
                path('-15 -2Q-13 -15 2 -15L-5 -9Z M13 0L10 9L3 13L1 9Z',ocean)
                el(0,0,8+2*h,gold if h>.4 else red,2);el(-2,-2,3,cream)
        line('20 -34L28 -23L22 -6L32 3 M23 12L29 20L26 41',cream,3.7)
        path('-36 -52L-29 -66L-22 -53Z M-17 -54L-9 -67L-4 -54Z',cream,3)
def sail(x,y,d,fl):
    a,w,tw,h,u=d
    if w<.08:return
    with grp(x-24-18*w,-max(y+15+u,66*w),a,w,w,n='paper-kite'):
        path('0 -78L58 -4L0 62L-57 -4Z',lava,4.6)
        path('-2 -73L-7 -16L-54 -4Z M3 -70L11 -18L53 -4L25 -33Z M-48 -2L-3 50L-6 15Z',cream)
        path('-3 -57L-22 -21L-7 -25L-1 1L8 -25L23 -19Z',red,2)
        path('-44 -7L-14 -10L-2 4L14 -10L47 -6L29 10L15 10L1 24L-21 8Z',K,2)
        path('-30 -5L-9 2L-18 5Z M14 2L35 -4L22 6Z',gold)
        line('-50 -4L-31 13 M48 -3L29 13 M0 -73L0 -33',gold,2.6)
        for side in (-1,1):
            with grp(side*48,-1,fl*.4+tw,side,1):
                path('-4 -4L10 3L2 19L12 30L4 27L-1 51L-9 38L-7 17L-13 12Z',red,3)
                line('-4 7L-6 17L-1 25',cream,3)
def harp(d,loss):
    a,w,pluck,h,u=d
    with grp(a=a,s=w,t=w,n='whalebone'):
        # Fingerboard, tension on individual strings, fluke fork and bridge.
        path('-16 7Q-35 -43 -14 -93Q-2 -116 21 -96L56 -73L65 -46L56 34L43 55L2 45Z',depth,5)
        path('-9 1Q-27 -46 -6 -83L16 -84L46 -62L45 24L3 31Z',jean,3)
        for j in range(6):
            x=-7+j*9;y=-87+4.8*j;vib=pluck*(1 if j%2==0 else -.55)
            line(f'{x} {y}L{x+vib} -22L{x+3} {29-j}',cream if h>.48 and j%2==0 else gold if loss<.7 else blue,2.1)
            el(x,y,3.4,coral,1.4)
        path('-22 21Q-43 -51 -18 -95Q-5 -115 14 -100L57 -76L43 -57Q25 -89 2 -86Q-19 -82 -13 -21L-4 10Z',cream,4)
        path('-21 -14Q-26 -76 -3 -94L-15 -88C-26 -61 -25 -35 -21 -14Z M7 -97L41 -79L22 -83Z',gold)
        path('40 37Q49 1 45 -45L39 -74L21 -87Q35 -109 56 -95Q68 -113 89 -114Q90 -88 73 -79L61 -67L58 12L49 41Z',cream,4)
        path('32 -87L51 -89L55 -78Z M62 -81L70 -101L83 -108L74 -90Z M49 -66L56 -72L52 -23Z',aqua if loss<.75 else V)
        path('-24 8Q4 20 35 15L62 -4L69 -27L75 -10Q81 14 60 39L41 59L6 53L-19 37L-34 18Z',ocean,4.4)
        path('-17 17L13 28L44 23L69 -3Q57 51 26 52L4 46L-22 27Z',cream,3)
        path('9 36L49 32L34 42L22 44Z',gold)
        path('5 11L29 2L18 22L1 28Z',aqua,3)
        with grp(48,15):record(12,red if loss<.75 else M,gold)
def wings(x,y,d,loss):
    a,w,r,h,u=d
    # Each blade hinges independently, far and near sides read as a pair.
    for side in (1,-1):
        width=w*(.88 if side==1 else .82)
        with grp(x+side*12,-max(y+14,29+52*w),side*(17-26*w+u),side*width,max(.39,min(1,w+.26)),n='wing-east' if side>0 else 'wing-west'):
            for j in (2,1,0):
                with grp(0,0,j*(17+7*w)-11):
                    path('4 -12L26 -55L41 -52L84 -84L121 -93L101 -71L111 -73L80 -35L56 -28L49 -18L22 5Z',K,4)
                    path('31 -50L43 -47L82 -79L110 -87L84 -63L66 -55L70 -59L49 -39L31 -30Z',cream if loss<.65 else moon,2)
                    path('98 -66L77 -40L49 -33L45 -24L22 -9L34 -29L62 -46Z',iris if loss<.7 else V,2.2)
                    path('41 -43L85 -74L69 -57L78 -60L42 -29L51 -44Z',glint if h>.55 else gold if loss<.7 else S)
                    line('21 -16L29 -31L35 -32',coral,3.4)
            el(14,-6,16,iris,4);el(14,-6,10,K)
            path('22 -18L6 -6L13 -4L9 6L24 -7L17 -8Z',glint if loss<.6 else M)
def stick(a,h):
    with grp(a=a):
        path('-14 -4L54 -3L61 0L54 3L-14 4Z',cream,2.8)
        path('29 -5L46 -4L49 4L29 4Z',gold,2.3)
        path('47 -5L58 -9L68 -3L66 7L52 8L48 4Z',glint if h>.55 else lava,3.1)
        line('55 -6L60 -4',cream,2)
def coat(k,loss):
    c,z,spot=style[k]
    h=form[k][2];w=form[k][3]
    with grp(0,0,0,w/22,h/54):
        if k==LY:
            path('-19 -60L-4 -62L6 -54L18 -58L32 -39L19 -23L23 -1L8 5L-24 -2L-17 -29L-27 -41Z',depth,4)
            path('-15 -52L2 -39L21 -52L29 -38L8 -25L-10 -28Z',cream,3)
            path('-28 -50L-12 -58L-5 -35L1 -28L-16 3L-26 -8L-22 -20L-36 -36Z M16 -60L31 -49L34 -35L25 -29L16 -51Z',aqua,3.2)
            path('-19 -52L-11 -39L-17 -22L-31 -41Z M19 -20L25 -33L30 -14L21 -7Z',ocean)
            path('-13 -55L2 -49L15 -58L10 -46L2 -35Z',gold,2)
            path('0 -18L17 -29L13 -19L1 -9L-9 -14Z',aqua)
        elif k==BF:
            path('-32 -51L-21 -66L18 -63L34 -47L26 -8L19 6L-25 1Z',jean,3.8)
            path('-25 -49L-11 -59L7 -50L24 -58L28 -31L3 -14L-20 -28Z',cream,3)
            path('-13 -43L-1 -34L3 -40L16 -45L13 -33L6 -29L3 -22L-11 -34Z',red,2)
            path('-36 -55L-20 -60L-9 -32L-16 1L-30 -8L-23 -34Z M17 -59L31 -55L24 -35L28 0L18 -4L13 -32Z',ocean,3.2)
            for x in (-20,18):line(f'{x} -44l3 11',gold,3)
        elif k==VT:
            path('-31 -54L-17 -65L22 -59L32 -40L25 -20L28 -7L12 3L-25 -4L-19 -20Z',z,4)
            path('-25 -52L-11 -60L6 -51L19 -59L29 -43L24 -23L10 -33L3 -17L-6 -28L-17 -24Z',iris,3.3)
            path('-19 -53L1 -43L20 -54L9 -39L19 -43L-3 -21L3 -36L-2 -33Z',glint,2.3)
            line('-29 -50L-15 -34L-7 -34 M14 -29L24 -37',cream,3.5)
        else:
            path('-29 -47L-14 -62L17 -57L29 -44L24 -19L31 -8L20 5L-24 5L-31 -16L-26 -24Z',z,3.7)
            path('-25 -52L-3 -60L21 -53L27 -38L15 -17L1 -12L-18 -21Z',c,3.6)
            if k==IK:
                path('-18 -42L-3 -39L3 -46L11 -37L22 -41L11 -30L16 -24L6 -27L4 -16L-1 -28L-14 -24L-9 -34Z',K)
                el(2,-34,5,pea,2);el(-11,-18,3,foam)
                path('-31 -55L-20 -67L13 -55L19 -46L0 -42L-26 -46Z',pond,3.4)
            if k==AX:
                path('-25 -53L27 -41L-9 -34L-16 -38L-8 -43L-24 -44Z M-4 -29L19 -37L7 -23L-15 -14Z',K)
                line('-24 -53L8 -46 M-1 -24L15 -30',cream,3)
            if k==KT:
                path('-30 -54L14 -66L25 -59L-8 -28L-18 -5L-29 -11L-21 -34Z',lava,3)
                path('-21 -53L0 -46L-19 -35L-12 -41Z M10 -45L26 -36L8 -20Z',red)
                line('-6 -38L9 -12 M4 -47L25 -20',K,3)
        path('-26 -7L20 -14L27 -6L-19 4L-28 1Z',K,2)
        path('-15 -5L7 -10L1 -3L-19 0Z',spot)
        bars(10,-10,-8,cream)

def limb(k,sp,q,near,d,fl,loss,flat):
    aa,ab,ac,kind=q
    size=form[k][4]
    ep=add(sp,v(aa,size));wp=add(ep,v(ab,size))
    c,z,s=style[k]
    scale={IK:.97,AX:.92,BF:1.27,KT:.79,LY:.84,VT:1.1}[k]
    if not near:c=z
    if k==LY and not near:
        # Support the bridge as it approaches the ground. Only the wrist flexes.
        cx,cy=cos(radians(d[0])),sin(radians(d[0]))
        reach=max(x*cy+y*cx for x,y in [(41,59),(60,39),(72,12),(74,2),(75,-10),(6,53),(-17,37),(89,-113),(-34,23)])*d[1]+3
        wp=(wp[0],min(-reach,wp[1]))
        ep=(ep[0],min(ep[1],wp[1]+32))
    if k==VT:
        ang=d[2] if near else d[0]
        if near and wp[0]<-59:
            wp=(max(-102,wp[0]),wp[1]);ang=max(-98,ang)
            d=(d[0],d[1],ang,d[3],d[4])
        wp=(wp[0],min(wp[1],-11-max(0,63*sin(radians(ang)))))
    if k==AX and near and wp[1]>-29 and kind=='reach':
        wp=(wp[0],-21);ac=159
    elif flat and wp[1]>-24:wp=(wp[0],-24)
    if flat and ep[1]>-19:ep=(ep[0],-19)
    with grp(n='close' if near else 'far'):
        a,l=link(sp,ep)
        with grp(*sp,a,l/40,scale):
            path('-11 -8L0 -16L21 -14L24 -11L37 -13L44 -4L43 10L32 15L13 11L4 17L-9 11Z',c,3.6)
            path('-6 -8L1 -13L16 -11L7 -7L5 -9L-6 2Z',cream if k!=KT else gold)
            path('1 9L18 0L10 8L32 5L27 11L9 10Z',K)
            if k in (BF,VT):
                path('-12 -12L2 -21L18 -16L15 1L0 18L-17 13L-9 2Z',z,3.3)
                path('-11 -9L6 -17L0 -7L11 -10L4 1L-8 9L-5 -5Z',s)
            if k==LY:
                path('-4 -9L8 -23L31 -16L18 -11L25 0L10 3L6 12L-9 8Z',cream,3)
                path('1 -7L10 -17L18 -16L10 -10L15 -3L5 5Z',gold)
            path('27 -13L35 -13L37 11L30 13Z',s,2.5)
        a,l=link(ep,wp)
        with grp(*ep,a,l/40,scale):
            path('-8 -9L4 -14L15 -10L34 -9L43 0L39 9L20 10L11 14L-5 11Z',rose if k==LY else ochre if k in leads or k==BF else z,3.8)
            path('9 -11L22 -14L37 -10L39 9L15 13L20 6L7 5Z',c,3)
            path('14 -9L35 -7L18 -3L25 -1L12 3Z',s)
            if k==AX:
                el(2,1,13,K);el(2,0,9,lava);el(2,0,5,cream)
            if k==KT and near:
                with grp(11,1):record(14,red,gold)
        if k==IK and not near:
            with grp(*wp):gun(d)
        if k==LY and not near:
            with grp(*wp):harp(d,loss)
        if k==VT:
            with grp(*wp):stick(d[2] if near else d[0],d[3])
        with grp(*wp,ac,scale):glove(kind,near)
def boots(k,hip,p,near,d):
    x,y,a=p; c,z,s=style[k]
    leg(k,hip,p,near)
    with grp(x,y-13*form[k][-1],a,form[k][-1]):
        if k==AX:
            path('-17 -13L-14 -27L8 -22L13 -10L30 -6L33 2L-19 1Z',gold,3)
            path('-16 -21L10 -14L3 -11L10 -7L-8 -4Z',K)
            for u in (-9,18):
                el(u,5,10,K,2);el(u,5,7,lava,1.8);el(u,5,3,cream)
                with grp(u,5,d[0]):line('1 -6L4 -3',gold,2)
        elif k==LY:
            path('-12 -5L-21 -35L-12 -29L-10 -45L8 -26L8 -9L21 0L-3 5Z',ocean,3)
            path('-16 -30L-3 -22L1 -29L-1 -12L-10 -15Z',gold)
        else:
            path('-16 -6L-19 -21L-6 -17L10 -22L17 -6L25 -1L12 1L8 -3L-12 4Z',z if near else K,3)
            path('-12 -11L6 -18L4 -13L14 -13L1 -7L-11 -4Z',s)
            if k in (BF,VT):line('-13 6L25 5',c,4)
def make(k,item):
    q,d=item;old.out=[]
    x,y,lean,gaze,l,r,f,b,fl,loss,h=q[:11]
    turn,compress,nod,hunch,rage=q[11:] or (0,1,0,0,0)
    _,half,height,arm,*_=form[k]
    pelvis=(x,-y)
    chest=add(pelvis,v(lean-90,height*compress))
    face=add(add(pelvis,v(lean-90,height*compress+(22 if k in leads or k==BF else 18)+nod)),v(lean,5))
    far=add(chest,v(lean*.35-hunch,arm*(.8-.52*turn)))
    near=add(chest,v(180+lean*.35+hunch,arm*(1-.78*turn)))
    flat=y<70 and abs(lean)>38
    if k==BF:cabinet(x,y+37,d,loss)
    if k==VT:
        bx=max(-21,min(21,chest[0]));by=-chest[1]-8
        if d[1]>.71:bx=max(-4,bx)
        if loss>1.2:by=y+6;bx=x
        with grp(bx,-by):
            path('-28 -22L21 -21L33 12L-11 31L-36 6Z',K,4)
            el(0,-2,17,iris,4);el(0,-2,9,gold if loss<.6 else V)
        wings(bx,by-8,d,loss)
    if k==KT:sail(x,y+52,d,fl)
    if k==IK:
        with grp(x-30,-max(y+29,42),lean*.4,.97,n='tank'):
            path('-23 -25L-14 -36L2 -36L15 -22L15 28L1 38L-21 28Z',pond,4)
            path('-18 -23L9 -22L10 13L-19 16Z',pea,3)
            line('-16 -12L8 -13 M-14 -6L-4 0L5 -6 M-13 22L7 21',K,3)
            el(-7,-24,6,orchid,2)
    if k==LY:
        with grp(*face,(0 if flat else 11+fl*.32+lean*.23),-.64 if flat else -.85 if lean<-24 else -1,min(1,max(.16,-face[1]/166)),n='tidal-hair'):
            path('7 -24Q38 -53 45 -2Q45 36 69 49Q76 72 56 98Q51 107 93 105L79 113L85 119Q32 142 26 107Q32 85 23 72L17 94L2 110L12 59L-6 18Z',depth,4.4)
            path('20 -21Q42 -17 38 11L61 53L50 45L56 63L33 44L31 64L23 34L30 20L26 -1Z M41 80Q28 117 75 112L55 119L38 115Q26 104 41 80Z',ocean)
            line('26 -17L35 -7 M39 31L50 49 M39 109L51 113',aqua,3)
        with grp(x,-y,fl*.25,1,min(1,y/91),n='fishtails'):
            path('-20 -18L-61 40L-50 33L-72 68L-50 62L-43 74L-14 43L-4 21L27 49L18 -10Z',wine,4)
            path('-24 2L-48 44L-42 40L-58 59L-43 53L-42 64L-26 36L-14 26Z',coral)
            line('-37 47L-23 24 M-54 56L-46 54',gold,3)
    if k==KT and not flat:
        with grp(x,-y,fl*.56,1,min(.96,y/90)):
            path('-9 -15L-45 15L-39 13L-74 45L-49 42L-52 53L-20 35L8 7L21 49L24 14L12 -8Z',red,3.3)
            line('-42 40L-22 27L-15 19',cream,3)
    limb(k,far,f,False,d,fl,loss,flat)
    boots(k,(x+half,-y),l,False,d)
    with grp(*pelvis,n='belt'):waist(k)
    boots(k,(x-half,-y),r,True,d)
    with grp(*pelvis,lean,1-.24*turn,compress,n='chest'):coat(k,loss)
    if k==VT:
        with grp(x+21,-y-8,lean*.4,1,.88,n='field-snare'):
            path('-31 -9L35 -8L32 17L22 23L-23 21L-30 13Z',iris,4)
            path('-28 1L-13 13L0 1L14 13L25 2L23 18L-22 17Z',gold,2)
            el(1,-8,34,cream,4,10);el(2,-8,25,depth if d[3]<.65 else gold,2,5)
    with grp(*face,gaze,1-.18*turn,1,n='portrait'):faces(k,h,loss,fl,flat or k==AX and lean<-52)
    limb(k,near,b,True,d,fl,loss,flat)
    a=''.join(old.out)
    under=re.sub(' id="[^"]+"','',a)
    under=re.sub('stroke="#[0-9a-f]+"','stroke="#ff8870"',under)
    under=re.sub('stroke-width="([0-9.]+)"',lambda m: 'stroke-width="'+str(round(float(m[1])+2.6,2))+'"',under)
    return '<g id="edge">'+under+'</g>'+a

def sketch(dst,items,cols=3,w=374,h=326,zoom=1,day=False):
    import resvg_py
    width=w*cols;height=h*ceil(len(items)/cols)
    bg='#9ed7e0' if day else '#231d37'
    layout=f'<rect width="{width}" height="{height}" fill="{bg}"/>'
    for j,(k,p) in enumerate(items):
        a=w*(j%cols+.47);b=h*(j//cols+1)-22
        layout+=f'<path d="M{a-145} {b}h320" stroke="#916379" stroke-width="1"/><g transform="translate({a} {b})">{make(k,p)}</g>'
    dst.write_bytes(resvg_py.svg_to_bytes(svg_string=svg(layout,width,height,0,0),zoom=zoom,skip_system_fonts=True))

