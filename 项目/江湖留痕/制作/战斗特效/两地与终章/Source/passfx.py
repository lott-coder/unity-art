"""两地与终章。调用首案的离线画笔和图集排版，所有新增轮廓在这里编辑。"""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Source'))
from river import *
import river
# 雁回岭，松针和青铜。听潮埠，绛紫、冰蓝。灯街，红漆和绀黑
pine='134839'; reed='a7e378'; pear='eaffac'; bronze='ce9442'
violet='684490'; plum='311f4b'; lilac='d4aeff'; pink='ff89af'; coral='ffe1ca'
sea='1e6296'; blue='5cdeff'; ice='d4faff'; mul='501732'; scarlet='ed383b'
def quad(a,b,c,n=65):
    u=np.linspace(0,1,n)[:,None]
    return (1-u)**2*pt(*a)+2*u*(1-u)*pt(*b)+u*u*pt(*c)
def ribbon(b,p,w,cols,a=1,sk=.08):
    b.line(p,w*1.27,cols[0],a*.91,sk,.16)
    b.line(p,w*.83,cols[1],a,sk,.13)
    b.line(p,w*.34,cols[2],a,sk,.11,w*.145)
def flick(b,q,u,l,w,col,alpha):
    v=unit(u)
    b.line(np.linspace(q-l*.6*v,q+l*.4*v,15),w,col,alpha,-.45)
def spray(b,t,centre,r,n,start=0,span=T,water=False,dim=1):
    rng=random.Random(798)
    for j in range(n):
        u=start+rng.uniform(0,span)
        s=clip((t+rng.uniform(0,.2))/.98)
        d=r*rng.uniform(.35,1)
        v=unit(u)
        pos=centre+v*(.18+d*out(s))
        if water:
            pos=pos+pt(0,.44*4*s*(1-s))
            b.star(pos,.12*(1-s),dim*(1-s),ice if j%3 else blue,u,.56)
            flick(b,pos,u,.28*(1-s),.053,ice if j%2 else blue,dim*(1-s))
        else:b.leaf(pos,rng.uniform(.18,.45)*(1-s*.48),u+s*3,dim*(1-s*s),j%3==0)
def spear(b,t,name):
    u=out(t);a=1-t*t
    if name=='Spear':
        # 收束的锋脊比外侧的条状风先至，头端落在 +4
        h=1.53+.47*out(clip(t*3.5)); tail=-1.84+2.9*max(0,(t-.23)/.77)
        p=np.linspace(pt(tail,0),pt(h,0),89)
        b.line(p,.56*a,pine,.48*a,.69,.16)
        ribbon(b,p,.235*a,(pine,reed,F),a,.68)
        b.line(p,.062*a,W,a,.7)
        mist(b,p,.55,reed,.145*a)
        b.glow(pt(h-.34,0),.7,Y,.48*a)
        for d in [-1,1]:
            q=quad((-2.04+.91*u,1.05*d),(1.1,.69*d),(h-.08,0))
            q=q[int(27*t):]
            ribbon(b,q,.155*a,(K,reed,pear),a,-.41)
            b.line(q*[.96,.67]+[-.26,0],.061*a,Y,.92*a,.28,.2)
            pp=pt(h,0)+np.array([[-1,.35*d],[-.52,.11*d],[0,0],[-.57,0]])*[a,a]
            b.poly(pp,pine,a)
            b.poly(pp[[0,1,2]],pear if d>0 else O,a)
            for i in range(11):
                x=b.r.uniform(-2.04,1.14)+.42*u
                r=b.r.uniform(.24,.91)
                flick(b,pt(x,r*d*(1-.22*x)),d*(-.21),b.r.uniform(.12,.52)*a,.061,reed if i%2 else F,a*.86)
        b.star(pt(h-.34,.01),.38*a,.86*a,W,.0,1.25)
    if name=='SpearPush':
        # 横截面跟随推移。中间让给目标
        for d in [-1,1]:
            q=quad((-.54+u*.85,d*.12),(-.19+u*.81,d*.83),(-.85+u*.86,1.67*d))
            ribbon(b,q,.33*a,(pine,reed,W),.93*a,-.23)
            b.line(q+[-.19,0],.05*a,Y,.96*a,.06)
            b.line(.92*q+[.17,0],.054*a,pear,.74*a,.3,.19)
            mist(b,q,.49,reed,.09*a)
            for j in range(7):
                p=pt(.17+u*.73-b.r.uniform(.33,1.39),d*(.2+j*.18+t*.28))
                b.leaf(p,b.r.uniform(.11,.35)*a,d*(1.1-1.2*u),a,j%2==0)
    if name=='SpearTouch':
        centre=pt(.28*u,0)
        for i in range(9):
            v=b.r.uniform(-1.17,1.17)
            p=centre+unit(v)*(.08+.31*u)
            flick(b,p,v,b.r.uniform(.42,1.02)*a,.081,pear if i%2 else Y,a)
        b.star(centre,.43*a,a,W,0,1.29)
        b.glow(centre,.78,reed,.62*a)
        for d in (-1,1):
            ribbon(b,np.linspace(centre+[-.29,d*.44],centre+[.19,0],32),.11*a,(pine,O,F),a)
