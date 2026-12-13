from brushes import *
quick=[0,.35,.13,1,.43,.94,.78,.52,1,0]
fade=[0,0,.16,1,.57,1,.85,.55,1,0]
impact=[0,.84,.12,1,.28,.95,.66,.42,1,0]
flash=[0,.08,.07,.75,.19,.41,.48,0,1,0]
spread=[0,.23,.16,.68,.43,1,.78,1.22,1,1.31]
front=[0,0,0,.96,6,-5]
def burst(m,color,seed,N,extent,scale=1,ang=0,sector=2*pi,shards=False):
    rng=random.Random(seed)
    for i in range(N):
        a=ang+sector*((i+rng.random()*.87)/N-.5)
        d=unit(v(cos(a),sin(a),rng.uniform(-.52,.52)))
        b=v(-sin(a),cos(a),0)
        e=rng.uniform(.5,1)*extent; h=rng.uniform(.11,.63)*e; w=rng.uniform(.018,.052)*scale
        u=I if color in (G,O,R) else W
        if shards:
            h*=.74;w*=2.3
            p=d*e
            m.face([p-h*d,p+.5*w*b-.66*h*d,p,p-.5*w*b-.3*h*d],[color,u,color,color],[.25,1,.87,.6])
            m.face([p-.92*h*d,p-.15*h*d,p-.5*w*b-.3*h*d],[B,u,color],[.95,.85,.27])
        else:
            m.facet(d*(e-.65*h),d,b,h,w,[color,u,u,color],[.1,.98,.98,.82],.65)
            if i%3==0:m.bar(d*(e-h),d*e,b,w*3.1,color,.6,0)
        if i%2:
            m.facet((e+.072)*d+.04*b,unit(d+.24*b),b,.047*scale,.024*scale,u,.89)
def flare(f,c,width=1.4,tilt=9):
    m=f.layer('Accent',9)
    m.bar(-.5*width*X,.5*width*X,Y,width*.085,c,.85,0)
    m.glint(v(),xy,.33*width,width,W,.93)
    m.anim(a=flash,s=[0,.53,.19,1,.55,.85,1,.12],rz=tilt)
def sweep(heavy):
    name='Sun' if heavy else 'Arc'; c=G if heavy else C
    f=Fx('Combat',name+'Trail','坠日 · 厚弧' if heavy else '流弧 · 双刃细弧','腰胸，+Z 朝被攻击方，反手可镜像 X',.41 if heavy else .265,[0,0,.54,1.65,23,-9],.42)
    m=f.layer('OuterEdge',3)
    n=f.layer('Slipstream',1)
    for j in range(1 if heavy else 2):
        pl=plane(X,unit(Z+Y*(.15 if j==0 else -.1)),v(0,.1-.24*j,0))
        r=(2.02 if heavy else 1.81)-.28*j
        a=(-.39 if heavy else -.23)+.40*j
        b=(3.41 if heavy else 3.22)+.24*j
        ww=.62 if heavy else .21
        radius=lambda t:r*(.78+.28*t+.06*sin(t*pi))
        m.arc(pl,radius,a,b,ww,k=2 if heavy else 1,shape=blade)
        m.arc(pl,lambda t:radius(t)+.29*ww*blade(t),a,b,.055 if heavy else .028,I if heavy else W,.97,5,blade)
        for i in range(4):
            n.arc(pl,lambda t:r*(.68+.32*t)+(.11 if i==0 else -.09*i)*(1-.42*t),a-.22*i,b-.15*i,.019+.007*i,c,.85-.14*i,5,lobe)
        for i in range(7 if heavy else 3):
            t=.21+i*.092
            n.arc(pl,lambda h:radius(t+h*.12)+(.16+.05*sin(3*i))*(-1 if i%2 else 1),lerp(a,b,t),lerp(a,b,t+.12),.026,I if heavy else W,.88,5,blade)
    m.anim(a=quick,ry=[0,68,.42,4,1,-66],rz=-21 if heavy else 12,s=[0,.61,.33,1,1,1.09])
    n.anim(a=fade,ry=[0,84,.42,12,1,-53],rz=-21 if heavy else 12,s=[0,.6,.34,1,1,1.18])
    f=Fx('Combat',name+'Hit','坠日 · 裂星' if heavy else '流弧 · 飞针','接触点，XY 朝相机，仅实际命中',.32 if heavy else .19,[0,0,0,1 if heavy else .76,4,-7],.28)
    m=f.layer('Splinters',4)
    burst(m,c,70+heavy,16 if heavy else 11,1.12 if heavy else .84,1.45 if heavy else .82,shards=heavy)
    m.anim(a=impact,s=spread,rz=[0,0,1,11 if heavy else -15])
    n=f.layer('EdgeCut',5)
    if heavy:
        for i in range(3):
            n.arc(xy,.33,i*2.09,i*2.09+1.72,.134,k=2,shape=blade)
            n.arc(xy,.44,i*2.09+.2,i*2.09+1.19,.031,G,1,5,lobe)
        n.glint(v(),xy,1.14,.54,I)
    else:
        for j in [-1,1]:
            n.facet(Y*.07*j,X,Y,1.34,.063,[C,W,W,C],[0,1,1,.8],.69)
            n.bar(-X*.52+Y*.07*j,X*.5+Y*.07*j,Y,.16,C,.79,0)
    n.anim(a=impact,s=[0,.41,.21,1,1,1.4],rz=24 if heavy else -38)
    flare(f,c,1.53 if heavy else .92,-20 if heavy else 17)
