from city_faces import *
def gear(k,typ,near,drop):
    if k in (HK,AN) and not near:
        if typ not in ('cast','empty'):
            with grp(s=1.16 if k==AN else 1):
                path('4 -8H27L35 1L16 7H4Z',tin,3.2)
                path('4 -8H28L33 -3H12Z',ice)
                if k==AN:
                    path('27 -3Q52 -14 40 -37L37 -30L33 -46L56 -39L50 -36Q69 0 38 20L42 25L21 29L25 14Z',ice,4)
                    path('32 18Q53 7 51 -19L57 -7L53 7L39 19L40 22Z',blue)
                    path('27 -17L34 -22L39 14L27 18Z',sun,3)
                    path('28 9L35 7L42 10L26 13Z',K)
                else:
                    path('24 4C55 5 59 -40 28 -36L22 -39L13 -20L31 -24L26 -28C42 -32 43 -6 23 -7Z',ice,3.7)
                    path('40 -32L49 -25L47 -13L37 -3L28 1L26 -4Q51 -10 40 -32Z',blue)
            el(12,-1,9,sun,3);el(12,-1,4,K)
        else:
            path('7 -5L21 -8L26 -6L26 6L20 9L7 6Z',Y,3)
            el(24,0,4,K,1,7)
    if k==CT and not near:
        path('1 2L9 -11L42 -15L38 -10L66 -16L41 -1L23 3L13 14Z',ice,3.2)
        path('16 0L44 -9L40 -6L56 -12L39 -4L30 -1L9 5Z',mag)
        path('3 -16L16 -17L13 18L6 15Z',plum,3)
    if k==TW and typ in ('wave','cut','amp'):
        with grp(5,0,0,1 if typ!='amp' else .74):
            path('6 0L17 -28L44 -26L34 -21L52 -18L39 -8L51 -6L31 13L31 6L13 11Z',ice,3.7)
            path('11 3L21 -23L37 -23L29 -17L46 -16L34 -7L45 -5L30 8L27 0Z',vi if near else mag)
            line('11 6L28 -21 M14 7L37 -14 M15 7L39 -5',K,2.8)
    glove('fist' if typ in ('cast','empty','wave','cut','amp') or (k in (HK,AN,CT)and not near) else typ,near)
def limb(k,shoulder,pose,near,drop):
    angle,bend,ha,typ=pose
    length=form[k][4]
    e=add(shoulder,v(angle,length));p=add(e,v(bend,length*.98))
    shade,bright,light={HK:(rust,sun,T),CT:(navy,deep,pink),AN:(B,D,R),TW:(deep,vi if near else mag,lilac if near else pink),ZE:(V,G,ice)}[k]
    width={HK:1.1,CT:.72,AN:1.42,TW:.91,ZE:1.03}[k]
    with grp(n='near-arm' if near else 'lead-arm'):
        with grp(*shoulder,angle,length/35,width):
            path('-10 -5L-3 -16L9 -17L18 -12L25 -14L37 -10L42 -2L38 11L27 10L22 15L6 12L-9 7Z',bright if near else shade,4)
            path('-7 3L5 6L14 3L10 8L25 2L22 9L34 4L36 8L26 9L21 13L0 9Z',shade if near else K)
            path('-8 -4L-2 -13L10 -14L15 -9L5 -10L-1 -6L-2 -8Z',light)
            if k==ZE:
                path('-8 -2L5 -16L19 -9L15 -5L37 -12L31 4L27 2L23 11L4 7L11 2L-12 5Z',ice,2.6)
                bars(4,3,-42,K)
            if k==AN:
                path('-6 10L-8 -14L6 -18L10 -4L14 9L4 15Z',Y,2.8)
                bars(2,-11,80,K)
            if k in (HK,CT,TW):
                path('12 -14L20 -10L21 12L14 14Z',W if k!=CT else mag,2)
                dots(-4,-6,K,.75)
        with grp(*e,bend,length*.98/36,width):
            path('-6 -9L5 -13L19 -9L33 -13L40 -7L37 9L23 12L9 9L-8 7Z',navy if near else S,3.7)
            path('1 -9L10 -9L20 -3L10 -3L11 1L-4 -3Z',tin if near else M)
            path('22 -11L36 -14L37 11L25 12Z',R if k!=TW else pink,2.7)
            if k in (AN,HK):
                path('-9 14L-13 -10L0 -19L21 -17L28 -9L26 10L17 17Z',tin,3.5)
                path('0 -16L18 -14L22 -11H-2L-11 -5Z',G)
                with grp(5,-1):record(14 if k==AN else 12,Y if near else R,W if near else G)
                if k==AN:bars(23,-9,79,Y)
            if k==TW:
                with grp(13,0):record(14,mag if near else vi,ice)
            if k==CT:
                path('0 -9L23 -12L21 10L11 7L-3 16Z',ice,2.5)
                bars(6,-4,-7,mag)
            if k==ZE:
                path('-6 -13L27 -9L31 5L21 16L-8 21L-4 4L-11 9Z',ice,3.4)
                path('-6 16L12 3L24 6L-1 15Z',G)
                bars(6,-6,7,K)
        with grp(*p,ha,.94*min(1.16,width+.15),.94*min(1.16,width+.15),n='grip-near' if near else 'grip-far'):
            gear(k,typ,near,drop)
    return p
