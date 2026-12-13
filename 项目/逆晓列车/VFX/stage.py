from hazards import *
from combat import burst,quick,fade,spread
def device(wind):
    f=signal('SideWind' if wind else 'Pendulum','侧风 · 右推' if wind else '钟摆 · 扫带','区域中心，5.3 × 19 m，风向 +X' if wind else '区域中心，5.4 × 6 m',[0,.15,0,6.97 if wind else 3.36,42,11],1.6 if wind else 1.1,True)
    m,n,l,a=base_layers(f)
    width=2.65 if wind else 2.7
    end=9.5 if wind else 3.
    c='ACA1FF' if wind else P
    hatch(n,-width,width,-end,end,.33,c,.17,15 if wind else 5,.123)
    for j in [-1,1]:
        border(m,xz,-width,j*end,width,j*end,.14,c)
        border(m,xz,j*width,-end,j*width,end,.086,c)
        for i in range(26 if wind else 8):
            z=-end+.24+i*.743
            l.line(xz,j*(width-.3),z-.075,j*(width-.093),z+.126,.112,I)
    if wind:
        for i in range(8):
            z=i*2.34-8.2
            for j in range(3):
                for k in [-1,1]:
                    m.line(xz,.72*j-.88,z+.58*k,.72*j-.46,z,.126,'D2D7FF',.97)
        for layer in [a,f.layer('Ribbons',-2),f.layer('Jet',-1)]:
            i=[a.name,'Ribbons','Jet'].index(layer.name)
            for j in range(8):
                zz=j*2.31-8.47+i*.38
                yy=.29+.37*((3*j+i)%4)
                def line(t):return v((t-.5)*2.75,.09+yy+.22*sin(t*5.6+j),zz+.11*cos(4*t))
                layer.stroke(line,Y,.176,k=4,n=15,shape=blade)
                layer.stroke(lambda t:line(t)+Y*.143,Y,.029,W,.91,5,15,lobe)
                layer.facet(line(1),X,Y,.49,.086,[L,W,W,L])
            keys=[];al=[]
            for k in range(7):
                x=lerp(-1.24,1.24,k/6);t=k/6
                keys.extend([t,x]);al.extend([t,.91*lobe(t)])
            if i==1:
                keys=[0,.17,.3,1.22,.301,-1.22,.81,1.22,.811,-1.22,1,-.44]
                al=[0,.88,.295,0,.302,0,.48,.84,.65,.88,.81,0,.84,.19,1,.87]
            elif i==2:
                keys=[0,-.67,.48,1.22,.481,-1.22,1,1.14]
                al=[0,.92,.28,.8,.47,0,.5,0,.68,.94,1,.11]
            phases(layer,0,0,al,x=(0,0,keys))
    else:
        for j in [-1,1]:
            for k in [-1,1]:
                m.line(xz,.57*j,2.21*k,-.57*j,1.38*k,.16,P)
        m.arc(xz,2.38,pi*.24,pi*.76,.107,P)
        m.arc(xz,2.38,pi*1.24,pi*1.76,.107,P)
        for i in range(13):
            r=pi*i/12
            for k in [-1,1]:
                l.bar(xz(2.1*cos(r),k*2.1*sin(r)),xz(2.32*cos(r),k*2.32*sin(r)),v(-sin(r),0,k*cos(r)),.053,I)
        a.bar(v(0,.055,-2.88),v(0,.055,2.88),X,.45,P,.91,0)
        a.bar(v(0,.075,-2.88),v(0,.075,2.88),X,.129,'FFF1FA',.99)
        a.arc(plane(X,Y,v(1.07,1.39,0)),1.32,pi,pi*1.42,.39,k=3,shape=blade)
        for i in range(8):
            a.facet(v(0,.18,.73*i-2.53),unit(Y-X*.47),Z,.47,.122,[V,P,W,P])
        phases(a,0,0,[0,.89,.8,1,1,.5],x=(0,0,[0,-2.43,.49,1.46,.78,2.49,1,2.53]))
def clock():
    f=Fx('Stage','Checkpoint','站钟 · 待记录','钟脚，常驻，触发后回收',-3.6,[0,.89,0,1.73,24,-19])
    m=f.layer('Dial',2)
    for i in range(12):
        t=i*pi/6;d=v(cos(t),0,sin(t));b=v(-sin(t),0,cos(t))
        m.facet(d*1.12,d,b,.34 if i%3==0 else .132,.072,[G,I,I,G])
        m.arc(xz,1.088,t+.059,t+.46,.039,G,.94)
        m.arc(xz,.89,t,t+.489,.061,k=2,shape=lobe)
        if i%3==0:m.arc(xz,1.24,t+.12,t+1.22,.034,I,.87,5,lobe)
    m.anim(ry=[0,0,1,-90],y=.024,a=[0,.81,.5,1,1,.81])
    for j in range(2):
        n=f.layer('Seconds'+str(j),4)
        for i in range(7):
            t=i*2*pi/7;d=v(cos(t),0,sin(t));b=v(-sin(t),0,cos(t))
            p=d*.9
            n.facet(p+Y*(.07+.14*(i%3)),Y,b,.159,.063,[O,G,I,G])
            n.bar(p-Y*.08,p+Y*.32,b,.068,G,.77,0)
        n.anim(a=[0,0,.17,.97,.67,.74,1,0] if j==0 else [0,0,.28,.9,.71,.74,1,0],ry=[0,0,1,103],y=[0,0,1,1.52] if j==0 else [0,.14,1,2.2])
    f=Fx('Stage','Saved','站钟 · 记录完成','钟脚，一次',.92,[0,1,0,2,22,-21],.38)
    for j in range(2):
        m=f.layer('Chime'+str(j),3)
        for i in range(6):
            a=pi*i/3
            m.arc(xz,1.32,a,a+1.023,.194,k=2 if not j else 1,shape=lambda t:.31+.69*lobe(t))
            m.arc(xz,1.51,a+.09,a+.89,.054,I if not j else W,.89,5,blade)
        m.anim(a=[0,0,.15+.21*j,1,.45+.21*j,.79,1,0],s=[0,.45,.35,1,1,1.36],y=[0,.025,1,.49+2.32*j],ry=[0,0,1,127])
    n=f.layer('Bells',5)
    for i in range(14):
        a=pi*i/7
        d=v(cos(a),0,sin(a))
        n.facet(d+Y*(.44+.6*sin(i*2.13)),Y,v(-sin(a),0,cos(a)),.26,.102,[G,I,I,G])
    n.anim(a=fade,y=[0,.14,1,2.6],ry=[0,0,1,52])
