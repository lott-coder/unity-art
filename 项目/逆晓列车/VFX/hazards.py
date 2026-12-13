from brushes import *
def signal(name,title,note,view,active=.34,stage=False):
    return Fx('Stage' if stage else 'Enemies',name,title,note,
        [('Tell',1.2 if stage else .65),('Lock',.35 if stage else .26),('Active',active)],view,.51)
def phases(m,tell,lock,active,**tracks):
    for i,(state,a) in enumerate(zip(('Tell','Lock','Active'),(tell,lock,active))):
        m.anim(state,a=a,**{k:u[i] for k,u in tracks.items()})
def border(m,pl,x,y,u,z,w,c,base=True):
    if base:m.line(pl,x,y,u,z,w*1.98,B,.92)
    m.line(pl,x,y,u,z,w*1.5,c,.44,0)
    m.line(pl,x,y,u,z,w,c,.99)
    m.line(pl,x,y,u,z,w*.36,I if c==G else 'FFDEED',.95)
def icon(parry):
    f=signal('Parryable' if parry else 'Danger','金菱 · 可弹' if parry else '洋红交叉 · 不可弹','敌方头顶挂点，XY 面朝镜头',[0,0,0,.68,0,0])
    c=G if parry else P
    m=f.layer('Glyph',15)
    if parry:
        for j in [-1,1]:
            for k in [-1,1]:
                border(m,xy,0,k*.32,j*.264,0,.074,c)
                m.line(xy,0,k*.237,j*.18,0,.021,c)
        m.facet(v(),Y,X,.31,.126,[O,G,I,G])
        m.facet(v(),Y,X,.163,.036,I)
    else:
        for j in [-1,1]:
            border(m,xy,-.235,.26,.235,-.26,.114,c) if j==1 else border(m,xy,-.235,-.26,.235,.26,.114,c)
            for k in [-1,1]:
                m.facet(v(j*.228,k*.245),unit(j*X+k*Y),unit(k*X-j*Y),.229,.103,[V,P,'FFD8EB',P])
        m.facet(v(),Y,X,.119,.107,I)
    phases(m,[0,.69,.38,1,1,1],1,[0,1,.64,.89,1,.61],s=([0,.76,.17,1,1,.92],[0,.92,.7,1,1,1.03],[0,1.03,.2,1.13,1,.87]))
    n=f.layer('Close',14)
    for i in range(4):
        a=(pi/4 if not parry else 0)+i*pi*.5
        d=v(cos(a),sin(a));b=v(-sin(a),cos(a))
        n.facet(d*.409,d,b,.165,.086,[I,c,c,B],[1,1,.77,.96])
        for j in [-1,1]:
            n.bar(d*.409,d*.321+b*.104*j,unit(j*b+d),.041,c)
    phases(n,[0,.53,1,1],1,[0,1,1,0],s=([0,1.48,1,1.07],[0,1.07,1,.85],[0,.85,1,1.32]))
    m=f.layer('Latch',13)
    for j in [-1,1]:
        for i in [0,.07]:
            m.line(xy,j*(.49+i),0,j*(.32+i),0,.036,c)
        m.facet(Y*j*.397,Y,X,.123,.061,I if parry else 'FFCADA')
    phases(m,0,[0,.21,.24,1,1,1],.59)
def base_layers(f):
    m=f.layer('Perimeter',-6)
    n=f.layer('Hatch',-8)
    l=f.layer('LockStops',-5)
    a=f.layer('Wavefront',-4)
    phases(m,[0,.49,.15,.91,1,1],1,.92)
    phases(n,[0,.21,.24,.61,1,.83],1,.86)
    phases(l,0,[0,.46,.22,1,1,1],.79)
    return m,n,l,a
def hatch(n,x0,x1,z0,z1,d,c,width,count,alpha=.22):
    n.face([xz(x0,z0),xz(x1,z0),xz(x1,z1),xz(x0,z1)],c,alpha)
    for i in range(count):
        z=lerp(z0,z1,(i+.5)/count)
        n.face([xz(x0,z-d),xz(x0,z-d+width),xz(x1,z+d+width),xz(x1,z+d)],c,.25)
def arrow(m,x,z,w,h,c,alpha=1):
    for j in [-1,1]:
        m.face([xz(x+j*w,z-h),xz(x,z),xz(x,z-h*.47),xz(x+j*w*.81,z-h*1.08)],[c,I,c,c],[alpha*.51,alpha,alpha,alpha*.41])
