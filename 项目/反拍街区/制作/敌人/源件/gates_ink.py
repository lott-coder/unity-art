"""BACKBEAT / Sluice & Spire. Hand-drawn vector pieces in shoe coordinates."""
from city_clothes import *
from city_motion import setp, animate
from pathlib import Path
SG,PR='Surge','Prism'
duo=SG,PR
form.update({SG:(88,20,63,35,43,44,18,1.12),PR:(105,10,52,17,38,50,9,.88)})
density2={SG:92,PR:94}
ocean='#174780';cobalt='#273161';foam='#79c7e8';brick='#8c2134';red='#ff3034';apricot='#ffa462'
jade='#256274';pearl='#fff5e7';orchid='#dc235b';wine='#732540';peach='#ffb182';gold='#f8c44d';rose='#ff5672';lav='#a4a5ec'
def spike(x,y,rx,ry,c=pearl):
    path(f'{x-rx} {y}l{rx*.78} {-ry*.21}L{x} {y-ry}l{rx*.22} {ry*.79}L{x+rx} {y}l{-rx*.78} {ry*.21}L{x} {y+ry}l{-rx*.22} {-ry*.79}Z',c)
def hammer(front,loss,handle=61):
    # Lacquered resonator, taped shaft and trigger band.
    with grp(n='mallet-front' if front else 'mallet-back'):
        with grp(0,0,0,handle/61,1):
            path('-13 -5H52V6H-10L-17 2Z',ocean,3.7)
            path('-15 -4H-8V6H-15L-19 0Z M24 -5H45V6H24Z',sun,2.8)
            line('28 -4L24 4 M35 -4L31 4 M42 -4L38 5',brick,2)
        with grp(handle,0,6):
            path('-21 -23L-11 -29L17 -29L27 -21L28 18L18 27L-13 27L-21 19Z',cobalt,4)
            path('-20 -18L-10 -22H19L26 -15V17L18 21H-13L-20 16Z',R if front else D,3)
            path('-18 -18H-8L-3 -2L-10 17H-17L-11 -3Z M1 -18L7 -19L10 -3L3 18L-3 18L5 -3Z',B)
            path('-24 -22L-12 -30H15L25 -24L20 -18H-13L-22 -15Z',sun,3)
            path('-24 19L-15 16H19L27 14L24 23L13 28H-12L-23 25Z',Y,3)
            path('-17 -25L-9 -28H6L-7 -23Z M-19 19L-6 20L-1 24H-11Z',pearl)
            el(16,0,12,pearl if front else G,3.7,23)
            el(16,0,7,brick,2,15)
            el(17,0,4,red if loss<.7 else S,1.5,9)
            line('-14 -13L-16 -2 M-6 -16L-3 -5',H,2)
            if loss>.5:line('17 -20L12 -9L18 -7L14 1L23 11',K,3)
def fan(opening,loss):
    # Rib count stays fixed as the reflected panels open in the grip.
    opening=max(0,min(1,opening))
    span=8+118*opening
    with grp(n='mirror-fan'):
        path('-9 -6H26L29 4L-9 7L-15 0Z',gold,3.1)
        if opening>.05:
            for i in range(8):
                a=-span/2+span*i/8;b=a+span/8
                def pt(x,r):
                    u,w=v(x,r);return f'{u:.2f} {w:.2f}'
                p,q=pt(a,84),pt(b,84);tip=pt((a+b)/2,90 if i in (0,7) else 86)
                path(f'5 0L{p}L{tip}L{q}Z',wine if loss else (pearl if i%2 else lav),2.8)
                path(f'{pt(a,38)}L{pt(a,70)}L{pt(b,57)}L{pt(b,32)}Z',orchid if i%2 else rose)
                path(f'{pt(a,75)}L{p}L{tip}L{q}L{pt(b,68)}L{pt((a+b)/2,76)}Z',gold if i in (0,7) else jade if i%2 else S)
                line(f'3 0L{p}',K,1.55)
                line(f'6 0L{pt(a,27)}',gold,1.1)
            if opening>.55:spike(60,0,7,13,pearl)
        for a in (-span/2,span/2):
            with grp(a=a):
                path('5 -3L80 -5L92 0L79 4L4 3Z',S,3.1)
                path('16 -1L77 -3L85 0L76 1L20 2Z',pearl if loss<.5 else G)
                path('39 0L77 -3L65 1Z M72 -3L78 -7L89 0L75 3Z',rose)
                el(78,-1,2,pearl)
        el(2,0,8,gold,2);el(2,0,4,red,1)
