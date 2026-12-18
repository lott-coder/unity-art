"""晴昼海岸 · 轮队、场旗和日轮。原画右向，脚底为原点。"""
from city_clothes import *
from city_motion import animate,setp
from pathlib import Path
SKP,FLG,HEL='Skip','Flag','Helio'
cast3=SKP,FLG,HEL
form.update({SKP:(72,12,41,18,33,34,12,.93),FLG:(97,13,52,21,38,46,12,.95),HEL:(92,20,64,33,44,46,18,1.18)})
pixel={SKP:90,FLG:96,HEL:89}
ruby='#fa2841'; tomato='#ff512d'; merlot='#7b1d41'; plum='#441634'; salt='#fff4d8'; saffron='#ffba1c'; honey='#ffe778'
sea='#18738b';spray='#83dada';marine='#1d315a';pale='#a6bfe3';pink='#fd4371';salmon='#ffb181'
def start(k):
    if k==SKP:return (0,70,27,2,(41,-3,0),(-38,-3,0),F(60,-7,0),hand(154,97,95),-3,0,0)
    if k==FLG:return (0,96,-6,-1,(37,-1,0),(-29,-1,0),cue(71,5,-11),F(131,80,34),3,0,0)
    return (0,94,-9,-5,(39,-1,0),(-38,-1,0),F(59,12,-16),F(117,17,-72),-5,0,0)
def rig(k):
    # wrist angle or wheel rotation, extension, half split, apparent height, hub shift
    return {SKP:(-13,1,0,1,0),FLG:(-102,.77,0,1,0),HEL:(0,1,0,.94,0)}[k]
def flag(angle,extent,wave):
    # Pole goes along local +X. The fly edge lags the direction of travel.
    with grp(a=angle,n='starter-flag'):
        path('-28 -4L115 -4L126 0L115 5L-28 5Z',K,3.1)
        line('-23 -2H114',pale,2)
        path('-27 -5H-18V6H-27L-32 0Z M29 -5H40V6H29Z M107 -6H118L130 0L118 7H107Z',ruby,2.8)
        def xy(j,i):
            u=j/5
            x=46+12.4*i+u*(5+wave*.29)+4*sin(pi*u*2+wave*.04+i*.13)
            y=-4-90*extent*u+3.4*sin(u*pi*2.5+.64*i)*u
            return f'{x:.2f} {y:.2f}'
        def box(j,i,w=1,h=1):
            return 'L'.join((xy(j,i),xy(j+w,i),xy(j+w,i+h),xy(j,i+h)))+'Z'
        outline='L'.join([xy(j,0) for j in range(6)]+[xy(5,i) for i in range(1,6)]+[xy(j,5) for j in range(4,-1,-1)]+[xy(0,i) for i in range(4,0,-1)])+'Z'
        path(outline,salt,5.5)
        for j in range(5):
            for i in range(5):
                if (i+j)%2==0:path(box(j,i),K,.9)
        path('L'.join([xy(j,0) for j in range(6)]+[xy(j,.55) for j in range(5,-1,-1)])+'Z',ruby,1.7)
        line('L'.join(xy(5,i) for i in range(6)),ruby,3.3)
        path('L'.join([xy(1.85,0),xy(2.25,0),xy(2.55,5),xy(1.85,5)])+'Z','#7d59885a')
        path('34 -3L32 -24L39 -18L45 -37L43 -7Z',tomato,2.3)
def blade(angle):
    with grp(a=angle,n='crescent'):
        path('1 -4L23 -8L36 3L10 7L-2 5Z',S,3.1)
        path('9 -31C52 -40 67 -3 44 21L45 26L24 32L31 18Q50 -4 25 -16L27 -10L13 -18L-2 -19L12 -25Z',salt,3.9)
        path('13 -26Q49 -32 51 0L47 -4L43 10L37 15Q46 -11 22 -21L12 -21Z',ruby)
        with grp(21,0):record(10,ruby,saffron)
        line('37 -17L43 -9 M34 20L41 14',merlot,2.3)