def runway(sonic):
    f=signal('Raven' if sonic else 'Dash','信鸦 · 音波' if sonic else '直冲 · 矢道','近端中点，根 X=全宽，Z=长度',[0,.2,6.5 if sonic else 4,4.51 if sonic else 3.21,42,48],.25 if sonic else .48)
    m,n,l,a=base_layers(f)
    hatch(n,-.49,.49,0,1,.011,G,.012,11,.159)
    for j in [-1,1]:
        border(m,xz,j*.484,0,j*.484,1,.043,G)
        m.face([xz(j*.47,0),xz(j*.47,1),xz(j*.384,1),xz(j*.384,0)],O,.29)
        for i in range(11):
            z=.025+i*.091
            l.face([xz(j*.45,z-.013),xz(j*.45,z+.011),xz(j*.318,z+.027),xz(j*.318,z+.009)],I,.91)
        for z in [.016,.975]:
            l.face([xz(j*.46,z-.01),xz(j*.46,z+.011),xz(j*.18,z+.011),xz(j*.18,z-.01)],G,.91)
    for i in range(5):
        z=.138+.191*i
        if not sonic:arrow(m,0,z,.24,.069,G,.94)
        else:
            pl=plane(X,.123*Z,v(0,0,z))
            for t in [0,.12,.24]:
                m.arc(pl,.34-t,.29,pi-.29,.054,G,.93)
    if sonic:
        for sign in [-1,1]:
            pl=plane(X,Z*(1.44/13)*sign,Z*(1 if sign>0 else 0))
            m.arc(pl,.484,0,pi,.042,G,1)
            n.arc(pl,.242,0,pi,.48,G,.17,7)
    else:
        # Local origin is at each cap. The nominal dash is eight metres long by two wide.
        # A caller can override local Z for short stops, without changing the body of the runway.
        for sign in [-1,1]:
            cap=f.layer('NearCap' if sign<0 else 'FarCap',-7)
            pl=plane(X,Z*.25*sign)
            cap.arc(pl,.245,0,pi,.49,G,.163,7)
            cap.arc(pl,.484,0,pi,.057,B,.98)
            cap.arc(pl,.484,0,pi,.033,G,1)
            cap.arc(pl,.414,.12,pi-.12,.024,I,.9)
            phases(cap,[0,.49,.15,.91,1,1],1,.73,z=(0,0,0) if sign<0 else (1,1,1))
    for z in [0,1]:
        m.face([xz(-.48,z-.004),xz(-.48,z+.004),xz(.48,z+.004),xz(.48,z-.004)],G)
    if sonic:
        for i in [0,.239,.457]:
            pl=plane(X,Y,v(0,1,0))
            a.arc(pl,.47-i*.49,0,2*pi,.103,k=2,shape=lambda t:.53+.47*sin(t*2*pi)**2)
            a.arc(pl,.44-i*.49,0,2*pi,.034,I)
        for j in [-1,1]:
            a.facet(v(.23*j,1,-.08),Z,X,.175,.068,[O,G,I,G],[0,.89,1,.72])
    else:
        for h in [-1,1]:
            a.face([v(.46*h,0,-.13),v(.43*h,.4,-.063),v(.43*h,.1,0),v(.46*h,0,0)],[O,G,I,G],[0,.78,1,.89])
        arrow(a,0,.025,.47,.059,I)
    a.face([xz(-.47,-.04),xz(.47,-.04),xz(.47,.014),xz(-.47,.014)],G,[0,0,.86,.86])
    phases(a,0,0,1,z=(0,0,[0,0,1,1]))
def radial(kind):
    fan=kind=='Fan';ring=kind=='Ring'
    title={'Fan':'近身 · 扇区','Ring':'压地 · 扩张环','Landing':'落点 · 冲击斑'}[kind]
    f=signal(kind,title,'+Z 张角 120°，XZ 同缩放为半径' if fan else '圆心，XZ 同缩放为半径',[0,.04,.46 if fan else 0,.669 if fan else .95,49,0],.62 if ring else .23)
    m,n,l,a=base_layers(f)
    c=G if fan else P; light=I if fan else 'FFE1F2'
    start=pi/6 if fan else 0;end=5*pi/6 if fan else 2*pi
    N=9 if fan else 24
    if fan:
        for t in [start,end]:border(m,xz,0,0,cos(t),sin(t),.027,c)
    for w,col,alpha in [(.079,B,.92),(.045,c,1),(.013,light,.91)]:
        m.arc(xz,.981,start,end,w,col,alpha)
    m.arc(xz,.89,start,end,.119,c,.52,6)
    if not ring:n.arc(xz,.475,start,end,.948,c,.176,7)
    for i in range(N):
        t=lerp(start,end,(i+.5)/N)
        d=v(cos(t),0,sin(t));b=v(-sin(t),0,cos(t))
        length=.147 if i%3==0 else .084
        l.facet(d*(.955-length*.51),d,b,length,.064,[light,c,light,c])
        n.arc(xz,.73,t-.077,t+.077,.019,c,.78)
        if i%3==0:
            n.facet(d*.639,d,b,.129,.044,[c,light,c,c],[.31,1,1,.5])
            if not ring:n.facet(d*.442,d,b,.51,.035,[c,c,light,c],[0,.36,.81,.39])
    if not fan and not ring:
        for j in [-1,1]:border(m,xz,-.105,.105*j,.105,-.105*j,.047,c)
        m.arc(xz,.267,0,2*pi,.024,c)
    if ring:
        for entry in (m,n,l):
            for ch in entry.val['curves']:
                if ch['key']=='a' and ch['clip']=='Active':
                    ch['data']=[0,.69,.2,.29,.81,.25,1,.18]
        # Inner and outer reach from EnemyZone. Avoid flexing the ribbon width with the radius.
        for j,name in [(-1,'TrailingEdge'),(1,'LeadingEdge')]:
            layer=f.layer(name,-3)
            layer.arc(xz,1,0,pi*2,.091,P,.91,0)
            layer.arc(xz,1,0,pi*2,.039,P,1)
            layer.arc(xz,1,0,pi*2,.014,light,1)
            move=[0,.089,1,1.089] if j==1 else [0,.001,.089,.001,1,.911]
            phases(layer,0,0,1,s=(.01,.01,move))
        a.arc(xz,1,0,pi*2,.175,P,.72,0)
        a.arc(xz,1,0,pi*2,.047,P,.91)
        for i in range(16):
            ang=2*pi*i/16;b=v(cos(ang),0,sin(ang))
            a.facet(b,b,v(-sin(ang),0,cos(ang)),.132,.049,[V,P,I,P])
        phases(a,0,0,1,s=(.01,.01,[0,.001,1,1]))
    else:
        a.arc(xz,.90,start,end,.161,k=2 if fan else 3,shape=lambda t:.4+.6*lobe(t))
        a.arc(xz,.834,start,end,.032,light)
        for i in range(N):
            t=lerp(start,end,(i+.5)/N)
            d=v(cos(t),0,sin(t));b=v(-sin(t),0,cos(t))
            a.facet(d*.815+Y*.15,unit(Y+.39*d),b,.32,.037,[c,c,light,c],[.11,.72,.94,.72])
        phases(a,0,0,[0,.86,.52,1,1,.54],s=(1,1,[0,.18,.71,1,1,1.02]))