def responses():
    f=Fx('Combat','Hurt','受伤 · 朱羽','受击处，XY 朝相机',.235,front)
    m=f.layer('Rake',5)
    for i,(h,w) in enumerate([(.9,.079),(1.42,.105),(.65,.044)]):
        cen=v((i-1)*.14,(i-1)*.14,0)
        m.facet(cen,Y,X,h,w,[V,R,I,R],[0,.9,1,.71],.6)
        m.bar(cen-Y*h*.36,cen+Y*h*.4,X,w*2.8,R,.7,0)
    m.anim(a=quick,rz=-37,y=[0,-.24,.25,0,1,.44])
    burst(m,R,97,10,.94,.82,pi/3,pi*.73)
    f=Fx('Combat','Block','格挡 · 盾痕','挡住时，XY 朝相机',.255,front)
    m=f.layer('Guard',4)
    for i in range(6):
        a=pi*i/3;b=a+pi/3
        for r,w,c in [(.49,.052,L),(.34,.025,W)]:
            m.line(xy,r*cos(a),r*sin(a),r*cos(b),r*sin(b),w,c)
    for h in (-1,1):m.line(xy,h*.15,.032,0,-.097,.052,W)
    m.anim(a=impact,s=[0,.31,.2,1,.56,.86,1,.72],ry=[0,-33,1,11])
    n=f.layer('Deflect',5)
    for j in [-1,1]:
        burst(n,L,56+j,5,.91,.79,pi/2+j*1.16,.84)
    n.anim(a=quick,s=spread)
    f=Fx('Combat','Break','破势 · 崩裂','胸前，XY 朝相机',.48,[0,0,0,1.18,5,-6])
    for j in [-1,1]:
        m=f.layer('Fracture'+('L' if j<0 else 'R'),5)
        p=plane(j*X,Y)
        ps=[(.018,.55),(.46,.29),(.39,-.16),(.0,-.54),(.14,-.064),(-.01,.018),(.15,.27),(.018,.55)]
        for h,q in zip(ps,ps[1:]):
            m.line(p,*h,*q,.06,I if h[0]<.16 else G)
            m.line(p,*h,*q,.17,O,.68,0)
        m.face([p(.083,.42),p(.41,.26),p(.31,-.15),p(.09,-.37),p(.2,-.05)],[G,R,V,D,G],[.22,.49,.56,.16,.56])
        m.anim(a=quick,x=[0,0,.28,j*.13,1,j*.66],y=[0,0,.3,.11,1,-.49],rz=[0,0,1,j*-39])
    n=f.layer('Chips',6);burst(n,G,123,17,1.25,1.32,shards=True);n.anim(a=fade,s=spread,y=[0,0,.23,.1,1,-.31])
    flare(f,G,1.46,64)
    f=Fx('Combat','Finish','终结 · 斩线收束','胸前，XY 朝相机',.66,[0,0,0,1.28,0,0],.44)
    m=f.layer('Seal',4)
    for i in range(4):
        m.arc(xy,.76,i*pi/2+.11,(i+1)*pi/2-.11,.088,G)
        m.arc(xy,.846,i*pi/2+.34,(i+1)*pi/2-.32,.025,I)
        d=v(cos(i*pi/2),sin(i*pi/2));m.facet(d*.76,d,v(-d[1],d[0]),.32,.12,[G,I,I,O])
    m.anim(a=[0,0,.13,.91,.33,1,.53,0,1,0],s=[0,1.32,.31,.64,.54,.2,1,.02],rz=[0,28,1,-65])
    m=f.layer('LastCut',6)
    m.facet(v(),X,Y,3.62,.138,[C,W,I,G],[.45,1,.91,1])
    m.bar(X*-1.62,X*1.62,Y,.43,G,.8,0)
    for i in [-1,1]:m.line(xy,i*.52,i*.104,i*1.36,i*.104,.034,G if i>0 else C)
    m.anim(a=[0,0,.255,0,.34,1,.5,1,.85,.21,1,0],sx=[0,0,.255,.01,.42,1,1,1.3],sy=[0,1,.5,1,1,.05],rz=31)
    n=f.layer('Cinders',4);burst(n,G,842,19,1.42,.91,shards=True)
    n.anim(a=[0,0,.31,0,.42,1,1,0],s=[0,.08,.29,.09,.55,.74,1,1.33])
    f=Fx('Combat','Dissolve','消散 · 余烬上浮','敌人脚底，搭配实体淡出',.91,[0,1.13,0,1.39,7,18],.4)
    rng=random.Random(357)
    for j in range(3):
        m=f.layer('Embers'+str(j),2+j)
        for i in range(11):
            d=unit(v(rng.uniform(-.42,.42),1,rng.uniform(-.35,.35)))
            p=v(rng.uniform(-.51,.51),rng.uniform(.05,1.59),rng.uniform(-.43,.43))
            m.facet(p,d,unit(X+.31*j*Z),rng.uniform(.061,.24),rng.uniform(.03,.117),[D,O,I,G] if j!=1 else [B,D,L,A],[.26,.9,1,.58])
        m.anim(a=[0,0,.1+.11*j,.95,.48+.09*j,.56,1,0],y=[0,0,1,.65+.39*j],ry=[0,0,1,34+j*18],sx=[0,.53,1,1.64],sz=[0,.53,1,1.64])
