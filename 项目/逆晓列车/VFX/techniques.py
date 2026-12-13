from combat import *
def swallow():
    f=Fx('Combat','Swallow','回燕 · 双环折返','脚底起播，含 0.055 秒前后余量，往返各 0.30 秒，+Z 8.5 m',.71,[0,1,4.2,3.12,36,38],.43)
    for j in [-1,1]:
        m=f.layer('Port' if j<0 else 'Starboard',5)
        pl=plane(X,Z)
        for i in [0,pi]:
            m.arc(pl,.48,i,i+pi,.19,k=1,shape=lambda t:.48+.52*blade(t))
            m.arc(pl,.39,i+.13,i+2.76,.025,W)
            m.arc(pl,.55,i+.81,i+pi+.43,.026,C,.97,5,lobe)
            m.facet(pl(.472*cos(i),0),Z,X,.26,.073,[C,W,W,C])
        m.anim(a=[0,0,.07,1,.94,1,1,0],x=[0,j*.25,.26,j*1.02,.5,j*.44,.76,j*.88,1,j*.25],y=[0,.85,.48,1.15+.16*j,1,.81],
               z=[0,.23,.078,.23,.5,8.5,.922,.23,1,.23],ry=[0,0,1,j*830],rz=j*19,rx=9)
        for a,back in enumerate([False,True]):
            n=f.layer(('Return' if back else 'Cast')+('L' if j<0 else 'R'),3)
            def path(t):
                return v(j*((.44 if back else .25)+(.25 if back else .44)*t+.5*sin(pi*t)),.9+.14*j+.36*(1-t if back else t),8.5*t)
            n.stroke(path,X*j,.17,k=1,n=32,shape=lobe)
            n.stroke(lambda t:path(t)+X*j*.11-Y*.055,X,.029,W,.91,5,32,lobe)
            if back:n.anim(a=[0,0,.49,0,.57,.82,.82,.74,1,0],sz=[0,1,.5,1,.922,.012,1,.012],y=[0,.15,.5,.15,1,-.18])
            else:n.anim(a=[0,0,.08,.86,.46,.79,.68,0,1,0],sz=[0,.01,.078,.01,.50,1,1,1])
def wind():
    f=Fx('Combat','WindStep','风梯 · 上旋','角色脚底，有效段 0.28 秒，外圈半径 3.6 m',.39,[0,1.3,0,2.83,18,-15],.47)
    for j in range(2):
        m=f.layer('Updraft'+str(j),4+j)
        def radial(t):
            a=t*pi*2.21+j*pi
            return v(cos(a),0,sin(a))
        def path(t):return radial(t)*(2.46-1.69*t+.14*sin(9*t))+Y*(.11+3.42*t**1.39)
        m.stroke(path,Y,.39,k=1,n=67,shape=lobe)
        m.stroke(lambda t:path(t)+Y*.23,unit(Y+X*.26),.042,W,.98,5,67,blade)
        m.stroke(lambda t:path(t)-.15*Y+radial(t)*.27,Y,.055,C,.92,5,62,lobe)
        m.anim(a=fade,ry=[0,0,.56,-145,1,-213],sy=[0,.08,.56,1,1,1.26],y=[0,0,.5,.01,1,.83])
    n=f.layer('Footprint',2)
    for i in range(5):
        a=2*pi*i/5
        n.arc(xz,3.36,a,a+1.12,.31,k=1,shape=blade)
        n.arc(xz,3.56,a+.29,a+1.42,.04,W,.88,5,lobe)
        for k in (0,.09):
            n.facet(v(2.89*cos(a+k),.19,2.89*sin(a+k)),Y,v(cos(a),0,sin(a)),.46-k*2,.089,[A,C,W,C],[0,1,1,.61])
    n.anim(a=quick,s=[0,.32,.35,1,1,1.04],ry=[0,-52,1,25],y=[0,.06,1,.38])
def daybreak():
    f=Fx('Combat','Daybreak','破晓 · 前撞','脚底固定起点，有效段 0.26 秒撞向 +Z 6 m',.37,[0,1,3,2.67,19,-54],.48)
    m=f.layer('Prow',5)
    for j in [-1,1]:
        p=plane(j*X,Y)
        m.arc(p,1.08,-1.5,1.49,.43,k=2,shape=lobe)
        m.arc(p,1.32,-1.19,1.33,.057,G,1,5,lobe)
        for i in range(3):
            q=v(j*(1.13-.14*i),.48*i-.48,-1.37)
            m.facet(q,unit(Z-.39*j*X),Y,2.43-i*.18,.13,[O,G,I,G],[0,.93,1,.75])
            m.bar(q-Z,q+Z,Y,.36,G,.65,0)
    m.anim(a=quick,z=[0,.41,.15,2.1,.85,6,1,6.18],y=1.08,rz=[0,0,1,-99],s=[0,.55,.27,.94,.61,1,1,1.31])
    n=f.layer('Skid',2)
    for j in [-1,1]:
        for i in range(3):
            n.stroke(lambda t:v(j*(.51+.28*i+.31*sin(pi*t)),.14+.31*i+.18*t,6*t),unit(X+j*.61*Y),.27-i*.049,k=2,n=21,shape=blade)
    n.anim(a=fade,sz=[0,.05,.15,.35,.85,1,1,1],sx=[0,.62,.48,1,1,1.26])