def dagger(b,t,name):
    u=out(t);a=1-t*t
    if name=='DaggerPass':
        # 两色丝带只交叉一次，在同伴一侧打结
        for j in range(2):
            d=2*j-1
            p=path(pt(-1.98,.31*d),pt(-.72,.82*d),pt(.91,-.72*d),pt(1.74,.02*d))
            p=p[int(53*t*t):]
            ribbon(b,p,.132*a,(plum,pink if j else lilac,W),.84*a,.01)
            b.line(p*[1,1.26]+[0,.12*d],.048*a,coral,.74*a,.41,.22)
            mist(b,p,.38,lilac if not j else pink,.064*a)
            for i in range(8):
                q=p[b.r.randrange(len(p))]+pt(0,d*(.12+.25*t))
                b.poly(q+np.array([[-.11,0],[0,.086],[.13,0],[0,-.064]])*a,pink if j else lilac,.79*a)
        v=pt(1.56+.24*u,0)
        b.line(arc(.25*a,-.8,4.98,.89,61,v),.062,coral,.83*a)
        b.glow(v,.45,pink,.37*a)
    elif name=='DaggerTouch':
        for j in (-1,1):
            p=pt(j*(.074+.16*u),j*.08)
            b.star(p,.34*a,1,plum,j*.83,.51)
            b.star(p,.26*a,1,F if j==1 else W,j*.83,.32)
            b.glow(p,.44,lilac if j==1 else pink,.61*a)
            for i in range(4):
                v=j*pi*.31+i*.52
                flick(b,p+unit(v)*(.11+u*.22),v,.2*a,.045,pink if j==1 else lilac,a)
    else:
        back=name=='DaggerBack'; d=-1 if back else 1
        for j in (0,1):
            k=.33*j
            p=quad((-1.03+k,-.85*d),(-.46+k,.19*d),(.66+k,.96*d)) if back else quad((-.91+k,-.98*d),(-.08+k,.08*d),(.3+k,.97*d))
            p=p[int(33*t):int(54+11*u)]
            p[:,1]-=j*d*.21
            w=(.236 if j==0 else .103)*a
            ribbon(b,p,w,(plum,lilac if back else pink,W),a,.16)
            b.line(p+[-.092,.034*d],w*.17,coral,a,.32,.18)
            mist(b,p,.4,lilac if back else pink,.089*a)
            for i in range(6):
                q=p[b.r.randrange(len(p))]+pt(.28*u,.21*d)
                flick(b,q,d*.98,.26*a,.047,F if j==0 else lilac,.79*a)
        b.star(pt(.03,.04),.28*a,a,W,.14,.38)
def feather(b,p,angle,l,a):
    # 雁翎的白脊和三道破边
    outline=np.array([[-.54,0],[-.27,.124],[-.11,.128],[-.18,.073],[.03,.148],[.17,.136],[.05,.084],[.25,.113],[.56,-.024],[.16,-.109],[.01,-.098],[.16,-.059],[-.13,-.089],[-.31,-.053]])
    q=p+rot(outline*l,angle)
    b.poly(q,pine,a)
    b.poly(p+rot(outline*l*.84,angle),M,a)
    b.poly(p+rot(outline[:9]*l*.77,angle),W,a)
    flick(b,p,angle,1.13*l,.036,F,a)