def reactions():
    f=Fx('Combat','Parry','弹反 · 截弧','接触处，XY 朝相机，截口沿弹开方向',.355,[0,0,0,1.17,7,-9],.26)
    for j in [-1,1]:
        m=f.layer('CutLeft' if j<0 else 'CutRight',6)
        pl=plane(j*X,Y)
        a=-1.21;b=1.21
        m.arc(pl,.61,a,b,.19,k=2 if j<0 else 1,shape=lambda t:.49+.51*sin(pi*t))
        m.arc(pl,.775,a+.14,b-.3,.033,I if j<0 else W,.97,5,lobe)
        m.arc(pl,.528,a+.31,b-.12,.026,G if j<0 else C,1,5,blade)
        for h in [a,b]:
            m.line(pl,.50*cos(h),.50*sin(h),.71*cos(h),.71*sin(h),.052,W)
        m.anim(a=[0,.71,.11,1,.58,.95,1,0],s=[0,.35,.24,.92,.64,1.02,1,1.04],x=[0,0,.23,.033*j,1,.45*j],rz=[0,-18,1,-18-j*17])
    m=f.layer('Sparks',7)
    burst(m,G,728,11,1.23,.94,pi*.61,1.78)
    burst(m,C,85,8,.87,.93,-pi*.36,1.52)
    m.glint(v(),xy,.48,.33,I)
    m.anim(a=impact,s=spread)
    flare(f,G,1.63,16)
    f=Fx('Combat','PerfectDodge','精准闪避 · 蝉翼','原脚底位置，+Z 指向闪避方向',.42,[0,.94,.24,1.31,12,-24])
    for j in range(3):
        m=f.layer('Vacancy'+str(j),4-j)
        for k in [-1,1]:
            p=plane(X,Y,v(0,.94,-j*.13))
            fn=lambda t:p(k*(.13+.29*lobe(t)),.86*(1-2*t))-.6*Z*t*t
            m.stroke(fn,unit(Y*.21+k*X),.098-.018*j,k=1,n=26,shape=lobe)
            m.stroke(fn,unit(Y*.21+k*X),.026,W,.88,5,26,lobe)
            m.arc(plane(X,Z,v(0,.033+j*.095,0)),.62+.09*j,.27+pi*(k<0),2.15+pi*(k<0),.082,k=1,shape=blade)
        m.anim(a=[0,0,.12+.12*j,1-.22*j,.49+.11*j,.67-.19*j,1,0],z=[0,0,1,1.25-.39*j],ry=[0,-15,1,29-18*j],sx=[0,.66,1,1.34])