def sunset():
    f=Fx('Combat','Sunset','落日 · 震圈','脚底，外缘 4.65 m',.29,[0,.25,0,3.65,31,9],.39)
    for j in range(2):
        m=f.layer('Corona' if not j else 'Aftershock',3+j)
        for i in range(7):
            a=pi*2*i/7
            m.arc(xz,4.35,a,a+.89,.89 if j==0 else .29,k=2,shape=lambda t:.12+.88*blade(t))
            m.arc(xz,4.59,a+.15,a+1.04,.074,I if j==0 else G,1,5,lobe)
            m.arc(xz,3.92,a-.23,a+.42,.066,O,.88,5,blade)
        m.anim(a=[0,0,.082+.12*j,1,.38+.17*j,.96,.82+.147*j,0,1,0],s=[0,.055,.35+.18*j,1-.27*j,1,1.01-.16*j],ry=[0,-46,1,24],y=.071+.06*j)
    rng=random.Random(512)
    n=f.layer('Crown',4)
    for i in range(34):
        a=2*pi*(i+rng.random()*.41)/34
        d=v(cos(a),0,sin(a));b=v(-sin(a),0,cos(a))
        p=d*rng.uniform(2.31,4.26)
        h=rng.uniform(.24,1.18);w=rng.uniform(.059,.195)
        n.facet(p+Y*h*.45,unit(Y+d*.42),b,h,w,[R,O,I,G],[.2,.82,1,.93])
        n.facet(p+Y*h*1.19,unit(Y+d*.5),b,.14,.062,I)
    n.anim(a=fade,sx=[0,.1,.36,1,1,1.15],sz=[0,.1,.36,1,1,1.15],sy=[0,.01,.37,1,1,.16],y=[0,0,.67,.15,1,.07])
def dawn():
    f=Fx('Combat','Dawn','天明 · 双轮合鸣','有效段前 55 毫秒起播，双轮合鸣，向 +Z 11 m',.46,[0,1.21,5,4.64,22,49],.64)
    for j in [-1,1]:
        c=C if j<0 else G
        m=f.layer('Moon' if j<0 else 'Sun',4)
        for i in range(3):
            a=i*2*pi/3
            m.arc(xy,1.17,a,a+2.07,.269 if j<0 else .41,k=1 if j<0 else 2,shape=lambda t:.19+.81*lobe(t))
            m.arc(xy,1.39,a+.45,a+2.23,.056,c,.91,5,lobe)
            m.arc(xy,.98,a,a+1.4,.036,W if j<0 else I,.96,5,blade)
            m.facet(v(1.34*cos(a),1.34*sin(a)),v(cos(a),sin(a)),v(-sin(a),cos(a)),.76,.142,[c,W,I,c],[.36,.8,1,.9])
        m.anim(a=[0,0,.07,.87,.36,1,.58,.93,.74,.59,1,0],x=[0,j*1.42,.18,j*1.01,.36,0,1,0],y=1.27,z=[0,.39,.36,.96,.7,10.85,1,11],
               rz=[0,j*143,.36,0,.74,-j*206,1,-j*251],ry=[0,j*37,.36,0,1,0],s=[0,.37,.24,1,.36,.72,.52,1,.72,1.4,1,1.72])
        n=f.layer('Azure' if j<0 else 'Amber',3)
        for h in [-1,1]:
            def radial(t):return v(j*cos(t*4.75),j*sin(t*4.75),0)
            def path(t):return +Y*1.27+Z*(.91+t*10.08)+radial(t)*(.64+.94*t+h*.21)
            n.stroke(path,radial,.48 if h==1 else .16,k=1 if j<0 else 2,n=56,shape=blade)
            n.stroke(lambda t:path(t)+radial(t)*.21,radial,.047,W if j<0 else I,.91,5,56,lobe)
            n.facet(v(j*.59,1.27+h*.61,6.2),Z,X,9.2,.124,[c,c,W,c],[.03,.98,.97,.69])
        n.anim(a=[0,0,.351,0,.44,.95,.71,.98,.88,.41,1,0],sz=[0,.04,.36,.09,.7,1,1,1],sx=[0,.47,.7,1,1,1.49])
    m=f.layer('Dayline',6)
    for i in range(16):
        a=pi*i/8
        d=v(cos(a),sin(a));b=v(-sin(a),cos(a))
        m.facet(d*(1.91+.38*(i%2)),d,b,1.28 if i%2 else .69,.095,[G,I,I,O],[.1,1,.8,.75])
    m.anim(a=[0,0,.58,0,.71,1,.86,.79,1,0],s=[0,.05,.58,.25,.72,.87,1,1.4],z=10.81,y=1.48,rz=[0,0,1,47])
    m=f.layer('Accent',7)
    m.glint(v(),xy,1.29,3.81,I);m.bar(-X*1.92,X*1.92,Y,.46,G,.78,0)
    m.anim(a=[0,0,.289,0,.36,.88,.48,0,1,0],y=1.29,z=1.16,rz=13)
    # Combat spawns the VFX just ahead of the effective frames, after the character wind-up.
    for layer in f.val['layers']:
        for ch in layer['curves']:
            q=ch['data']
            for i in range(0,len(q),2):
                q[i]=round(np.interp(q[i],[0,.36,.7,1],[0,.162,.694,1]).item(),5)
def build():
    swallow();wind();daybreak();sunset();dawn()