def wind(b,t,name):
    u=out(t);a=1-t*t
    if name=='WindTrail':
        for j in range(4):
            d=1-2*(j%2)
            p=path(pt(-2,d*(.97-.16*j)),pt(-.99,d*(-.28)),pt(.82,d*(.94-.11*j)),pt(1.89,d*.08))
            p=p[int(36*t*t):]
            if j<2:
                ribbon(b,p,.15*a,(pine,'76d3b6',W),a*.83,-.21)
                mist(b,p,.55,'b8fbc4',.061*a)
            else:b.line(p,.048*a,Y if j==3 else M,.76*a,.47,.27)
        for j in range(6):
            x=-1.91+j*.54+.42*u
            feather(b,pt(x,(-1)**j*(.49+.18*j/5+.36*t)),.32+.35*j+.56*t,.55*a,a*.9)
    elif name=='WindStep':
        for d in (-1,1):
            # 卷起的翼尖，和贴水开叉的尾流分开
            the=np.linspace(.08,5.53,98)+.88*u
            r=np.linspace(.75,.075,98)*a
            curl=np.stack([np.cos(the)*r-.86+u*.49,(.92+np.sin(the)*r)*d],1)
            ribbon(b,curl,.139*a,(pine,'85dfb3',W),a*.91,-.51)
            mist(b,curl,.47,'82deac',.064*a)
            p=path(pt(-1.61,d*1.28),pt(.14,d*.22),pt(-1.61,d*.02),pt(1.24,d*.13))
            p=p[int(38*t*t):int(60+21*u)]
            ribbon(b,p,.23*a,(pine,'80d0b0',W),a,.11)
            b.line(p*[.99,1.19]+[.12,0],.05,pear,a,.27,.3)
            mist(b,p,.53,M,.078*a)
            for j in range(3):
                feather(b,pt(-.39-j*.34-.34*u,d*(.24+j*.31+u*.42)),d*(-.67+u*.5),.65*a,a)
    else:
        for j in range(3):
            h=j*T/3+u*.87
            p=arc(.56+.76*u,h,h+1.74)
            ribbon(b,p,.15*a,(pine,'6ec89d',W),a,.16)
            q=arc(.56+.76*u,h+.24,h+1.48)
            b.line(q*.74,.04,pear,a,.25)
            mist(b,p,.46,M,.066*a)
            feather(b,p[95]*1.23,h+2.69,.69*a,a)
        spray(b,t,pt(0,0),1.49,10,dim=.74)

def water(b,t,name):
    u=out(t);a=1-t*t
    if name=='WaterTrail':
        for j in range(4):
            d=1-2*(j%2)
            p=quad((1.92,d*.04),(.56,d*.22),(-1.91,d*(.73+.38*u-.11*j)))
            p=p[:int(65-27*t*t)]
            if j<2:
                ribbon(b,p,.194*a,(sea,blue,ice),.89*a,-.12)
                b.line(p*[1,1.36],.067,W,.84*a,.12,.44)
                mist(b,p,.39,blue,.115*a)
            else:b.line(p,.055*a,ice,.68*a,.15,.26)
        for j in range(22):
            d=1-2*(j%2)
            x=b.r.uniform(-1.86,1.44)-.25*t
            y=d*((1.96-x)*.26+.17*u+b.r.uniform(-.33,.35))
            b.star(pt(x,y),.118*a,.92*a,ice if j%3 else W,0,.6)
        b.line(np.linspace(pt(-1.63,0),pt(1.05,0),55),.048,blue,.64*a,.52)
    else:
        land=name=='WaterLand'
        for r0 in ([.33,.78] if land else [.38]):
            r=r0+.75*u
            for j in range(3):
                ang=T*j/3+.24*r0
                p=arc(r,ang,ang+1.9-.45*t)
                ribbon(b,p,.144*a,(sea,blue,W),.9*a,.21)
                b.line(p*.84,.043,ice,.77*a,.2)
                mist(b,p,.53,blue,.069*a)
        for i in range(7 if land else 6):
            ang=i*T/7 if land else pi+(i-2.5)*.31
            v=unit(ang);z=.31+.77*u
            p=quad(v*z,v*(z+.43)+[0,.53],v*(z+.8)+[0,.31])
            ribbon(b,p[int(27*t):],.10*a,(sea,blue,W),.85*a,-.36)
            b.star(p[-1]+pt(0,.11),.067*a,a,ice,0,1.29)
        spray(b,t,pt(0,0),1.47,26,0 if land else 1.88,T if land else 2.5,True)