def arm(k,shoulder,pose,near,loss):
    a,b,c,mode,op=pose
    size=form[k][4]
    elbow=add(shoulder,v(a,size));wrist=add(elbow,v(b,size*.99))
    ma=mb=1
    handle=61
    if near:
        # Foreshorten the trailing arm into the depth plane near the rear contour.
        if k==SG:
            cosc=max(.001,-cos(radians(c)))
            limit=-109+33*cosc
            handle=min(61,max(34,(111+wrist[0])/cosc))
        else:limit=-108
        if wrist[0]<limit:
            dx=limit-wrist[0]
            elbow=(elbow[0]+dx*.39,elbow[1]);wrist=(limit,wrist[1])
            a,z=link(shoulder,elbow);ma=max(.45,z/size)
            b,z=link(elbow,wrist);mb=max(.48,z/(size*.99))
        if k==SG and wrist[0]+handle*cos(radians(c))<-111:
            handle=max(33,(111+wrist[0])/cosc)
    with grp(n='near-arm' if near else 'lead-arm'):
        if k==SG:
            with grp(*shoulder,a,ma,1):
                path('-13 -9L-2 -21L15 -18L24 -12L35 -14L49 -10L48 12L31 18L13 16L-8 21L-17 5Z',E if near else A,4.6)
                path('-13 12L4 7L19 11L37 4L31 14L15 18L-5 18Z',A)
                path('1 -16L16 -13L22 -6L15 -9L4 -7L-4 2L-10 1Z',apricot if near else E)
                path('6 -18L14 -16L14 -7L29 -11L17 4L28 2L19 13L8 15L16 5L4 10L11 -1Z',ocean,2.3)
                path('30 -14L41 -14L43 13L31 18Z',pearl if near else V,3)
            with grp(*elbow,b,mb,1):
                path('-8 -12L7 -17L17 -13L24 -19L43 -12L48 9L31 14L18 12L5 19L-7 13Z',ocean,4)
                path('4 -13L15 -10L19 10L12 14L0 8Z M26 -15L38 -11L41 9L32 11Z',red if near else D,2)
                path('4 -13L14 -9L17 -5L5 -6Z M29 -14L38 -10L39 -4L33 -6Z',W)
                line('15 11L25 -4L22 8L32 1',foam if near else G,3)
                with grp(6,0):record(10,red,Y)
        else:
            with grp(*shoulder,a,ma,1):
                path('-7 -7L3 -13L19 -10L28 -6L38 -8L41 7L23 7L7 12L-5 8Z',peach if near else E,3.4)
                path('-11 0L-2 -13L16 -15L12 -9L25 -3L13 11L-6 13Z',orchid,3)
                path('0 -5L12 -10L9 -1L19 -2L4 8Z',pearl)
                line('24 -6L24 6 M29 -5L29 5',K,2.2)
            with grp(*elbow,b,mb,1):
                path('-8 -10L13 -9L22 -7L35 -10L43 8L32 6L25 9L8 7L-6 11Z',jade if near else S,3.4)
                path('-4 -7L7 -7L16 6L9 6Z M10 -6L15 -6L23 5H18Z',pearl)
                path('29 -10H37L39 8H30Z',gold,2.3)
        with grp(*wrist,c,n='hand-near'if near else 'hand-lead'):
            if k==SG:hammer(near,loss,handle)
            elif not near:fan(op,loss)
            if k==PR and near:glove(mode,near)
            else:
                path('-7 -9L2 -13L13 -9L15 -2L12 10L-1 11L-9 4Z',S,3)
                path('-6 -5L1 -9L10 -6L7 -2L-2 0Z',pearl)
                path('-3 1L10 -1L8 6L-1 7Z',D if k==SG else rose)
                line('3 -1L3 5',K,1.8)