def ticket():
    f=Fx('Stage','Ticket','纪念票 · 待领取','票据地面根，光圈已抬高至票面',-2.51,[0,1.185,0,.83,14,-8])
    n=f.layer('Orbit',3)
    pl=plane(X,unit(Z+Y*.46))
    for i in range(4):
        a=i*pi/2
        n.arc(pl,.54,a+.09,a+1.29,.044,G,.94,5,lobe)
        n.arc(pl,.58,a+.12,a+1.04,.047,k=2,shape=blade)
        n.facet(pl(.54*cos(a),.54*sin(a)),Y,v(-sin(a),0,cos(a)),.12,.059,[O,G,I,G])
    n.anim(ry=[0,0,1,360],y=[0,0,.25,.12,.5,0,.75,-.12,1,0])
    m=f.layer('Punch',4)
    for j in [-1,1]:
        m.glint(v(.43*j,.32*j,.07),xy,.23,.154,I)
        m.glint(v(.32*j,-.29*j,.07),xy,.098,.062,G)
    m.anim(a=[0,.64,.31,1,.68,.34,1,.64],s=[0,.92,.5,1.12,1,.92])
    f=Fx('Stage','Pickup','纪念票 · 拾取','票据地面根，光屑从原票面升起',.63,[0,1.625,0,1.27,8,-11],.34)
    m=f.layer('Foil',4);burst(m,G,197,14,1.24,.99,pi/2,pi*1.28,True)
    m.anim(a=fade,s=spread,y=[0,0,1,.59])
    n=f.layer('Perforation',5)
    for i in range(15):
        t=2*pi*i/15
        n.arc(xy,.63,t,t+.25,.046,I)
    n.glint(v(),xy,.51,.27,I)
    n.anim(a=quick,s=[0,.21,.26,1,.51,1.36,1,1.54],rz=[0,-12,1,56],y=[0,0,1,.58])
    m=f.layer('Accent',6)
    m.glint(v(),xy,1.06,.58,W)
    m.anim(a=[0,.06,.12,.86,.44,0,1,0],rz=-18)
    # SouvenirTicket is authored 1.18 m above the root; TrackSignals adds 0.035 m.
    for fx in CAT[-2:]:
        for layer in fx['layers']:
            height=next((c for c in layer['curves'] if c['key']=='y'),None)
            if height:
                q=height['data']
                for i in range(1,len(q),2):q[i]=round(q[i]+1.145,5)
            else:
                layer['curves'].append(dict(clip=fx['clips'][0]['name'],key='y',data=[0,1.145,1,1.145]))
def power():
    f=Fx('Stage','Power','通电 · 导通','闸门、扳杆、光桥或车铃根，一次',.69,[0,.91,0,1.64,16,-13])
    n=f.layer('Relay',3)
    for j in [-1,1]:
        pl=plane(X,Z,v(0,.049,0))
        n.arc(pl,1.29,.12+pi*(j>0),2.87+pi*(j>0),.18,k=1,shape=blade)
        n.arc(pl,1.39,.83+pi*(j>0),3.49+pi*(j>0),.049,W,.97,5,lobe)
    n.anim(a=fade,s=spread,ry=[0,-33,1,94])
    for j in range(2):
        m=f.layer('Current'+str(j),4+j)
        for i in range(4):
            r=(i+.43*j)*pi/2
            pl=plane(v(cos(r),0,sin(r)),Y)
            pts=[(.33,.07),(.91,.28),(.64,.31),(.88,.7),(.68,.81),(.83,1.26),(.58,1.53),(.53,1.99-.17*j)]
            for p,q in zip(pts,pts[1:]):
                m.line(pl,*p,*q,.142,C if not j else G,.74,0)
                m.line(pl,*p,*q,.041,W if not j else I,.91)
            m.glint(pl(.68,.81),pl,.26,.16,W)
        m.anim(a=[0,0,.12+.29*j,1,.33+.28*j,.76,.65+.29*j,0,1,0],sy=[0,.04,.33+.29*j,1,1,1.17],ry=[0,0,1,38],y=[0,0,1,.22])
def build():
    device(True);device(False);clock();ticket();power()