def wheel(x,y,lean,drop,d):
    rot,wide,split,ht,dy=d
    with grp(max(-21,min(x,21)),-max(23,y-dy,ht*(108+6*split)+abs(lean)*.16),lean*.12,wide,ht,n='sun-wheel'):
        for side in (-1,1):
            with grp(side*17*split,side*split*5,side*(split*19),-side,1,n='east' if side>0 else 'west'):
                path('0 -96A96 96 0 0 0 0 96L0 69A69 69 0 0 1 0 -69Z',K,4)
                path('-2 -93A93 93 0 0 0 -2 93L-1 80A80 80 0 0 1 -1 -80Z',saffron if drop<.7 else O,2.6)
                line('-3 -72A72 72 0 0 0 -3 72',ruby if drop<.7 else V,4)
                for j in range(6):
                    a=15+j*30+(rot*side)%30-15
                    if a<6 or a>174:continue
                    with grp(a=-a):
                        path('-3 -94L-9 -87L-6 -79L2 -79L-2 -85L6 -94Z',K)
                        path('5 -92L0 -86L7 -88L11 -92Z',salt if drop<.7 else G)
                for a in (27,90,151):
                    with grp(a=-a):
                        path('-13 -87L-5 -105L10 -100L19 -91L8 -91L2 -77Z',tomato if drop<.7 else D,3.3)
                        path('-6 -89L-3 -100L7 -97L1 -94L0 -85Z',honey)
                        path('-6 -70L-12 -64L-3 -50L3 -54L9 -69Z',marine,3.2)
                        el(-1,-64,3.4,saffron)
                for h in (-1,1):
                    with grp(0,0,0,1,h):
                        path('0 -98L-12 -98L-21 -80L-7 -69L0 -69Z',plum,3)
                        path('-5 -95L-9 -95L-16 -81L-5 -75Z',ruby if drop<.7 else M)
def head(k,h,drop,fl,flat):
    if k==SKP:
        with grp(-13,-6,63 if flat else fl*.12,.84 if flat else 1):
            with grp(13,6):
                path('-11 -15L-30 -24L-62 -21L-47 -16L-74 -7L-57 -5L-64 2L-40 -2L-43 4L-16 0Z',marine,3.8)
                path('-28 -20L-48 -20L-39 -15L-63 -8L-47 -9L-49 -5L-25 -13Z',spray)
        path('-19 -19Q13 -29 20 -9L21 0L27 6L20 8L15 19L-1 16L-16 3Z',salmon,3.3)
        path('-27 -5Q-26 -27 -6 -30Q17 -34 26 -13L34 -10L3 4L-21 10Z',sea,3.9)
        path('-23 -8Q-18 -28 4 -27L-9 -20L19 -24L22 -18L-7 -8L-16 2Z',salt)
        path('-36 -17L-13 -15L-16 -6L4 -13L-14 7L-21 -3Z',ruby,2.5)
        path('-5 -7L31 -15L23 0L5 6Z',K,2.2)
        if not h: path('1 -5L26 -11L19 -6L8 1Z',honey)
        else:line('4 -1L12 -6L19 -5',salt,2)
        with grp(-14,1):record(10,tomato,salt)
        path('4 8L19 5L14 10L8 12Z',K)
        line('6 9L13 8',salt,1.6)
    elif k==FLG:
        path('-19 -7L-26 -21L-17 -29L-24 -40L-10 -35L-8 -51L2 -43L15 -45L26 -30L16 -24L22 -12Z',merlot,3.8)
        path('-12 -31L-5 -39L-3 -32L11 -40L18 -31L7 -33L-2 -25Z',tomato)
        path('-23 -16L-13 -27L22 -24L20 -6L27 1L21 5L18 16L7 19L-16 8Z',E,3.7)
        path('-15 -19L15 -19L19 -8L23 0L10 8L16 14L5 11L-9 1Z',salmon)
        path('-23 -6L-30 -16L-19 -26L1 -22L12 -27L23 -17L31 -13L6 -5L-15 4Z',pink,3.5)
        path('-18 -15L17 -21L12 -12L-19 -8Z',salt)
        path('-23 -11L-32 7L-18 3L-22 22L-7 7L-6 -6Z',plum,3)
        path('-4 -3L25 -12L19 -1L5 3Z',K)
        if not h:path('3 -3L20 -8L14 -3L9 -1Z',salt)
        else:line('4 -1L9 -5L16 -4',ruby,1.7)
        el(-13,6,6,saffron,2.1);el(-13,6,2,K)
        path('-3 8L19 4L15 13L4 12Z',K)
        if not h:line('3 8L15 7',salt,2.4)
    else:
        path('-26 -18L21 -23L24 -4L32 3L23 9L21 22L3 26L-19 13L-29 -3Z',A,4)
        path('-7 -12L21 -17L22 -3L28 2L18 6L20 14L10 21L2 16Z',E)
        path('-17 -10L28 -16L26 -3L17 2L12 -2L7 3L-11 2Z',K,2)
        if drop<.6 and not h:path('-6 -6L9 -6L6 -1Z M15 -8L25 -11L21 -6L17 -5Z',saffron)
        path('13 4Q22 6 32 0L28 11L20 15L12 11L4 16L-12 9L-18 1L-5 5L5 3Z',K,2)
        path('-7 6L6 6L4 9Z M16 8L26 5L22 9Z',V)
        path('-27 -14L-39 -31L-8 -43L23 -42L37 -30L22 -18L14 -8Z',merlot,4.1)
        path('-30 -29L-12 -39L22 -38L29 -31L8 -35L-10 -30L-9 -25Z',ruby)
        path('-29 -20L21 -26L41 -20L32 -14L0 -8L-24 -10Z',K,3)
        line('-27 -16L19 -22L34 -19L3 -13',saffron,3.4)
        with grp(6,-25,7):record(10,saffron,honey)
        el(-20,1+12*drop,11,marine,3.8);el(-20,1+12*drop,6,saffron,2)
        line('-21 0L-18 14L-7 18L9 18',K,3)
        path('4 15L19 13L23 17L19 22L4 21Z',saffron,2.3)