def head(k,h,drop,fl):
    if k==SG:
        path('-24 -17L4 -28L23 -17L28 -1L24 15L15 28L-9 24L-24 7Z',E,4)
        path('-22 -5L-3 -7L-6 8L-1 11L18 11L13 20L-6 24L-24 5Z',A)
        path('-29 -1L-40 -17L-28 -17L-46 -31L-29 -28Q-28 -52 -5 -60Q13 -70 33 -48L41 -30L29 -37L32 -24L21 -30L4 -19L-9 1Z',ocean,4)
        path('-32 -30L-23 -30Q-26 -52 -6 -57L8 -59L-5 -53Q-14 -47 -8 -35Q0 -53 14 -49L11 -54L24 -47L34 -35L21 -42L25 -35L12 -39L-2 -25L-18 -19Z',foam)
        path('-16 -25L-12 -44L-9 -33L-2 -42L-1 -30L10 -33L-7 -22Z',pearl)
        path('-27 -15L-11 -23L27 -24L33 -17L25 -10L-12 -5L-25 2Z',red,3)
        path('-10 -15L-6 -20L2 -14L12 -20L5 -11L0 -11Z',W)
        line('-9 -8L8 -2L25 -11 M17 2L22 6L15 6',K,4)
        if h<.2:path('-4 -6L8 -3L3 1H-4Z M16 -4L25 -9L21 -2Z',T)
        path('-12 -2L1 6L15 9L29 4L26 22L16 31L-3 22L-13 13Z',cobalt,3.5)
        path('-9 4L-2 8L-2 16L4 11L8 21L13 15L18 25L21 12L26 10L21 25L15 28L-6 18Z',ice if drop<.6 else G)
        with grp(-20,2+drop*14,-17+drop*22):
            el(0,0,15,red,3.4);el(0,0,10,K);el(0,0,6,Y if drop<.5 else S)
            bars(-4,-2,-22)
    else:
        path('-19 -10L-7 -24L18 -19L22 -6L19 9L11 19L-8 11L-19 0Z',peach,3.4)
        path('-15 -10L-12 6L0 10L-6 2L-2 -7Z',E)
        path('-26 12L-37 27L-29 6Q-42 -19 -23 -34L-10 -27Q8 -47 34 -22L25 -19L37 -16L22 -9L13 -14L-1 -9L-11 -1L-17 15L-15 2Z',K,3.8)
        path('-29 2Q-36 -17 -22 -30L-14 -23L-4 -26L-18 -14L-7 -18L-22 -9L-27 14Z M-2 -26Q9 -35 25 -24L9 -26L19 -22L3 -20Z',jade)
        path('-14 -16L-8 -21L-2 -31L11 -31L1 -27L2 -22L-4 -22Z',pearl)
        path('-31 -9L-48 -24L-34 -21L-43 -34L-14 -15Z',gold,2.6)
        path('-15 -8L29 -14L18 2L13 -3L5 2Z',pearl if drop<.6 else S,2.9)
        if not h and drop<.6:path('-5 -6L11 -7L4 -2Z M15 -8L23 -10L17 -5Z',orchid)
        if drop>.6:line('4 -9L10 -6L7 -2 M-2 -4L3 -2',rose,1.7)
        path('5 9L15 6L12 11H8Z',wine)
        with grp(-17,2+drop*6,fl*.33):
            path('-7 1L0 -5L6 2L1 23L-6 11Z',gold,2.3)
            path('-5 6L0 4L2 15Z',pearl)
            spike(-2,0,6,7)