def pursuit():
    f=Fx('Combat','Pursuit','追光 · 双轨','起点至目标，根 Z 缩放为距离，终点 z=1',1.5,[0,0,.5,.63,31,55],.38)
    m=f.layer('TwinRails',5)
    for j in [-1,1]:
        fn=lambda t:v(j*(.192+.231*sin(pi*t)),.215*sin(pi*t),t)
        for w,c,a,k in [(.18,A,.61,0),(.106,C,.89,0),(.046,C,1,5),(.021,W,1,5)]:
            m.stroke(fn,unit(X*j+.58*Y),w,c,a,k,24)
        m.stroke(fn,Y,.035,W,.95,5,24)
        for i in range(7):
            t=.05+.14*i; m.bar(fn(t)+j*.058*X,fn(t+.048)+j*.058*X,Y,.019,C,.86)
    m.anim(a=[0,.12,.055,1,.74,.96,.92,.79,1,0],sz=[0,.02,.067,1,1,1])
    m=f.layer('Target',6)
    for i in range(4):
        a=i*pi/2
        pl=plane(X,Y,Z)
        m.arc(pl,.438,a+.175,a+1.33,.046,C)
        m.arc(pl,.48,a+.38,a+1.13,.024,W)
        m.facet(Z+pl(.438*cos(a),.438*sin(a))-Z,v(cos(a),sin(a)),v(-sin(a),cos(a)),.16,.052,[W,C,W,C])
    m.anim(a=[0,0,.061,0,.12,1,.82,1,1,0],rz=[0,-53,.11,0,1,57],sx=[0,1.21,.13,1,.68,.97,.94,.72,1,.6],sy=[0,1.21,.13,1,.68,.97,.94,.72,1,.6])
    for j in range(2):
        m=f.layer('Pulse'+str(j),7)
        for k in [-1,1]:
            m.facet(v(.39*k,0,0),Z,X,.115,.089,[C,W,W,C],[.06,1,1,1],.8)
            m.line(xz,.5*k,-.046,.39*k,.02,.047,W)
        s=.058+.404*j
        m.anim(a=[0,0,s,0,s+.051,1,s+.32,1,s+.417,0,1,0],z=[0,.01,s,.01,s+.417,.984,1,.984],y=[0,0,s,0,s+.21,.215,s+.417,0,1,0],sx=[0,.49,s,.49,s+.21,1.09,s+.417,.49,1,.49])
    f=Fx('Combat','Switch','换武 · 穿越','留在穿越起点，根 Z 缩放为实际距离',.32,[0,0,.5,.71,18,56],.47)
    for j in [-1,1]:
        m=f.layer('WeaveArc' if j<0 else 'WeaveSun',5)
        def fn(t):return v(j*.295*sin(2*pi*t),j*.29*cos(2*pi*t),t)
        def side(t):return unit(v(sin(2*pi*t),cos(2*pi*t),0))
        m.stroke(fn,side,.22,k=1 if j<0 else 2,n=42,shape=lobe)
        m.stroke(lambda t:fn(t)+.128*side(t),side,.026,C if j<0 else G,.94,5,42,lobe)
        m.anim(a=fade,sz=[0,.02,.42,1,1,1],rz=[0,0,1,128],sx=[0,.34,.45,1,1,1.34],sy=[0,.34,.45,1,1,1.34])
def build():
    sweep(False);sweep(True);responses();reactions();pursuit()


