"""栖灯渡 · 各部件分层绘制。离线导出。"""
from ink import *
from trimmings import special, headdress, wardrobe, gesture
def add(a,x=0,y=0):return (a[0]+round(x),a[1]+round(y))
def mix(a,b,t):return tuple(round(u*(1-t)+v*t) for u,v in zip(a,b))
def vec(deg):return sin(radians(deg)),cos(radians(deg))
def turn(a):return (a+180)%360-180
def render(c,a,d,i,keep=False,test=False):
    q=Layers()
    L,B,O,P,D=q.l,q.box,q.oval,q.poly,q.dot
    r,t,u,b,f=pal[c];p=pose(c,a,i)
    boss=c=='Feng';kid=c=='XiaoMan';hero=c=='Hero';hat=c=='Black';lady=c=='Shen';yan=c=='Yan';kin=c=='Kin';lu=c=='Lu'
    k=1.13 if boss else .78 if kid else .94 if kin else 1
    yaw=views[d];twist=p['yaw'];beta=yaw+twist;time=p['time'];wave=p['wave'];sink=p['sink']*k
    face=round(abs(turn(beta+p['gaze']))/45);left=turn(beta+p['gaze'])<0
    back=abs(turn(beta))>=114
    def pt(m,h,s=0,ang=None):
        sn,cs=vec(yaw if ang==None else ang)
        return X+round((m*sn+s*cs)*k),Y-1-round(h*k)+round((m*cs-s*sn)*k*.49)
    def loc(s,dh=0):
        return (X+round(s),Y-round(dh))
    # pelvis, torso, head and trailing hair
    shift,lean,fall=p['shift'],p['lean'],p['fall']
    hip=pt(shift,16-p['sink'])
    neck=pt(shift+lean,28-p['sink']-fall)
    head=add(neck,vec(beta)[0]*(1 if fall<5 else 6),-9 if not kid else -8)
    if a=='Down' and i>=4:head=add(neck,5*vec(beta)[0],-max(1,11-fall))
    cX,cY=neck;hX,hY=hip;x,y=head
    width=10 if boss else 8 if yan or c in ('LuoYan','Guard') else 5 if kid or c=='Singer' else 6
    wide=width-(1 if face==2 else 0)
    angS,angC=vec(beta)
    flip=1 if (angS>=0) else -1
    zback=1 if abs(angS)<.28 else flip
    if left and face in (0,4):left=False
    # hand/foot artwork and attachment points
    hand=[]
    for j,(m,h,s) in enumerate(p['hands']):
        th=beta
        if p['blade'] and j==0:
            th=yaw+p['blade'][1]
            if d in ('S','N'):
                side=-1 if d=='S' else 1
                s=side*(9 if p['blade'][2]=='Sword' else 12)
                th=yaw+p['blade'][1]*.45
        if a.startswith(('Wind','Attack')):th=yaw+twist*.5
        if a in ('Dash','Turn','Jump'):th=beta
        if j==0 and (lady or lu) and a!='Oar':s=-10 if face!=2 else -6
        if j==0 and lady and a in ('Lamp','Hang') and face==1:s=8
        if lu and j==0 and face==1:s=-15
        if lu and j==0 and face==2:m+=3
        if j==0 and (lady or lu) and face==2:m+=5
        hand.append(pt(m,h,s,th))
    special(q,c,a,d,i,hand,p,neck,test)
    feet=[pt(m,h,-s if d in ('NE','N') and not p['step'] else s) for m,h,s in p['feet']]
    anchors={'head':head,'chest':mix(neck,hip,.38),'main':hand[0],'other':hand[1],'toeA':feet[0],'toeB':feet[1]}
    # scarf and hair tails
    if hero or kid or hat or boss or lady or yan:
        q.new('后发与巾尾')
        sx,sy=add(neck,-3*angS,-1)
        if hero or lady:
            hx,hy=x-round(4*angS),y-9
            dx=round((7+wave*1.15+sin(time)*2)*zback)
            dy=round((20 if lady else 15)-wave*.8+cos(time)*1.5)
            P(b[1],(hx,hy),(hx-dx*.52,hy+1),(hx-dx*.72,hy+5),(hx-dx,hy+dy),(hx-dx*.6,hy+dy-3),(hx-dx*.62,hy+dy+2),(hx-dx*.3,hy+6),(hx+2,hy+4))
            L(b[3],(hx,hy+1),(hx-dx*.5,hy+3),(hx-dx*.75,hy+dy-3),w=2)
            L(b[4],(hx-3,hy+1),(hx-dx*.5,hy+2))
            if lady:
                L(b[2],(x-5,y),(x-7,y+10),(x-10,y+18),w=5)
                L(b[3],(x-6,y),(x-8,y+14))
        if hero or kid or hat or boss or yan:
            color=veil if hero else ember
            length=(25 if hero else 15 if boss else 11 if hat else 9)+wave*1.3
            sy+=3 if yan else 0
            drop=(15 if hero else 9)-wave*1.8+2*cos(time)
            if a in ('Break','Hit'):drop=-4
            if a=='Down':drop=3
            def tail(n,offset,ch,sign=1):
                path=[]
                for j in range(8):
                    g=j/7; yy=sy+offset+g*ch+sin(time+g*6)*g*2.5+sin(g*pi)*3
                    path.append((sx-round((g*n)*zback*sign),min(Y-2,round(yy))))
                width=5 if hero else 3
                P(color[2],*path,*[add(v,0,max(1,width-(j//2))) for j,v in reversed(list(enumerate(path)))])
                L(color[3],*path,w=2 if hero else 1)
                L(color[4],*path[2:5]);L(color[4],*path[6:])
                if hero:
                    L(color[5],*path[2:4]);D(*add(path[6],0,1),sun[4])
            if hero:tail(length*.78,2,drop+7,-1 if face in (0,4) else 1)
            tail(length,0,drop)
            if a=='Ultimate' and 4<=i<=9:tail(length*.78,1,drop-10)
    if boss or hat or kin or lady or hero or c in ('Guard','QuYao','Singer','LuoYan'):
        q.new('后襟与披肩')
        cape=ember if boss else night if hat else moon if lady else sea if hero else jade
        reach=round((wave+1)*zback)
        a0=add(neck,-wide,-1);b0=add(neck,wide,0)
        edge=min(Y-2,hY+(11 if boss or lady else 7)-wave//3)
        w=width+4 if not boss else width+8
        P(cape[1],a0,b0,(hX+w-reach,edge-2),(hX+5-reach,edge),(hX-reach,edge-3),(hX-w-reach,edge-1),(hX-w+3-reach,edge-6))
        P(cape[2],a0,(hX-1,edge-5),(hX-w-reach,edge-1))
        L(cape[3],a0,(hX-w-reach+3,edge-4),(hX-w-reach,edge-1))
        if boss:
            L(sun[3],(hX-w-reach+1,edge-2),(hX-5-reach,edge-3))
            L(ember[4],(hX+8-reach,edge-3),(hX+w-reach,edge-3))
    # far planes first
    order=sorted(range(2),key=lambda n:feet[n][1]+round(p['feet'][n][1]*k))
    pant=moon if lu else bark if yan else night if hero or hat or boss else r
    for j in order:
        foot=feet[j]; sign=1 if p['feet'][j][2]>0 else -1
        if d in ('NE','N') and not p['step']:sign=-sign
        q.new('皂靴与绑腿'+str(j))
        A=add(hip,sign*3*vec(yaw)[1],-1)
        C=add(foot,0,-3)
        bent=2+sink*.55+min(6,p['feet'][j][1]*.7)
        K=add(mix(A,C,.54),bent*vec(yaw)[0]+sign*2*vec(yaw)[1],-1-bent*.25)
        w=4 if boss or yan else 3 if not kid else 2
        L(pant[1],A,K,C,w=2*w+1);O(*K,w,w,pant[2]);L(pant[3],add(A,-1),add(K,-1),w=w)
        L(pant[4],add(K,-1,-2),add(K,1,-1))
        L(hair[1],K,C,w=4 if not boss else 6)
        band=silk if c in ('Yan','XiaoMan','Lu') else jade if kin else moon if hero or lady else night
        for g in (.15,.43,.7):
            el=mix(K,C,g)
            L(band[3],add(el,-2),add(el,1,-1));D(*add(el,-1),band[4])
        toe=add(foot,round(2*vec(yaw)[0]),0)
        B(foot[0]-2,foot[1]-3,5,4,hair[1]);B(toe[0]-2,toe[1]-2,6,3,hair[1])
        L(silk[3] if not hat else night[3],add(toe,-2),add(toe,3));D(*add(toe,2,-2),silver[4])
    def prop(j):
        U,V=hand[j];sf=1 if U>=X else -1
        if lady and j==0 and a=='Lamp':
            q.new('招魂灯')
            off=round(sin(time)*2)
            lx=U+off+sf*2;ly=V+8
            anchors['lamp']=(lx,ly)
            L(sun[2],(U,V),(lx,ly-4))
            O(lx,ly,4,5,rouge);O(lx,ly,3,4,ember[4]);O(lx,ly,2,4,sun[4])
            B(lx-1,ly-3,2,7,sun[5]);B(lx-3,ly-5,7,2,silk[1]);B(lx-3,ly+4,7,1,silk[1])
            L(sun[4],(lx-2,ly-5),(lx+1,ly-5));B(lx,ly+5,1,3,red);D(lx,ly+8,sun[4])
        if lu and j==0:
            q.new('橹')
            z=0 if a!='Oar' else [0,-12,-3,44,59,42,20,0][i]
            ang=radians((13+z)*sf)
            def o(dist,s=0):return (U+round(sin(ang)*dist+s*cos(ang)),V+round(cos(ang)*dist-s*sin(ang)))
            L(bark[2],o(-17),o(20),w=3);L(silk[3],o(-17,-1),o(19,-1))
            P(silk[2],o(8),o(12,-3),o(21,-2),o(22,2),o(12,2));L(silk[4],o(10,-1),o(21,-2))
            for z in range(3):L(linen[4],o(5+z,-1),o(5+z,1))
            anchors['oar']=o(21)
        if kin and j==1 and a!='Reunion':
            q.new('寻人帖');B(U-4,V-6,9,10,linen[3]);B(U-3,V-6,7,9,pearl)
            B(U-1,V-5,2,3,tea[2]);B(U-2,V-2,4,2,jade[2]);B(U+2,V,2,2,rouge)
    def arm(j):
        sign=2*j-1
        A=add(neck,sign*(wide+1)*angC,2-sign*angS*2)
        Z=hand[j]
        elbow=add(mix(A,Z,.52),sign*2*angC-2*angS,3 if Z[1]<A[1]+4 else 2)
        w=(5 if boss else 4 if not kid else 3)
        sleeve=f if lu or yan else r
        band=linen if yan or lu else sun if boss else silk if kin else t
        q.new('云袖'+str(j))
        L(sleeve[1],A,elbow,Z,w=w*2-1);O(*A,w,w,sleeve[2]);O(*elbow,w-1,w,sleeve[2])
        L(sleeve[3],add(A,0,-1),elbow,w=w+1)
        L(sleeve[4],add(A,-2,-2),add(A,1,-3),add(mix(A,elbow,.51),-1,-2),w=2)
        if hero or lady or kin or kid or boss or c in ('QuYao','Singer','LuoYan'):
            P(sleeve[2],add(A,-2),add(elbow,-w,-1),add(elbow,-w+1,w+2),add(elbow,2,w+1),add(Z,0,1),elbow)
            L(sleeve[3],add(elbow,-w+1,1),add(elbow,-1,w-1),add(elbow,2,w-1))
        if boss or hat or c=='Guard':
            O(*A,w+1,w-1,night[2]);L(sun[3] if boss else night[4],add(A,-w),add(A,-1,-3),add(A,w,-1),w=2)
            D(*add(A,-1,-3),white)
        G=mix(elbow,Z,.55)
        L(band[2],mix(elbow,Z,.2),Z,w=w+1);O(*G,max(2,w-2),2,band[3])
        L(band[4],add(G,-2),add(G,1,-2));D(*add(G,-1,-1),band[5])
        if j==0 and p['blade']:blade(Z)
        if (lady or lu or kin):prop(j)
        q.new('指掌'+str(j),ink if boss or yan or p['blade'] else f[0])
        U,V=Z
        palm=hat and a not in ('Attack','Wind')
        h=night if palm else f
        O(U,V,3 if boss or yan else 2,3 if boss else 2,h[2]);B(U-1,V-1,3,3,h[3]);B(U-1,V-1,2,1,h[5]);D(U+1,V,h[4])
        if boss and a.startswith(('Wind','Attack','Final')) or kid and a=='Gather' and 2<=i<=6:
            for index in range(3):
                L(h[4],(U+index*2-2,V),(U+index*3-3,V-4+abs(index-1)))
            L(sun[3],(U-2,V+2),(U+2,V+2))
        if yan:B(U-2,V+1,5,2,linen[4]);D(U+1,V+2,linen[2])
    def blade(Z):
        ang,tw,kind=p['blade'];heavy=kind=='Saber'
        q.new('横澜' if heavy else '追月')
        if d in ('S','N'):
            tw=tw*.58+(-28 if heavy else -16)*(1 if d=='S' else -1)
        direction=vec(yaw+tw)
        up=sin(radians(ang));away=cos(radians(ang))
        dx=direction[0]*away;dy=-up+direction[1]*away*.51
        length=max(.01,(dx**2+dy**2)**.5)
        if length<.48:dx+=.32*(1 if dx>=0 else -1);length=(dx**2+dy**2)**.5
        if dy>0:dy=min(dy,(Y+16-Z[1])/29)
        def bn(l,s=0):return add(Z,l*dx-dy/length*s,l*dy+dx/length*s)
        L(wine,bn(-6),bn(4),w=3);L(sun[3],bn(-6),bn(3))
        O(*bn(-6),1,1,sun[4])
        if heavy:
            P(moon[2],bn(3,-2),bn(19,-3),bn(26,-5),bn(29,-7),bn(27,-1),bn(21,2),bn(3,2))
            P(silver[3],bn(4,-1),bn(22,-1),bn(29,-7),bn(26,-1),bn(20,2),bn(4,2))
            L(white,bn(4,2),bn(20,2),bn(26,-1),bn(29,-7),w=2)
            L(sun[4],bn(5,-1),bn(19,-2))
            O(*bn(3),3,3,sun[2]);L(sun[5],bn(3,3),bn(3,-3))
            tip=bn(29,-7)
        else:
            P(moon[2],bn(3,-1),bn(23,-1),bn(29),bn(24,1),bn(3,1));L(glint,bn(3),bn(28))
            L(white,bn(3,1),bn(23,1),bn(29));L(sun[3],bn(3,-4),bn(3,4),w=2);D(*bn(3,3),sun[5])
            tip=bn(29)
        anchors['tip']=tip
    # arm depth follows facing, then sort forward action separately
    if 'pole' in p or 'short' in p or 'turn' in p or a in ('FinalWind','FinalAttack','Reunion','Sing','Learn','Deliver','Receive','Teach'):
        gesture(q,c,a,d,i,hand,neck,p,anchors,back,test,under=True)
    rear=1 if angS>=0 else 0
    if face in (0,4):rear=1
    front=[1-rear]
    if face==0 or (face==1 and a in ('Gather','Lamp','Oar','Attack','Talk','Seek')):front=[1,0]
    if back and a in ('Gather','Attack','Lamp','Oar'):front=[]
    if kin and face<2:front=[1,0]
    if p['blade'] and face<3 and 0 not in front:front.append(0)
    if 'pole' in p or 'short' in p or 'turn' in p or a in ('FinalWind','FinalAttack','Reunion','Sing','Learn','Deliver','Receive','Teach'):
        front=[1,0] if not back else []
    for j in [1,0]:
        if j not in front:arm(j)
    q.new('交领与下裳')
    hem=min(Y-2,hY+(11 if lady or c in ('QuYao','Singer') else 9 if kin or c=='LuoYan' else 4 if lu or yan or kid or c=='Courier' else 7)-round(wave*.25))
    ex=hX-round(wave*angS*.48);ew=width+(4 if lady or hero or boss else 2)
    if a in ('Break','Down'):hem=min(hem,Y-1)
    P(r[2],(hX-width,hY-3),(hX+width,hY-3),(ex+ew,hem-2),(ex+1,hem),(ex-ew,hem-1))
    P(r[3],(hX-3,hY-2),(hX+4,hY-2),(ex+5,hem-2),(ex-6,hem-1))
    P(r[1],(hX+1,hY+1),(ex+3,hem-1),(ex+5,hem-2))
    L(r[4],(ex-ew+1,hem-2),(ex,hem-1),(ex+ew-1,hem-3))
    if hero or lady or c in ('QuYao','Singer','Guard','LuoYan'):
        L(t[4],(hX-1,hY+1),(ex-4,hem-2));D(ex-5,hem-3,t[5])
    P(r[2],(cX-wide-1,cY),(cX-3,cY-3),(cX+wide,cY),(hX+width-1,hY),(hX-width+1,hY))
    P(r[3],(cX-wide+1,cY),(cX+wide-2,cY),(hX+2,hY),(hX-width+2,hY))
    L(r[4],(cX-wide,cY+2),(cX-3,cY),(cX+1,cY+1),w=2)
    cen=round(cX+angS*2)
    if not back:
        P(f[2] if lu or yan else t[1],(cen-5,cY-1),(cen+4,cY-1),(hX+1,hY-3))
        P(f[3] if lu or yan else linen[5],(cen-2,cY),(cen+3,cY),(cen+1,cY+5))
        L(r[1],(cen-4,cY+1),(hX+2,hY-5))
        L(t[3] if not hero else moon[2],(cen+5,cY),(hX-3,hY-2),w=3)
        L(t[5] if not hat else night[4],(cen+4,cY+1),(hX-4,hY-2))
        if lu or yan:L(f[1],(cen,cY+4),(cen,cY+7))
    else:
        L(r[1],(cX,cY),(hX,hY));L(r[4],(cX-wide+1,cY+3),(cX-1,cY+6),(cX+5,cY+4))
    B(hX-width+1,hY-3,width*2,4,hair[1]);L(u[3],(hX-width,hY-2),(hX+width,hY-3),w=2)
    bx=hX+round(angS*3);B(bx-1,hY-3,3,3,sun[3]);D(bx,hY-2,sun[5])
    if not back and (hero or kid or lady or yan):
        L(u[2],(bx-1,hY-1),(bx-4,hY+4),(bx-3,hY+6),w=2)
        L(u[4],(bx-1,hY),(bx-3,hY+4));D(bx-3,hY+6,sun[4])
    if hero or hat or boss or kid or kin or lady or c in ('LuoYan','Guard','Courier','QuYao'):
        tr=veil if hero else t
        P(tr[2],(cX-wide-1,cY-1),(cX,cY-4),(cX+wide+1,cY-1),(cX+wide,cY+3),(cX+1,cY+6),(cX-wide,cY+3))
        L(tr[3],(cX-wide,cY),(cX-4,cY+2),(cX+1,cY+4),(cX+wide,cY+1),w=3)
        L(tr[4],(cX-wide,cY+1),(cX-1,cY+4),(cX+wide-1,cY+2))
        L(tr[5],(cX-wide+1,cY+1),(cX-2,cY+3))
        if hero or lady or boss or kid:
            B(cX-5,cY+2,3,3,sun[2]);D(cX-4,cY+3,sun[5])
    wardrobe(q,c,a,d,i,neck,hip,back,p)
    if hero and not ('pole' in p or 'short' in p):
        q.new('佩鞘')
        J=(hX-2,hY-2);K=add(J,-(13+wave//2)*zback,7+int(cos(time)))
        L(moon[1],J,K,w=3);L(moon[3],add(J,0,-1),add(K,0,-1));O(*K,1,1,sun[3])
        if not p['blade']:
            E=add(J,8*zback,-4);L(wine,J,E,w=2);O(*E,1,1,sun[4])
        L(sun[3],add(J,-1,-2),add(J,1,2),w=2)
    if kid or kin:
        q.new('随身包')
        U,V=add(hip,-6,-2)
        L(silk[2],(U,V),(cX+4,cY+2),w=2);L(sun[4],(U,V),(cX+4,cY+2))
        if kid:
            O(U,V+1,3,3,bark[4]);O(U,V-3,2,2,bark[3]);B(U-2,V-1,5,1,red);D(U-1,V,sun[5])
        else:
            O(U,V-2,4,6,moon[2]);L(moon[4],(U-4,V-3),(U,V),(U+4,V-4))
    def drawhead():
        q.head(c,x,y,face,p)
        headdress(q,c,x,y,face,p)
        if left:
            name,o,col=q.parts[-1]
            o=ImageChops.offset(o.transpose(Image.Transpose.FLIP_LEFT_RIGHT),2*x-W+1,0)
            q.parts[-1]=(name,o,col)
    if back or a in ('WindStep','WaterStep','Wait','Idle','Walk','Run','Jump','Turn','Dash','Hit','Talk','Down','Break','Seek'):
        for j in front:arm(j)
        drawhead()
    else:
        drawhead()
        for j in front:arm(j)
    gesture(q,c,a,d,i,hand,neck,p,anchors,back,test)
    img,layers=q.composite(keep)
    return img,layers,{n:[int(x-X),int(Y-y)] for n,(x,y) in anchors.items()}
