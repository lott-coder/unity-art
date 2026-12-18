"""绝响 ZERO · 身体沿用原稿，随身装置分六片、四条独立指挥臂。"""
from city_attacks import *
import city
from functools import lru_cache
import resvg_py
gold='#ffbe66'; pearl='#fff2d3'; coal='#21152d'; scarlet='#ff293f'; ember='#b31c39'
def bound(x,a=0,b=1):return min(b,max(a,x))
def part(i,lit,shatter):
    # Concentric record grooves on a broken annular sector
    face='#2e1f3e' if lit else S
    blade=scarlet if lit else M
    edge=gold if lit else V
    path('-41 -80A90 90 0 0 1 40 -81L31 -70L35 -64L20 -56L21 -47L4 -42L-9 -46L-23 -41L-21 -57L-34 -60Z',K,4)
    path('-39 -78A88 88 0 0 1 36 -80L30 -73L20 -69L17 -59L2 -55L-8 -61L-28 -61Z',face)
    path('-44 -79A90 90 0 0 1 41 -80L36 -73Q-1 -91 -40 -73Z',V,2)
    line('-38 -69Q1 -87 34 -71',gold if lit else tin,2.2)
    line('-32 -62Q1 -78 31 -65',V,2.2)
    for r in [73,78,84]:
        line(f'{-r*.39} {-r*.92}Q-2 {-r*1.07} {r*.36} {-r*.93}',V if r==78 else K,1.5)
    path('-28 -58Q-7 -66 26 -60L15 -53L7 -54L-3 -47L-17 -46L-16 -52Z',blade,2.1)
    path('-32 -81Q-9 -93 31 -83L22 -80Q3 -85 -6 -82L-5 -85Z',edge)
    path('-22 -66L-7 -85L4 -84L-13 -67Z M-8 -68L5 -84L10 -84L-1 -69Z',tin)
    if i in (0,1,5):
        peak=118 if not i else 105
        path(f'-23 -82L-32 -106L-10 -96L0 {-peak-11}L11 -95L29 -105L18 -77L0 -65Z',K,3.4)
        path(f'-19 -82L-25 -98L-9 -89L0 {-peak-3}L9 -88L22 -97L14 -81L1 -69Z',edge)
        path(f'-15 -83L-3 -86L0 {-peak+5}L6 -83L13 -86L3 -75Z',blade)
        path('-4 -80L0 -91L4 -81L0 -75Z',pearl if lit else M)
    else:
        path('-27 -78L-19 -93L-8 -87L-15 -77Z M4 -87L11 -97L19 -92L13 -83Z',blade,2.5)
    bars(8,-67,14,edge)
def rail(a,b,w,lit):
    d,l=link(a,b)
    with grp(*a,d,l/60,w):
        path('-3 -7L9 -12L27 -6L48 -11L62 -6L58 7L38 10L28 6L13 10L0 7Z',coal,4.2)
        path('3 -4L11 -9L23 -4L13 -3L8 4Z M19 3L51 -7L55 -2L30 4Z',V)
        path('5 8L32 -3L25 1L53 -4L45 2L17 6Z',R if lit else M)
        path('39 -5L50 -13L62 -11L64 8L54 11L46 5L55 -5Z',gold if lit else G,2.7)
def palm(x,y,angle,op,lit,size,flip):
    with grp(x,y,0,size*flip,size):
        with grp(a=angle):
            path('-17 -11L-4 -19L15 -15L21 -6L20 12L9 18L-9 15L-18 5Z',coal,4)
            path('-15 -7L-7 -16L10 -13L3 -7L-7 -2L-13 7Z',gold if lit else V)
            path('-10 8L12 1L17 6L8 13L0 13Z',ember if lit else M)
            for i in (2,1,0):
                with grp(8,10*i-10,(i-1)*22*op-12*(1-op)):
                    b=10+op*(10 if i!=1 else 15)
                    path(f'-3 -5L{b-4} -6L{b+2} 0L{b-3} 6H-3Z',G if lit else V,3)
                    with grp(b,0,(1-op)*97+op*(17 if i!=1 else 5)):
                        path('0 -5L10 -4L17 1L8 1L6 5H0Z',pearl if lit else V,2.7)
                        path('2 2L11 0L4 4H2Z',R if lit else M)
            with grp(0,-11,-35*op):
                path('-5 1L-4 -9L11 -11L15 -4L6 -6L4 1Z',pearl if lit else G,3)
            record(10,R if lit else M,W if lit else V)