def back(k,fl,drop,y):
    if k==SG:
        with grp(-16,-30,.4*fl,.93,min(1,y/90)):
            path('6 15L-44 -18L-41 -3L-64 -12L-49 13L-62 19L-32 18L-57 52L-24 31L-17 58L-2 28Z',red,3.9)
            path('-31 22L-39 35L-12 19L-5 40L-2 29L-3 9L-30 8L-49 -3L-43 10Z',D)
    else:
        with grp(-8,-9,fl*.41,.94,min(1,y/92)):
            path('4 -19L-25 -24L-26 -11L-41 -16Q-43 4 -70 28L-50 25L-75 63L-31 49L-34 76L-15 63L-9 74L11 15Z',orchid,3.5)
            path('-1 -4L-34 61L-28 44L-67 57L-47 36L-52 46L-25 32L-32 34L-16 20L-14 6Z',wine)
            path('-2 6L-27 28L-21 29L-51 42L-42 24L-56 23L-27 1Z',pearl)
            path('-17 12L-34 22L-37 17Z M-27 17L-31 25L-44 30Z',jade)
def jacket(k,drop,h):
    if k==SG:
        path('-28 6L-31 -20L-46 -55L-28 -75L24 -72L41 -61L39 -29L29 -11L32 3L7 12Z',K,4)
        path('-37 -46L-29 -70L1 -76L31 -67L30 -44L12 -13L-34 -20Z',E,3)
        path('3 -51L10 -43L26 -51L15 -35L9 -31L-13 -39Z',A)
        path('-25 -81L-6 -70L-9 -49L-1 -8L-29 1L-43 -41L-55 -36L-51 -66Z M19 -76L36 -76L45 -49L32 -9L15 -4L27 -55Z',brick,4)
        path('-50 -63L-42 -69L-32 -65L-23 -71L-14 -55L-29 -55L-27 -27L-35 -36L-40 -52L-52 -44Z M23 -69L37 -72L41 -52L35 -49L32 -60Z',red)
        path('-38 -31L-19 -38L-8 -24L-25 -18Z M25 -23L35 -35L35 -25Z',W)
        with grp(5,-18,8):
            el(0,0,21,pearl if drop<.6 else G,4,17)
            el(0,0,15,K,1,12);el(0,0,11,ocean if not drop else S,1,8)
            line('-10 1L-6 1L-3 -6L2 8L6 -2L11 -3',foam if not drop else R,2.7)
    else:
        path('-18 -59L-25 -69L-6 -65L6 -55L20 -67L26 -51L20 -25L14 -8L21 4L-12 8L-22 -10L-15 -22L-24 -40Z',S,3.5)
        path('-17 -55L-4 -62L12 -54L19 -51L3 -28Z',pearl)
        path('-25 -54L-8 -45L11 -21L-4 -6L-23 -11L-17 -23L-26 -28L-17 -29L-28 -44Z M18 -52L29 -58L24 -30L12 -15L6 -25Z',orchid,2.5)
        path('-21 -39L-13 -38L-3 -25L-14 -30Z M-9 -29L5 -19L-8 -9L-4 -21Z M10 -26L19 -44L18 -32Z',rose)
        line('-12 -11L17 -25 M-15 -7L15 -18',gold,2.3)
        path('-19 -60L0 -49L9 -39L-2 -44L-25 -48L-34 -62Z',jade,2.7)
        spike(4,-47,5,9,gold)

def boots(k,f,near):
    with grp(f[0],f[1]-12.8*form[k][-1],f[2],form[k][-1]):
        if k==SG:
            path('-17 -3L-21 -23L-1 -22L13 -29L18 -7L10 -1Z',ocean,3)
            path('-17 -16L9 -19L12 -12L-14 -7Z M-14 4H29V11H-14Z',red,2.6)
            bars(0,4,0,K);line('-14 -11L6 -14',W,2)
        else:
            path('-16 -8L-18 -23L-6 -18L10 -27L8 -8L21 -3L34 5L29 9L3 5L-9 9Z',jade,3)
            path('-12 -10L8 -19L6 -11L-15 -3Z M0 0L10 -7L18 -4L5 3Z',pearl)
            line('-9 4L-2 1L15 5L29 5',gold,2.1)