def rush(b,t,name):
    a=1-t*t;u=out(t)
    if name=='RushWarn':
        # 左边 -4，右边 +4。所有墨线、光晕、内齿都在危险带内
        b.poly([[-4,-1],[-4,1],[4,1],[4,-1]],mul,.20+.15*t)
        for sign in (-1,1):
            def strip(x,x2,outer,inner,c,alpha=1):
                b.poly([[x,sign*outer],[x2,sign*outer],[x2,sign*inner],[x,sign*inner]],c,alpha)
            strip(-4,4,.99,.791,D)
            strip(-3.98,3.98,.951,.837,R)
            strip(-3.91,-3.89+t*7.78,.94,.881,F)
            for j in range(10):
                x=-3.85+j*.74
                q=np.array([[x,.797],[x+.16,.797],[x+.34,.61],[x+.14,.61]])*[1,sign]
                b.poly(q,mul,.92)
                b.poly(q*1+[.02,sign*.024],R if j/10>t else Y,.87)
                b.glow(pt(x+.17,.73*sign),.246,scarlet,.41+.21*t)
            for j in range(3):
                x=-3.55+j*2.11+.85*t
                q=np.array([[x,.59],[x+.42,.59],[x+1.12,0],[x+.7,0]])*[1,sign]
                b.poly(q,D,.88)
                b.poly(q+np.array([[.15,-.046],[0,-.046],[-.064,0],[.07,0]])*[1,sign],R,.97)
                b.poly(q+np.array([[.235,-.073],[-.06,-.073],[-.14,0],[.152,0]])*[1,sign],Y,.58+.38*t)
                b.glow(pt(x+.83,0),.52,R,.31)
            # 终端双牙、起点短闩，侧面始终留白
            strip(-4,-3.89,.98,0,D);strip(-3.96,-3.91,.96,0,R)
            strip(3.84,4,.97,0,D);strip(3.88,3.965,.97,0,F)
            q=np.array([[3.08,.74],[3.46,.74],[3.96,0],[3.55,0]])*[1,sign]
            b.poly(q,D)
            b.poly(q+np.array([[.11,-.043],[0,-.043],[-.085,0],[.064,0]])*[1,sign],F)
            b.glow(pt(3.65,.21*sign),.34,O,.38)
    elif name=='Rush':
        for d in (-1,1):
            p=path(pt(-2.14,.47*d),pt(-.23,1.44*d),pt(.71,.84*d),pt(.94,.03*d))
            p=p[int(38*t):]
            ribbon(b,p,.246*a,(mul,scarlet,'ffc378'),a,.26)
            b.line(p*[1,.7],.15*a,violet,a,.08,.28)
            b.line(p*[1,1.12],.057*a,pink,a,.48)
            mist(b,p,.46,scarlet,.16*a)
            for j in range(9):
                pos=pt(-1.63+.245*j-.44*t,d*(.36+b.r.uniform(-.22,.47)))
                flick(b,pos,.12*d,.82*a,.063,pink if j%3 else Y,a*.78)
    else:
        for d in (-1,1):
            q=quad((-.82,.66*d),(.55+.6*u,1.16*d),(.34+u,0))
            ribbon(b,q,.18*a,(mul,scarlet,'ffa786'),a,-.06)
            b.line(q*[.89,.67],.07,lilac,.83*a,.11,.12)
            mist(b,q,.47,R,.09*a)
            for j in range(9):
                v=.17*d+j*.18*d
                q=pt(.27,0)+unit(v)*(.28+u*b.r.uniform(.35,1.25))
                flick(b,q,v,.55*a,.08,pink if j%3 else Y,.88*a)
# 起点向前、默认根、经过段终点三种挂点。只用首案的预烘版式。
records=[
 ('Spear',.32,10,256,152,46,44,'start'),('SpearPush',.28,9,160,192,43,12,'plane'),('SpearTouch',.14,5,132,112,51,46,'plane'),
 ('DaggerPass',.24,8,232,112,47,8,'trail'),('Dagger',.15,5,168,168,54,44,'short'),('DaggerBack',.15,5,168,168,54,44,'short'),('DaggerTouch',.10,4,96,92,64,46,'plane'),
 ('WindStep',.29,9,208,172,39,10,'plane'),('WindTrail',.34,10,248,144,46,8,'trail'),('WindLand',.30,9,176,176,39,9,'plane'),
 ('WaterStep',.24,8,196,204,43,9,'plane'),('WaterTrail',.34,10,244,168,46,8,'trail'),('WaterLand',.38,11,208,220,43,9,'plane'),
 ('RushWarn',1,16,352,96,40,39,'hold'),('Rush',.27,8,260,148,46,13,'rush'),('RushEnd',.31,10,196,140,44,13,'plane')]
def make(rec,i):
    n,sec,N,w,h,k,order,kind=rec
    t=i/(N-1 if kind=='hold' else N)
    b=Plate(w,h,k,125)
    for prefix,brush in [('Spear',spear),('Dagger',dagger),('Wind',wind),('Water',water),('Rush',rush)]:
        if n.startswith(prefix):brush(b,t,n);break
    return b.output(1 if kind=='hold' else clip((1-t)/.29))
if __name__=='__main__':
    river.make=make;river.records=records
    river.build(sys.argv[1])