def torso(k,loss):
    if k==SKP:
        path('-28 -38L-17 -51L13 -49L26 -35L16 -19L21 -8L9 3L-18 0L-22 -9L-29 -17Z',sea,3.8)
        path('-24 -36L20 -43L25 -30L10 -16L-16 -13Z',salt,3)
        path('-19 -31L16 -38L9 -31L21 -34L2 -20L6 -28L-8 -23Z',ruby)
        path('-35 -48L-29 -58L-9 -53L12 -49L4 -39L-25 -30Z',marine,3.5)
        path('-31 -47L-26 -53L-2 -47L-12 -46L-4 -43L-24 -37Z',spray)
        line('-18 -6L14 -11',K,5)
    elif k==FLG:
        path('-24 -55L-2 -63L20 -57L31 -39L19 -21L25 -4L8 5L-24 -4L-18 -18L-30 -32Z',marine,3.4)
        path('-25 -51L1 -59L22 -51L19 -35L0 -23L-21 -33Z',salt,3)
        path('-14 -44L0 -51L5 -39L23 -46L4 -29L-2 -33L-7 -39Z',K)
        path('-36 -33L-30 -62L-10 -68L-3 -48L-8 -39L-2 -9L-23 6L-24 -12L-35 -19L-26 -28Z M20 -61L31 -51L34 -35L28 -24L31 -7L19 -13Z',pink,3)
        path('-29 -51L-15 -61L-18 -44L-12 -27L-23 -22L-19 -14L-14 -11L-22 -5L-25 -16L-30 -19L-22 -31Z',merlot)
        line('-13 -28L-4 -14 M24 -50L27 -33',saffron,3)
        path('-19 -7L23 -17L26 -7L-15 1Z',salt,3)
        bars(-7,-8,-14)
    else:
        path('-40 -56L-15 -73L24 -75L42 -52L37 -28L27 -9L33 -1L-30 6L-26 -9L-35 -28Z',marine,4)
        path('-35 -58L-19 -74L8 -62L29 -74L41 -61L32 -32L15 -11L-19 -16Z',ruby,3.5)
        path('-24 -71L7 -58L32 -72L16 -42L8 -18L-13 -50Z',K,3.2)
        path('-10 -60L5 -56L12 -47L23 -61L12 -33Z',salt)
        path('-36 -62L-19 -62L-10 -44L-22 -49L-11 -31L-18 -16L-35 -26Z M18 -13L32 -51L43 -54L35 -24L30 -6Z',merlot,2.5)
        path('-32 -62L-17 -54L-7 -34L-23 -44L-31 -48Z M36 -58L43 -63L31 -37Z',saffron)
        line('-22 -34L7 -22L32 -32 M-21 -28L8 -16L27 -24',honey,2.5)
        with grp(6,-21):record(11,ruby if loss<.6 else S,saffron)
        path('-31 -11L30 -16L32 -7L-30 1Z',K,2)
        path('-3 -12L14 -14L16 -5L-3 -3Z',saffron,2.4)