def size_hint(scale,a):return scale*(.46+.54*abs(cos(radians(a))))
def rigarm(index,sign,target,body,lit,growth):
    x,y,a,op,scale=target
    upper=index==0
    x=sign*min(x,141-(20+21*op)*size_hint(scale,a))
    home=(sign*31+body[0],min(-18,body[1]+(-8 if upper else 39)))
    size=(.92 if upper else .81)*scale
    y=min(y,-size*(21+op*20*max(0,sin(radians(a))))-2)
    wrist=(x,y)
    elbow=(sign*min(127,max(45,abs(x)*.76+20)),min(-30,(home[1]+y)*.5+(27 if upper else -18)))
    if -y<56:elbow=(sign*min(130,abs(x)+32),y-(22 if not lit else 61))
    with grp(n=('upper-' if upper else 'lower-')+('right' if sign==1 else 'left')):
        rail(home,elbow,.88,lit);rail(elbow,wrist,1.06,lit)
        with grp(*elbow):record(13,scarlet if lit else M,gold if lit else V)
        palm(*wrist,a,op,lit,size,sign)
def rack(p,rig,head):
    appear,spin,drift,span,lit,up,low,slip,fall=rig
    x,y,lean,gaze,lead,near,far,close,fl,drop,h=p[:11]
    if appear<.19:
        with grp(*head,gaze*.19,n='radio-ring'):
            disc(ZE,fl,h,appear*2.4)
    growth=bound((appear-.08)/.92)
    if growth<.01:return
    origin=bound(head[0]*.37-6,-17,16),min(-81,head[1]*.72-59+drift)
    if fall>0:origin=(origin[0]*(1-fall),origin[1]*(1-fall)-36*fall)
    on=lit>.42
    with grp(*origin,0,span*(.47+.53*growth),(.48+.52*growth)*max(.15,1-fall*.85)*min(1,(-origin[1]-5)/150),n='vinyl-crown'):
        for i in range(6 if fall<=.51 else 0):
            a=spin+i*60+((i%3)-1)*slip*7
            with grp(a=a,n='plate-'+str(i)):
                with grp((i%2*2-1)*slip*5,-(6+slip*(4+i%3*7)),(i%2*2-1)*slip*7):
                    part(i,on,slip)
    if fall>.51:
        with grp(n='spent-plates'):
            for i in range(6):
                k=i-2.5
                with grp(k*44,-6-abs(k)*3-(1-fall)*(160-abs(k)*35),(i%2*2-1)*(6+(1-fall)*35),.68,.68):
                    path('-39 7L-32 -9L-17 -4L-12 -27L6 -9L26 -13L38 3Z',K,3.2)
                    path('-27 1L-11 -1L-10 -17L3 -6L23 -7L17 -1Z',V)
                    line('-21 1L4 -2L25 0',M,2)
    reveal=bound((growth-.21)/.66)
    if reveal>.32:
        with grp(*origin,0,reveal,reveal,n='mechanism'):
            with grp(-origin[0],-origin[1]):
                for idx,target in enumerate([up,low]):
                    for side in (-1,1):
                        rigarm(idx,side,target,origin,on,reveal)