def make(k,pose):
    old.out=[]
    x,y,lean,gaze,foot,heel,f,z,fl,drop,h=pose[:11]
    turn,compress,nod,hunch,rage=pose[11:] or (0,1,0,0,0)
    level,b,height,half,*_=form[k]
    pelvis=(x,-y)
    chest=add(pelvis,v(lean-90,height*compress))
    neck=add(pelvis,v(lean-90,height*compress+(23 if k==SG else 20)+nod))
    face=add(neck,v(lean,5))
    lf=add(chest,v(lean*.35-hunch,half*(.8-.52*turn)))
    ln=add(chest,v(180+lean*.35+hunch,half*(1-.78*turn)))
    flat=y<77 and lean<-37
    if k==PR:
        with grp(*face,gaze*.15,n='silk'):
            with grp(-21,-18,fl*.43,max(.39,min(.98,(112+face[0])/98)),.49 if flat else .9):
                path('2 3L-20 -16Q-34 -19 -47 -1L-40 -5L-65 42L-67 22L-82 58L-79 52L-97 61Q-81 41 -76 6Q-60 -37 -37 -37L-41 -47L-21 -35Z',K,3.5)
                path('-8 -6L-32 -28L-28 -21Q-53 -22 -70 15L-66 -7L-78 23L-62 -17L-38 -33L-30 -29L-34 -39Z',jade)
                path('-32 -27L-60 -19L-53 -27L-71 -11L-56 -31L-32 -34Z',rose)
    with grp(x,-y,lean*.38,n='streamers'):
        if not flat:back(k,fl,drop,y)
    arm(k,lf,f,False,drop)
    leg(k,(x+b,-y),foot,False);boots(k,foot,False)
    with grp(*pelvis,n='belt'):waist(k)
    leg(k,(x-b,-y),heel,True);boots(k,heel,True)
    with grp(*pelvis,lean,1-.27*turn,compress,n='core'):jacket(k,drop,h)
    with grp(*face,gaze,1-.19*turn,1,n='head'):head(k,h,drop,fl)
    arm(k,ln,z,True,drop)
    a=''.join(old.out)
    under=re.sub(' id="[^"]+"','',a)
    under=re.sub('stroke="#[0-9a-f]+"','stroke="#ff887d"',under)
    under=re.sub('stroke-width="([0-9.]+)"',lambda m: 'stroke-width="'+str(round(float(m[1])+2.8,2))+'"',under)
    return '<g id="edge">'+under+'</g>'+a
def baton(a,b,c,o=0):return (a,b,c,'fist',o)
def palm(a,b,c,m='reach'):return (a,b,c,m,0)
def start(k):
    if k==SG:return (0,86,9,3,(42,-1,0),(-43,0,0),baton(65,6,-55),baton(129,81,202),-7,0,0)
    return (0,103,-8,6,(36,-1,0),(-25,0,0),baton(55,4,-48,.65),palm(143,48,-2,'cue'),-12,0,0)
def sketch(dst,items,cols=3,w=410,h=350,zoom=1):
    import resvg_py
    width=w*cols;height=h*ceil(len(items)/cols)
    layout=f'<rect width="{width}" height="{height}" fill="#231d37"/>'
    for j,(k,p) in enumerate(items):
        a=w*(j%cols+.5);b=h*(j//cols+1)-24
        layout+=f'<path d="M{a-164} {b}h328" stroke="#916379" stroke-width="1"/><g transform="translate({a} {b})">{make(k,p)}</g>'
    dst.write_bytes(resvg_py.svg_to_bytes(svg_string=svg(layout,width,height,0,0),zoom=zoom,skip_system_fonts=True))