def lanes(seal):
    f=signal('RailSeal' if seal else 'WindLanes','封轨 · 双侧禁区' if seal else '风眼 · 三风道','X 保持 1，Z=30，近端中点。两侧禁区内沿 ±2.7 m' if seal else 'X 保持 1，Z=30，中心距 5 m，各宽 2.24 m',[0,.12,15,12.4 if seal else 11.7,43,0],2.46 if seal else .58)
    m,n,l,a=base_layers(f)
    for x0,x1 in ([(-13,-2.7),(2.7,13)] if seal else [(i-1.12,i+1.12) for i in [-5,0,5]]):
        x=(x0+x1)*.5
        hatch(n,x0,x1,0,1,.015,P,.019 if seal else .011,12 if seal else 15,.243)
        for j,e in [(-1,x0),(1,x1)]:
            border(m,xz,e-j*.048,0,e-j*.048,1,.147,P)
            adj=e-j*.269
            m.line(xz,adj,0,adj,1,.051,'FFC8E1',.81)
            for i in range(13):
                z=.024+i*.079
                l.face([xz(adj,z-.017),xz(adj,z+.002),xz(adj-j*.24,z+.019),xz(adj-j*.24,z+.005)],P,.97)
            for i in range(6):
                z=.045+i*.178
                a.facet(v(adj,.36,z),unit(v(0,1,.084)),X,.61,.118,[V,P,'FFD4EB',P],[.03,.82,1,.77])
        for z in [.001,.999]:
            m.face([xz(x0,z-.002),xz(x1,z-.002),xz(x1,z+.002),xz(x0,z+.002)],P)
        for i in range(7):
            z=.068+i*.143
            if seal:
                for off in [-2.68,0,2.68]:
                    for j in [-1,1]:
                        m.face([xz(x+off-.69,z-.022*j),xz(x+off-.44,z-.022*j),xz(x+off+.69,z+.022*j),xz(x+off+.44,z+.022*j)],'FF93C1',.91)
                a.face([xz(x0,z-.033),xz(x1,z-.033),xz(x1,z+.022),xz(x0,z+.022)],P,[0,0,.56,.56])
            else:
                arrow(m,x,z,.66,.032,P)
                arrow(a,x,z,.75,.039,'FFD3E7')
                a.facet(v(x,.28,z),Z,X,.09,.096,[V,P,I,P],[.08,.87,1,.7])
        for z in [.11,.38,.65,.89]:
            for i in range(3):
                h=.065*(i-1);dy=.24+.14*(i%2)
                x0v=x+h*(29 if seal else 6.7)
                a.stroke(lambda t:v(x0v+.21*sin(6*t),dy+.28*lobe(t),z-.093+.174*t),Y,.24,k=3,n=10,shape=blade)
    phases(a,0,0,[0,.81,.3,1,1,.79],z=(0,0,[0,-.022,1,.022] if seal else [0,-.063,1,.061]))
def build():
    icon(True);icon(False);runway(False);runway(True)
    for k in ['Fan','Landing','Ring']:radial(k)
    lanes(False);lanes(True)