def make(payload):
    p,rig=payload
    if rig[0]<=.0001:return paint(ZE,p)
    old.out=[]
    x,y,lean,gaze,lead,near,far,close,fl,drop,h=p[:11]
    twist,scaleY,nod,hunch,rag=p[11:] or (0,1,0,0,0)
    pelvis=x,-y
    chest=add(pelvis,v(lean-90,61*scaleY));neck=add(pelvis,v(lean-90,61*scaleY+27+nod))
    head=add(neck,v(lean,6))
    s1=add(chest,v(lean*.34-hunch,27*(.79-.52*twist)))
    s2=add(chest,v(180+lean*.36+hunch,27*(1-.78*twist)))
    flat=y<66 and lean<-38
    rack(p,rig,head)
    angle=max(-18,lean*.6)
    with grp(x,-y,angle,n='coat'):
        if rig[8]>.5 and not flat:
            with grp(0,y-12,-angle):path('-108 -2L-70 -12L-82 -16L-35 -11L26 -20L51 3L30 2L28 7L8 3Z',G,3)
        elif not flat and rig[8]<.5:
            with grp(s=.94 if x<-12 else 1,t=min(1,y/115)):
                if lean<-14:fl=max(33,fl)
                cloth(ZE,fl,drop,h)
        else:
            with grp(0,y-13,-angle):path('-83 2L-64 -5L-77 -10L-23 -8L35 -19L76 0L42 -4L52 5Z',ice,3)
    opened=bound((rig[0]-.25)*1.4)
    lit=rig[4]>.42
    if opened>.05 and rig[8]<.55:
        with grp(*chest,lean,opened,opened,n='split-mantle'):
            for j in (-1,1):
                with grp(s=j,t=1):
                    path('12 -2L38 -35L38 -18L62 -22L42 2L49 6L31 14Z',K,3.5)
                    path('17 -2L35 -26L34 -14L54 -18L32 0L44 -2L32 9Z',scarlet if lit else M)
                    path('19 3L44 -14L34 1L22 8Z',gold if lit else G)
    def span(root,arm):
        return root[0]+v(arm[0],44)[0]+v(arm[1],43.12)[0]+v(arm[2],31 if arm[3]!='fist' else 21)[0]
    if span(s1,far)>144:
        if rig[8]>.49:far=hand(67,-19,89)
        elif lean>40:far=F(56,-92,-56)
        else:far=F(39,-61,-32)
    limb(ZE,s1,far,False,drop)
    leg(ZE,(x+16,-y),lead,False);stepwear(ZE,lead,False)
    with grp(x,-y,n='belt'):waist(ZE)
    leg(ZE,(x-16,-y),near,True);stepwear(ZE,near,True)
    with grp(*pelvis,lean,(1-.28*twist)*(.8 if flat else 1),scaleY,n='jacket'):
        torso(ZE,drop,h)
        if opened>.1:
            with grp(2,-37,0,opened,opened):
                path('-15 -7L-4 -15L12 -10L15 3L2 16L-11 7Z',K,2.6)
                path('-10 -6L-4 -11L9 -6L4 1L-3 10Z',gold if lit else M)
                path('-12 8L12 -10L6 0L8 -1L-6 9Z',scarlet if lit else V)
    masked=bool(h and (lean < -20 or not lit) and rig[8]<.6)
    if span(s2,close)>145:close=F(67,-44,-19)
    if span(s2,close)<-146:
        close=hand(154,256,251) if lean<-10 else hand(151,208,224)
    if masked:limb(ZE,s2,close,True,drop)
    with grp(*head,gaze,1-.19*twist,1,n='head'):
        heads(ZE,h,drop,fl,rag)
        if opened>.15:
            path('-18 -16L-29 -23L-15 -20L-11 -27L-3 -21L22 -27L15 -21L6 -19L-3 -13L-9 -16L-14 -9Z',gold if lit else G,2.4)
            path('-15 -15L-6 -21L7 -21L-2 -15L-6 -18Z',R if lit else M)
            if lit and drop<.3:
                path('-11 10L26 -21L17 -6L20 -8L-5 15L2 6Z',scarlet,1.4)
                path('12 -8L21 -16L15 -8L7 -3Z',W)
    # Draw the folded back elbow in camera space for the 7.25 m street lock.
    if s2[0] < -38 and 135<close[0]<237 and close[1]>100:
        close=hand(close[0],264 if close[1]>=178 else 85,263 if close[1]>=178 else 58)
    if not masked:limb(ZE,s2,close,True,drop)
    a=''.join(old.out)
    under=re.sub(' id="[^"]+"','',a)
    under=re.sub('stroke="#[0-9a-f]+"','stroke="#ff887d"',under)
    under=re.sub('stroke-width="([0-9.]+)"',lambda m: 'stroke-width="'+str(round(float(m[1])+2.8,2))+'"',under)
    return '<g id="edge">'+under+'</g>'+a
def sketch(dst,poses,cols=4,w=376,h=405,zoom=.91):
    width=w*cols;height=h*ceil(len(poses)/cols)
    layout=f'<rect width="{width}" height="{height}" fill="#241d39"/>'
    for j,pose in enumerate(poses):
        a=w*(j%cols+.5);b=h*(j//cols+1)-21
        layout+=f'<path d="M{a-160} {b}h320" stroke="#916379" stroke-width="1"/><g transform="translate({a} {b})">{make(pose)}</g>'
    dst.write_bytes(resvg_py.svg_to_bytes(svg_string=svg(layout,width,height,0,0),zoom=zoom,skip_system_fonts=True))