def arm(k,shoulder,q,near,d,fl):
    a,b,c,mode=q
    size=form[k][4]
    elbow=add(shoulder,v(a,size));wrist=add(elbow,v(b,size))
    heavy=k==HEL
    col={SKP:sea,FLG:pink,HEL:ruby}[k] if near else {SKP:marine,FLG:merlot,HEL:D}[k]
    if wrist[0]<-104:
        elbow=(elbow[0]+(-104-wrist[0])*.48,elbow[1]);wrist=(-104,wrist[1])
    with grp(n='arm-close' if near else 'arm-far'):
        a,l=link(shoulder,elbow)
        with grp(*shoulder,a,l/40,1.39 if heavy else 1):
            path('-11 -7L-3 -14L12 -16L29 -10L41 -11L45 11L33 14L21 11L1 16L-10 11Z',col,3.5)
            path('1 -12L16 -13L29 -8L14 -5L6 -7L-6 1Z',salmon if heavy else salt)
            path('7 6L18 0L12 6L34 5L26 11L14 9L0 12Z',marine)
            path('29 -13L37 -14L37 14L28 13Z',salt if near else G,2.8)
            if heavy:
                path('-16 -13L-1 -20L16 -14L19 -4L11 12L-2 19L-13 13L-9 -3Z',saffron,3)
                line('-7 -13L1 -10L6 1L-4 13 M1 -14L11 -5L11 5',merlot,2.8)
            if k==FLG:
                path('-3 -13L7 -14L3 -5L-7 -4Z M3 -5L13 -7L11 2L1 4Z M-7 -4L3 -5L0 4L-9 5Z',K)
        b,l=link(elbow,wrist)
        with grp(*elbow,b,l/40,1.33 if heavy else 1):
            path('-6 -8L8 -14L18 -8L24 -12L42 -10L44 10L29 13L17 9L6 13L-8 9Z',marine if heavy else salmon if near else A,3.5)
            path('9 -11L17 -10L22 -15L38 -10L34 10L18 14L10 7L15 4Z',col,3)
            path('14 -10L24 -12L30 -6L17 -3Z M21 3L36 -6L32 3L19 9Z',saffron if heavy else salt)
            if k==SKP:
                with grp(4,0):record(11,ruby,salt)
        if k==FLG and near:
            angle,extent=d[:2]
            # Flag cloth folds inward at the rear edge of the arena.
            with grp(*wrist):
                flag(angle,min(extent,max(.18,(148+wrist[0]+min(0,120*cos(radians(angle))))/97)),fl)
        if k==SKP and not near and d[1]>.45:
            with grp(*wrist):blade(d[0])
        with grp(*wrist,c,1.13 if heavy else .9):glove('fist' if k==FLG and near else mode,near)
def drawleg(k,hip,f,near):
    if k==SKP:
        leg(SK,hip,f,near)
        with grp(f[0],f[1]-13,f[2],.89):
            path('-16 -7L-20 -21L-8 -17L6 -22L11 -10L0 -3Z',sea,3.2)
            path('-8 -13L7 -17L8 -12L-6 -9Z',salt)
    else:
        leg(k,hip,f,near)
        with grp(f[0],f[1]-12.8*form[k][-1],f[2],form[k][-1]):
            if k==HEL:
                path('-16 -8L-21 -24L-4 -21L13 -26L15 -9L24 -5L16 1L2 -4L-12 5Z',marine,3)
                line('-13 -15L8 -18 M-9 -8L12 -12',saffron,3)
                path('-15 4L32 4L31 11L-15 11Z',K,2.5)
                bars(4,4,0,tomato)
            else:
                path('-17 -7L-19 -20L6 -26L14 -10L24 -4L14 -2L8 -7L-14 3Z',merlot,2.8)
                line('-16 -12L4 -17 M-9 -5L11 -10',pink,3.8)
def make(k,item):
    q,d=item
    old.out=[]
    x,y,lean,gaze,foot,heel,f,z,fl,drop,h=q[:11]
    turn,compress,nod,hunch,rage=q[11:] or (0,1,0,0,0)
    _,b,height,half,*_=form[k]
    pelvis=(x,-y)
    chest=add(pelvis,v(lean-90,height*compress))
    neck=add(pelvis,v(lean-90,height*compress+{SKP:18,FLG:19,HEL:25}[k]+nod))
    face=add(neck,v(lean,5))
    lf=add(chest,v(lean*.35-hunch,half*(.8-.52*turn)))
    ln=add(chest,v(180+lean*.35+hunch,half*(1-.78*turn)))
    flat=y<69 and lean<-39
    if k==HEL:wheel(x,y+32,lean,drop,d)
    if not flat and k!=SKP:
        with grp(x,-y,fl*.31+lean*.2,1,min(y/85,1),n='tails'):
            if k==HEL:
                path('-19 -36L-52 -45L-41 -21L-70 42L-43 31L-44 58L-13 30L7 6L38 39L30 -16Z',merlot,3.9)
                path('-41 -23L-57 29L-34 19L-38 42L-9 11L-31 20L-27 6Z',tomato)
                line('-64 34L-37 24L-40 48L-18 30',saffron,3.1)
            else:
                path('-17 -10L-73 5L-60 8L-72 19L-42 13L-56 34L-28 24L-8 -4Z',pink,3.2)
                line('-55 10L-22 3 M-42 24L-28 15',salt,2.8)
    arm(k,lf,f,False,d,fl)
    drawleg(k,(x+b,-y),foot,False)
    with grp(*pelvis,n='belt'):waist(k)
    drawleg(k,(x-b,-y),heel,True)
    with grp(*pelvis,lean,1-.24*turn,compress,n='core'):torso(k,drop)
    with grp(*face,gaze,1-.18*turn,1,n='head'):head(k,h,drop,fl,flat or gaze<-81)
    arm(k,ln,z,True,d,fl)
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