def stepwear(k,foot,near):
    with grp(foot[0],foot[1]-12.8*form[k][-1],foot[2],form[k][-1],n='shoe-near' if near else 'shoe-far'):
        if k==AN:
            path('-18 -8L-19 -18L5 -17L12 -9L7 -3Z',navy,3)
            path('-15 -13L7 -11L8 -7L-16 -8Z',sun)
            path('-17 6H30V12H23L18 9L16 12H-3L-7 9L-8 12H-17Z',K,1.5)
            bars(-12,6,0,Y)
        if k==HK:
            path('-17 -13L1 -17L8 -11L-13 -5Z',rust,2.5)
            bars(-11,-12,-12,Y)
        if k==CT:
            path('-17 -7L-20 -25L5 -17L8 -6L0 0Z',ice,2.7)
            path('-14 -15L5 -10L-3 -6Z M-8 8L30 5L25 10Z',mag)
        if k==TW:
            path('-16 -12L-8 -23L11 -19L3 -7L-5 -1Z',vi if near else mag,2.7)
            path('0 -8L17 -4L22 3L5 0Z',ice if near else lilac)
            path('-12 7H25L19 10H-9Z',mag if near else vi)
        if k==ZE:
            path('-13 -17L8 -10L11 -6L28 0L29 4L7 2L-12 4Z',ice,2.8)
            path('-13 -6L3 -3L-6 1Z M3 2L10 -4L21 0L12 0Z',K)
def paint(k,p,edge=True):
    if k in roles:return old.ink(k,p,rim=edge)
    old.out=[]
    x,y,lean,tilt,lead,near,far,close,fl,drop,h=p[:11]
    twist,scaleY,nod,hunch,rag=(p[11:] or (0,1,0,0,0))
    level,b,height,half,*_=form[k]
    pelvis=x,-y
    chest=add(pelvis,v(lean-90,height*scaleY))
    neck=add(pelvis,v(lean-90,height*scaleY+{HK:19,CT:22,AN:24,TW:23,ZE:27}[k]+nod))
    head=add(neck,v(lean,6))
    s1=add(chest,v(lean*.34-hunch,half*(.79-.52*twist)))
    s2=add(chest,v(180+lean*.36+hunch,half*(1-.78*twist)))
    flat=(y<66 and lean<-38)
    if flat and k==CT: fl=fl*.3+max(0,-tilt-8)/.7
    with grp(*head,tilt*.19,n='head-back'):
        if flat and k==ZE:
            with grp(3,-16,0,.85,.61):disc(k,fl,h,drop)
        else:disc(k,fl,h,drop)
    angle=lean*.6
    if k==ZE and lean<0:angle=max(-18,angle)
    with grp(x,-y,angle,n='coat'):
        if not flat:
            with grp(t=min(1,y/115 if k==ZE else y/92)):
                if k==ZE and lean<-14:fl=max(33,fl)
                cloth(k,fl,drop,h)
        elif k in boss:
            with grp(0,y-13,-angle):
                path('-83 2L-64 -5L-77 -10L-23 -8L35 -19L76 0L42 -4L52 5Z',ice if k==ZE else D,3)
    limb(k,s1,far,False,drop)
    leg(k,(x+b,-y),lead,False);stepwear(k,lead,False)
    with grp(x,-y,n='belt'):waist(k)
    leg(k,(x-b,-y),near,True);stepwear(k,near,True)
    with grp(x,-y,lean,(1-.28*twist)*(.8 if flat else 1),scaleY,n='jacket'):torso(k,drop,h)
    with grp(*head,tilt,1-.19*twist,1,n='head'):heads(k,h,drop,fl,rag)
    limb(k,s2,close,True,drop)
    a=''.join(old.out)
    under=re.sub(' id="[^"]+"','',a)
    under=re.sub('stroke="#[0-9a-f]+"','stroke="#ff887d"',under)
    under=re.sub('stroke-width="([0-9.]+)"',lambda m: 'stroke-width="'+str(round(float(m[1])+2.8,2))+'"',under)
    return '<g id="edge">'+under+'</g>'+a if edge else a
def sketch(dst,poses,columns=5,zoom=1.1,w=270,h=304,edge=True):
    import resvg_py
    width=w*columns
    height=h*ceil(len(poses)/columns)
    pic=f'<rect width="{width}" height="{height}" fill="#231d37"/>'
    for i,(k,p) in enumerate(poses):
        x=w*(i%columns+.47);y=h*(i//columns+1)-22
        pic+=f'<path d="M{x-86} {y}h186" stroke="#804459" stroke-width="1"/><g transform="translate({x} {y})">{paint(k,p,edge)}</g>'
    dst.write_bytes(resvg_py.svg_to_bytes(svg_string=svg(pic,width,height,0,0),zoom=zoom,skip_system_fonts=True))

